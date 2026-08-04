"""
高级计算器 Pro v2.0
===================
基于 CustomTkinter 构建
特性：标准布局、键盘支持、暗黑/亮色主题、开发者信息
"""

import customtkinter as ctk
import math
import re
from datetime import datetime


class Calculator:
    """高级计算器"""

    def __init__(self):
        # ========== 窗口基础配置 ==========
        self.root = ctk.CTk()
        self.root.title("高级计算器 Pro v2.0")
        self.root.geometry("380x620")
        self.root.minsize(360, 580)
        self.root.resizable(False, False)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # ========== 状态变量 ==========
        self.current = "0"          # 当前输入
        self.expression = ""        # 表达式
        self.full_expression = ""   # 完整表达式显示
        self.result = None
        self.memory = 0.0
        self.history = []
        self.new_input = True
        self.last_op = None
        self.waiting_for_operand = False
        self.just_calculated = False

        # ========== 构建界面 ==========
        self._build_ui()
        self._bind_keys()

    # ──────────────────────────────────────────────
    #  UI 构建
    # ──────────────────────────────────────────────
    def _build_ui(self):
        """构建完整界面"""
        # 主容器
        main = ctk.CTkFrame(self.root, corner_radius=12)
        main.pack(fill="both", expand=True, padx=12, pady=12)

        # ---- 顶部工具栏 ----
        toolbar = ctk.CTkFrame(main, corner_radius=8, height=40, fg_color="transparent")
        toolbar.pack(fill="x", pady=(0, 5))

        ctk.CTkLabel(
            toolbar, text="🧮 计算器 Pro",
            font=ctk.CTkFont(size=15, weight="bold")
        ).pack(side="left", padx=5)

        # 主题切换
        self.theme_btn = ctk.CTkButton(
            toolbar, text="☀️", width=36, height=30,
            corner_radius=6, font=ctk.CTkFont(size=14),
            command=self._toggle_theme
        )
        self.theme_btn.pack(side="right", padx=2)

        # 历史
        self.hist_btn = ctk.CTkButton(
            toolbar, text="📜", width=36, height=30,
            corner_radius=6, font=ctk.CTkFont(size=14),
            command=self._toggle_history
        )
        self.hist_btn.pack(side="right", padx=2)

        # ---- 历史面板（默认隐藏） ----
        self.hist_frame = ctk.CTkFrame(main, corner_radius=8, height=0)
        self.hist_container = ctk.CTkScrollableFrame(
            self.hist_frame, corner_radius=6, height=100
        )
        self.hist_container.pack(fill="both", expand=True, padx=5, pady=5)
        self.hist_visible = False

        # ---- 显示区域 ----
        display_frame = ctk.CTkFrame(main, corner_radius=10, height=90)
        display_frame.pack(fill="x", pady=(0, 8))
        display_frame.pack_propagate(False)

        # 表达式行（小字显示完整算式）
        self.expr_display = ctk.CTkLabel(
            display_frame, text="",
            font=ctk.CTkFont(size=13),
            anchor="e",
            text_color=("gray40", "gray60"),
            height=22
        )
        self.expr_display.pack(fill="x", padx=15, pady=(8, 0))

        # 主数字行
        self.main_display = ctk.CTkLabel(
            display_frame, text="0",
            font=ctk.CTkFont(size=42, weight="bold"),
            anchor="e",
            height=55
        )
        self.main_display.pack(fill="x", padx=15, pady=(0, 5))

        # 内存指示
        self.mem_indicator = ctk.CTkLabel(
            display_frame, text="",
            font=ctk.CTkFont(size=10),
            anchor="w",
            text_color=("gray50", "gray60")
        )
        self.mem_indicator.place(x=10, y=5)

        # ---- 按钮区域 ----
        btn_frame = ctk.CTkFrame(main, corner_radius=8, fg_color="transparent")
        btn_frame.pack(fill="both", expand=True)

        # 按钮定义：每行4个 (标签, 颜色主题, 权重)
        # 颜色: 数字=深色, 操作=橙色, 等于=绿色, 清除=红色, 功能=蓝灰
        self.CLR_NUM = ("#2C3E50", "#34495E")
        self.CLR_OP = ("#E67E22", "#D35400")
        self.CLR_EQ = ("#27AE60", "#1E8449")
        self.CLR_CLR = ("#E74C3C", "#C0392B")
        self.CLR_FUNC = ("#5D6D7E", "#4A5A6E")
        self.CLR_MEM = ("#34495E", "#2C3E50")
        self.CLR_SPECIAL = ("#8E44AD", "#7D3C98")

        self.buttons = [
            # 行0: 内存功能
            [
                ("MC", self.CLR_MEM, self._mem_clear),
                ("MR", self.CLR_MEM, self._mem_recall),
                ("M+", self.CLR_MEM, self._mem_add),
                ("M-", self.CLR_MEM, self._mem_sub),
            ],
            # 行1: 科学功能
            [
                ("x²", self.CLR_FUNC, lambda: self._unary_op("square")),
                ("√x", self.CLR_FUNC, lambda: self._unary_op("sqrt")),
                ("1/x", self.CLR_FUNC, lambda: self._unary_op("reciprocal")),
                ("%", self.CLR_FUNC, lambda: self._unary_op("percent")),
            ],
            # 行2: 清除 + 运算符
            [
                ("C", self.CLR_CLR, self._clear),
                ("⌫", ("#95A5A6", "#7F8C8D"), self._backspace),
                ("%", self.CLR_FUNC, lambda: self._unary_op("percent")),
                ("÷", self.CLR_OP, lambda: self._binary_op("/")),
            ],
            # 行3: 数字 + 运算符
            [
                ("7", self.CLR_NUM, lambda: self._digit("7")),
                ("8", self.CLR_NUM, lambda: self._digit("8")),
                ("9", self.CLR_NUM, lambda: self._digit("9")),
                ("×", self.CLR_OP, lambda: self._binary_op("*")),
            ],
            # 行4
            [
                ("4", self.CLR_NUM, lambda: self._digit("4")),
                ("5", self.CLR_NUM, lambda: self._digit("5")),
                ("6", self.CLR_NUM, lambda: self._digit("6")),
                ("−", self.CLR_OP, lambda: self._binary_op("-")),
            ],
            # 行5
            [
                ("1", self.CLR_NUM, lambda: self._digit("1")),
                ("2", self.CLR_NUM, lambda: self._digit("2")),
                ("3", self.CLR_NUM, lambda: self._digit("3")),
                ("+", self.CLR_OP, lambda: self._binary_op("+")),
            ],
            # 行6: 特殊 + 等于
            [
                ("±", self.CLR_FUNC, self._negate),
                ("0", self.CLR_NUM, lambda: self._digit("0")),
                (".", self.CLR_NUM, self._decimal),
                ("=", self.CLR_EQ, self._calculate),
            ],
        ]

        # 动态创建按钮，保证每个按钮大小完全一致
        for row_data in self.buttons:
            row_frame = ctk.CTkFrame(btn_frame, fg_color="transparent")
            row_frame.pack(fill="x", pady=2)

            # 每行4个，用grid保证等宽
            for col, (text, colors, cmd) in enumerate(row_data):
                btn = ctk.CTkButton(
                    row_frame,
                    text=text,
                    font=ctk.CTkFont(size=18, weight="bold"),
                    fg_color=colors[0],
                    hover_color=colors[1],
                    text_color="white",
                    corner_radius=8,
                    height=52,
                    command=cmd
                )
                btn.grid(row=0, column=col, padx=2, pady=1, sticky="nsew")
                row_frame.grid_columnconfigure(col, weight=1, uniform="btn")

        # ---- 底部开发者信息按钮 ----
        footer_frame = ctk.CTkFrame(main, corner_radius=8, height=36, fg_color="transparent")
        footer_frame.pack(fill="x", pady=(6, 0))

        self.dev_btn = ctk.CTkButton(
            footer_frame,
            text="🚄 开发者信息",
            font=ctk.CTkFont(size=12),
            fg_color=("gray70", "gray25"),
            hover_color=("gray60", "gray35"),
            text_color=("gray20", "gray80"),
            corner_radius=6,
            height=30,
            command=self._show_dev_info
        )
        self.dev_btn.pack(side="bottom", fill="x", padx=2)

    # ──────────────────────────────────────────────
    #  核心逻辑
    # ──────────────────────────────────────────────
    def _digit(self, num):
        """输入数字"""
        if self.just_calculated:
            self._clear()
            self.just_calculated = False

        if self.new_input:
            self.current = num
            self.new_input = False
        else:
            if len(self.current) < 14:
                self.current += num
        self._update_display()

    def _decimal(self):
        """输入小数点"""
        if self.just_calculated:
            self._clear()
            self.just_calculated = False

        if self.new_input:
            self.current = "0."
            self.new_input = False
        elif "." not in self.current:
            self.current += "."
        self._update_display()

    def _binary_op(self, op):
        """二元运算符"""
        self.just_calculated = False
        current_val = float(self.current)

        if self.expression and not self.new_input:
            # 连续运算：先计算之前的结果
            self._calculate(silent=True)

        # 保存当前值和运算符
        self.expression = self.current
        self.last_op = op
        self.waiting_for_operand = True
        self.new_input = True

        # 显示表达式
        op_display = {"+": "+", "-": "−", "*": "×", "/": "÷"}[op]
        self.expr_display.configure(text=f"{self._format_num(self.current)} {op_display}")
        self._update_display()

    def _unary_op(self, op):
        """一元运算（x², √x, 1/x, %）"""
        try:
            val = float(self.current)

            if op == "square":
                result = val * val
                expr_text = f"sqr({self._format_num(self.current)})"
            elif op == "sqrt":
                if val < 0:
                    raise ValueError("负数不能开方")
                result = math.sqrt(val)
                expr_text = f"√({self._format_num(self.current)})"
            elif op == "reciprocal":
                if val == 0:
                    raise ZeroDivisionError
                result = 1 / val
                expr_text = f"1/({self._format_num(self.current)})"
            elif op == "percent":
                result = val / 100
                expr_text = f"{self._format_num(self.current)}%"
            else:
                return

            self._set_result(result, expr_text)
            self.just_calculated = True

        except (ValueError, ZeroDivisionError):
            self.main_display.configure(text="错误")
            self.current = "0"
            self.new_input = True

    def _calculate(self, silent=False):
        """计算结果"""
        if not self.expression or not self.last_op:
            return

        try:
            left = float(self.expression)
            right = float(self.current)
            op = self.last_op

            if op == "+":
                result = left + right
            elif op == "-":
                result = left - right
            elif op == "*":
                result = left * right
            elif op == "/":
                if right == 0:
                    raise ZeroDivisionError
                result = left / right

            op_display = {"+": "+", "-": "−", "*": "×", "/": "÷"}[op]
            expr_text = f"{self._format_num(self.expression)} {op_display} {self._format_num(self.current)}"

            # 添加到历史
            self.history.append({
                "expr": expr_text,
                "result": self._format_result(result),
                "time": datetime.now().strftime("%H:%M:%S")
            })
            self._refresh_history()

            self._set_result(result, expr_text + " =")
            self.expression = ""
            self.last_op = None
            self.waiting_for_operand = False
            self.just_calculated = True

        except ZeroDivisionError:
            self.main_display.configure(text="不能除以 0")
            self.current = "0"
            self.new_input = True
            self.expression = ""
            self.last_op = None

    def _set_result(self, result, expr_text):
        """设置计算结果"""
        self.current = self._format_result(result)
        self.expr_display.configure(text=expr_text)
        self.new_input = True
        self._update_display()

    def _clear(self):
        """全部清除"""
        self.current = "0"
        self.expression = ""
        self.last_op = None
        self.waiting_for_operand = False
        self.new_input = True
        self.just_calculated = False
        self.expr_display.configure(text="")
        self._update_display()

    def _backspace(self):
        """退格"""
        if self.just_calculated:
            self._clear()
            return
        if not self.new_input and len(self.current) > 0:
            self.current = self.current[:-1]
            if self.current == "" or self.current == "-":
                self.current = "0"
                self.new_input = True
        self._update_display()

    def _negate(self):
        """正负切换"""
        if self.current != "0":
            if self.current.startswith("-"):
                self.current = self.current[1:]
            else:
                self.current = "-" + self.current
        self._update_display()

    # ---- 内存操作 ----
    def _mem_clear(self):
        self.memory = 0.0
        self.mem_indicator.configure(text="")

    def _mem_recall(self):
        self.current = self._format_result(self.memory)
        self.new_input = True
        self._update_display()

    def _mem_add(self):
        self.memory += float(self.current)
        self.mem_indicator.configure(text=f"M = {self._format_result(self.memory)}")

    def _mem_sub(self):
        self.memory -= float(self.current)
        self.mem_indicator.configure(text=f"M = {self._format_result(self.memory)}")

    # ---- 工具方法 ----
    def _format_num(self, num_str):
        """格式化数字显示（加千位分隔）"""
        try:
            if "." in num_str:
                parts = num_str.split(".")
                int_part = f"{int(parts[0]):,}" if parts[0].lstrip("-").isdigit() else parts[0]
                return f"{int_part}.{parts[1]}"
            else:
                return f"{int(num_str):,}" if num_str.lstrip("-").isdigit() else num_str
        except:
            return num_str

    def _format_result(self, val):
        """格式化结果"""
        if isinstance(val, float):
            if val == int(val) and abs(val) < 1e15:
                return str(int(val))
            else:
                s = f"{val:.10f}".rstrip("0").rstrip(".")
                return s
        return str(val)

    def _update_display(self):
        """更新显示器"""
        self.main_display.configure(text=self._format_num(self.current))

    # ---- 开发者信息 ----
    def _show_dev_info(self):
        """显示开发者信息弹窗"""
        info_window = ctk.CTkToplevel(self.root)
        info_window.title("👨‍💻 开发者信息")
        info_window.geometry("380x320")
        info_window.resizable(False, False)
        info_window.transient(self.root)
        info_window.grab_set()

        # 居中显示
        info_window.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() - 380) // 2
        y = self.root.winfo_y() + (self.root.winfo_height() - 320) // 2
        info_window.geometry(f"+{x}+{y}")

        # 内容
        frame = ctk.CTkFrame(info_window, corner_radius=12)
        frame.pack(fill="both", expand=True, padx=15, pady=15)

        ctk.CTkLabel(
            frame, text="🧮 高级计算器 Pro",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(pady=(20, 5))

        ctk.CTkLabel(
            frame, text="版本 2.0",
            font=ctk.CTkFont(size=13),
            text_color=("gray40", "gray60")
        ).pack()

        separator = ctk.CTkFrame(frame, height=2, fg_color=("gray70", "gray30"))
        separator.pack(fill="x", padx=30, pady=15)

        info_items = [
            (" 开发者", "船只悠悠"),
            (" 构建日期", "2026.7.4"),
            (" 主题", "暗黑/亮色双模式"),
            (" 历史记录", "支持最近15条计算记录"),]

        for icon_label, value in info_items:
            row = ctk.CTkFrame(frame, fg_color="transparent")
            row.pack(fill="x", padx=20, pady=3)
            ctk.CTkLabel(row, text=icon_label, font=ctk.CTkFont(size=13), width=100, anchor="w").pack(side="left")
            ctk.CTkLabel(row, text=value, font=ctk.CTkFont(size=13, weight="bold"), anchor="e").pack(side="right")

        ctk.CTkButton(
            frame, text="👍 关闭",
            font=ctk.CTkFont(size=14),
            command=info_window.destroy,
            corner_radius=8,
            height=36
        ).pack(pady=(20, 10))

    # ---- 主题与历史 ----
    def _toggle_theme(self):
        if ctk.get_appearance_mode() == "Dark":
            ctk.set_appearance_mode("Light")
            self.theme_btn.configure(text="🌙")
        else:
            ctk.set_appearance_mode("Dark")
            self.theme_btn.configure(text="☀️")

    def _toggle_history(self):
        if self.hist_visible:
            self.hist_frame.pack_forget()
            self.hist_btn.configure(text="📜")
            self.hist_visible = False
        else:
            self.hist_frame.pack(fill="x", pady=(0, 6))
            self._refresh_history()
            self.hist_btn.configure(text="📜 ✕")
            self.hist_visible = True

    def _refresh_history(self):
        for w in self.hist_container.winfo_children():
            w.destroy()
        if not self.history:
            ctk.CTkLabel(
                self.hist_container, text="暂无计算记录",
                font=ctk.CTkFont(size=11), text_color=("gray50", "gray60")
            ).pack(pady=10)
            return
        for entry in reversed(self.history[-15:]):
            row = ctk.CTkFrame(self.hist_container, corner_radius=4, height=28)
            row.pack(fill="x", pady=1)
            ctk.CTkLabel(row, text=entry["time"], font=ctk.CTkFont(size=9),
                         text_color=("gray50", "gray60"), width=40).pack(side="left", padx=4)
            ctk.CTkLabel(row, text=f"{entry['expr']} = {entry['result']}",
                         font=ctk.CTkFont(size=11), anchor="w").pack(side="left", fill="x", expand=True, padx=4)

    # ---- 键盘绑定 ----
    def _bind_keys(self):
        key_map = {
            "0": "0", "1": "1", "2": "2", "3": "3", "4": "4",
            "5": "5", "6": "6", "7": "7", "8": "8", "9": "9",
            "Return": "=", "KP_Enter": "=",
            "BackSpace": "⌫", "Escape": "C", "Delete": "C",
            "plus": "+", "minus": "-", "asterisk": "×", "slash": "÷",
            "period": ".", "comma": ".",
        }
        def handler(e):
            k = e.keysym
            if k in key_map:
                val = key_map[k]
                if val in "0123456789":
                    self._digit(val)
                elif val == ".":
                    self._decimal()
                elif val == "=":
                    self._calculate()
                elif val in "+-×÷":
                    op_map = {"+": "+", "-": "-", "×": "*", "÷": "/"}
                    self._binary_op(op_map[val])
                elif val == "⌫":
                    self._backspace()
                elif val == "C":
                    self._clear()
                self._update_display()
            elif e.char == "%":
                self._unary_op("percent")
                self._update_display()
            elif e.char == "n" or e.char == "N":
                self._negate()
                self._update_display()
        self.root.bind("<Key>", handler)

    def run(self):
        self.root.mainloop()


# ──────────────────────────────────────────────
#  启动
# ──────────────────────────────────────────────
if __name__ == "__main__":
    app = Calculator()
    app.run()