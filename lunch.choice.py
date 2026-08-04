#!/usr/bin/env python3
"""
🍜 今天中午吃什么？— 稳定版
    150+ 菜品 · 8大分类 · 50+饮品智能搭配
    打包：python -m PyInstaller --onefile --windowed --name LunchPicker lunch.choice.py
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import random
import json
import os
from datetime import datetime

# ═══════════════════════════════════════════════════
#  数据层
# ═══════════════════════════════════════════════════

MENU = {
    "🍚 米饭主食": [
        "红烧肉盖饭", "宫保鸡丁", "鱼香肉丝盖饭", "糖醋里脊盖饭",
        "黄焖鸡米饭", "台湾卤肉饭", "咖喱鸡排饭", "照烧鸡腿饭",
        "叉烧滑蛋饭", "煲仔饭", "扬州炒饭", "菠萝炒饭",
        "黑椒牛柳饭", "双拼烧腊饭", "麻辣香锅饭", "水煮肉片套饭",
        "酸菜鱼套饭", "回锅肉盖饭", "木须肉盖饭", "香菇滑鸡饭",
    ],
    "🍜 面馆粉铺": [
        "兰州牛肉拉面", "重庆小面", "武汉热干面", "北京炸酱面",
        "陕西油泼面", "四川担担面", "葱油拌面", "阳春面",
        "西红柿鸡蛋面", "红烧牛肉面", "酸菜肉丝面", "朝鲜冷面",
        "海鲜炒面", "干炒牛河", "星洲炒米粉", "螺蛳粉",
        "酸辣粉", "过桥米线", "桂林米粉", "南昌拌粉",
    ],
    "🥟 饺子包点": [
        "猪肉白菜水饺", "韭菜鸡蛋水饺", "三鲜水饺", "牛肉大葱水饺",
        "酸汤水饺", "锅贴煎饺", "小笼包", "生煎包",
        "灌汤包", "叉烧包", "奶黄包", "鲜肉馄饨",
        "红油抄手", "虾仁烧卖", "蟹黄汤包", "蒸饺拼盘",
    ],
    "🍔 西式简餐": [
        "经典牛肉汉堡", "双层芝士汉堡", "鸡肉汉堡", "玛格丽特披萨",
        "夏威夷披萨", "意大利肉酱面", "奶油培根意面", "黑椒牛柳意面",
        "凯撒沙拉", "考伯沙拉", "金枪鱼三明治", "培根蛋三明治",
        "炸鱼薯条", "美式炸鸡", "猪肋排套餐", "墨西哥鸡肉卷",
        "芝士烤土豆", "BBQ烤肉拼盘",
    ],
    "🍣 日韩料理": [
        "三文鱼刺身", "金枪鱼刺身", "握寿司拼盘", "鳗鱼饭",
        "天妇罗定食", "照烧三文鱼", "豚骨拉面", "炒乌冬面",
        "章鱼小丸子", "石锅拌饭", "韩式烤肉饭", "韩式炸鸡",
        "泡菜豆腐汤", "大酱汤", "韩式拌冷面", "芝士年糕火锅",
        "日式咖喱饭",
    ],
    "🍲 火锅冒菜": [
        "麻辣火锅单人餐", "番茄火锅单人餐", "菌汤火锅单人餐",
        "泰式冬阴功锅", "寿喜锅", "部队锅", "冒菜", "麻辣烫",
        "串串香", "关东煮", "砂锅米线", "毛血旺",
        "水煮鱼", "酸菜鱼", "钵钵鸡",
    ],
    "🌯 地方特色": [
        "肉夹馍", "凉皮", "羊肉泡馍", "煎饼果子",
        "手抓饼", "烤冷面", "鸡蛋灌饼", "肠粉",
        "沙县小吃套餐", "大盘鸡", "新疆手抓饭", "老北京爆肚",
        "卤煮火烧", "武汉豆皮", "长沙臭豆腐", "乐山钵钵鸡",
        "潮汕牛肉丸", "天津煎饼果子", "南京鸭血粉丝",
    ],
    "🥗 轻食健康": [
        "鸡胸肉沙拉", "牛油果藜麦碗", "烟熏三文鱼沙拉", "希腊沙拉",
        "彩虹素食碗", "鹰嘴豆泥配饼", "全谷物能量碗", "金枪鱼波奇饭",
        "三文鱼波奇饭", "酸奶水果捞", "奇亚籽布丁", "牛油果吐司",
        "越南春卷", "糙米饭团", "鹰嘴豆沙拉卷", "燕麦酸奶杯",
    ],
}

DRINKS = {
    "蜜雪冰城": [
        "蜜桃四季春", "冰鲜柠檬水", "草莓啵啵", "满杯百香果",
        "芝士奶盖四季春", "柠檬红茶", "棒打鲜橙", "杨枝甘露",
        "珍珠奶茶", "椰果奶茶", "芒果冰麦", "蓝莓果粒茶",
        "芋圆葡萄", "雪顶咖啡",
    ],
    "经典奶茶": [
        "珍珠奶茶", "椰果奶茶", "红豆奶茶", "布丁奶茶",
        "黑糖珍珠鲜奶", "芋泥波波奶茶", "烤奶", "港式丝袜奶茶",
        "泰式手标奶茶", "阿萨姆奶茶", "铁观音奶茶", "四季奶青",
    ],
    "清爽果茶": [
        "满杯红柚", "霸气橙子", "多肉葡萄", "芝芝莓莓",
        "满杯金菠萝", "桃桃乌龙", "葡萄柚绿", "柠檬绿茶",
        "西瓜啵啵", "荔枝冰茶", "百香果双响炮", "芒果冰沙",
        "草莓多多",
    ],
    "咖啡提神": [
        "美式咖啡", "拿铁", "卡布奇诺", "冰拿铁",
        "生椰拿铁", "冷萃咖啡", "摩卡", "澳白",
        "焦糖玛奇朵", "燕麦拿铁", "桂花拿铁", "陨石拿铁",
    ],
    "传统茶饮": [
        "桂花乌龙", "茉莉花茶", "龙井绿茶", "铁观音",
        "大红袍", "普洱熟茶", "菊花茶", "八宝茶",
        "蜂蜜柚子茶", "红枣枸杞茶", "酸梅汤", "冬瓜茶",
        "玉米须茶", "大麦茶",
    ],
    "奶昔酸奶": [
        "草莓奶昔", "香蕉奶昔", "牛油果奶昔", "混合莓果冰沙",
        "芒果酸奶", "原味酸奶", "燕麦酸奶", "养乐多",
        "巧克力冰沙", "香草奶昔", "椰子冰沙",
    ],
}

PAIRING_RULES = {
    "🍚 米饭主食": ["清爽果茶", "传统茶饮", "经典奶茶", "蜜雪冰城"],
    "🍜 面馆粉铺": ["经典奶茶", "传统茶饮", "清爽果茶", "蜜雪冰城"],
    "🥟 饺子包点": ["传统茶饮", "经典奶茶", "清爽果茶"],
    "🍔 西式简餐": ["咖啡提神", "奶昔酸奶", "经典奶茶"],
    "🍣 日韩料理": ["清爽果茶", "传统茶饮", "奶昔酸奶"],
    "🍲 火锅冒菜": ["清爽果茶", "蜜雪冰城", "传统茶饮", "奶昔酸奶"],
    "🌯 地方特色": ["传统茶饮", "蜜雪冰城", "经典奶茶"],
    "🥗 轻食健康": ["奶昔酸奶", "清爽果茶", "咖啡提神"],
}

# ═══════════════════════════════════════════════════
#  配置
# ═══════════════════════════════════════════════════

CONFIG_DIR = os.path.join(os.path.expanduser("~"), ".lunch_picker")
os.makedirs(CONFIG_DIR, exist_ok=True)
CONFIG_FILE = os.path.join(CONFIG_DIR, "menu.json")
HISTORY_FILE = os.path.join(CONFIG_DIR, "history.json")


def load_data():
    menu = {k: v[:] for k, v in MENU.items()}
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                saved = json.load(f)
            if "menu" in saved:
                menu.update(saved["menu"])
        except Exception:
            pass
    history = []
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                history = json.load(f)
        except Exception:
            pass
    return menu, history


def save_menu(menu):
    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump({"menu": menu}, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


def save_history(history):
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(history[-200:], f, ensure_ascii=False, indent=2)
    except Exception:
        pass


def pair_drink(category):
    styles = PAIRING_RULES.get(category, ["清爽果茶", "经典奶茶"])
    style = random.choice(styles)
    return random.choice(DRINKS.get(style, DRINKS["清爽果茶"]))


# ═══════════════════════════════════════════════════
#  GUI
# ═══════════════════════════════════════════════════

class LunchPickerApp:

    # 配色
    C = {
        "bg": "#FFF8F0", "red": "#E74C3C", "red2": "#C0392B",
        "orange": "#F39C12", "orange2": "#D68910", "green": "#27AE60",
        "white": "#FFFFFF", "cream": "#F0E6DA", "pink": "#FADBD8",
        "dark": "#2C3E50", "gray": "#7F8C8D", "hist": "#FFF5EB",
        "blue": "#2980B9", "gray2": "#95A5A6", "light": "#ECF0F1",
    }

    def __init__(self, root):
        self.root = root
        self.root.title("🍜 今天中午吃什么？")
        self.root.geometry("960x680")
        self.root.minsize(860, 600)
        self.root.configure(bg=self.C["bg"])

        self.menu, self.history = load_data()
        self.selected_category = None

        # ── 先构建所有 UI 控件 ──
        self._build_header()
        self._build_main()
        self._build_footer()

        # ── 全部构建完毕后才设默认选中 ──
        self._sync_category_ui(None)

        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    # ── 顶部 ──
    def _build_header(self):
        h = tk.Frame(self.root, bg=self.C["red"], height=50)
        h.pack(fill="x")
        h.pack_propagate(False)
        tk.Label(h, text="🍜  今天中午吃什么？",
                 font=("Microsoft YaHei", 16, "bold"),
                 fg="white", bg=self.C["red"]).pack(side="left", padx=15, pady=10)
        bf = tk.Frame(h, bg=self.C["red"])
        bf.pack(side="right", padx=8, pady=8)
        tk.Button(bf, text="📝 管理菜单", font=("Microsoft YaHei", 9),
                  bg=self.C["red2"], fg="white", relief="flat", cursor="hand2",
                  padx=10, pady=2,
                  command=self._open_manager).pack(side="left", padx=3)
        tk.Button(bf, text="📊 统计", font=("Microsoft YaHei", 9),
                  bg=self.C["red2"], fg="white", relief="flat", cursor="hand2",
                  padx=10, pady=2,
                  command=self._show_stats).pack(side="left", padx=3)

    # ── 主体 ──
    def _build_main(self):
        main = tk.Frame(self.root, bg=self.C["bg"])
        main.pack(fill="both", expand=True, padx=12, pady=8)

        # 左侧分类
        left = tk.Frame(main, bg=self.C["white"], relief="solid", bd=1, width=190)
        left.pack(side="left", fill="y", padx=(0, 10))
        left.pack_propagate(False)

        tk.Label(left, text="📂 选择分类", font=("Microsoft YaHei", 10, "bold"),
                 bg=self.C["white"], fg=self.C["dark"]).pack(pady=(10, 5))

        # 可滚动区域
        cv = tk.Canvas(left, bg=self.C["white"], highlightthickness=0)
        sb = ttk.Scrollbar(left, orient="vertical", command=cv.yview)
        self._cat_frame = tk.Frame(cv, bg=self.C["white"])
        self._cat_frame.bind("<Configure>",
                             lambda e: cv.configure(scrollregion=cv.bbox("all")))
        cv.create_window((0, 0), window=self._cat_frame, anchor="nw")
        cv.configure(yscrollcommand=sb.set)
        cv.pack(side="left", fill="both", expand=True, padx=6, pady=(0, 6))
        sb.pack(side="right", fill="y")

        # 分类按钮
        self._cat_btns = {}
        for cat in sorted(self.menu.keys()):
            btn = tk.Button(
                self._cat_frame,
                text=f"{cat}  ({len(self.menu[cat])})",
                font=("Microsoft YaHei", 9),
                bg=self.C["cream"], fg=self.C["dark"],
                activebackground=self.C["pink"], relief="flat",
                cursor="hand2", anchor="w", padx=10, pady=3,
                command=lambda c=cat: self._sync_category_ui(c))
            btn.pack(fill="x", padx=6, pady=1)
            self._cat_btns[cat] = btn

        # 全部随机
        total = sum(len(v) for v in self.menu.values())
        self._all_btn = tk.Button(
            self._cat_frame,
            text=f"🎲  全部随机（{total}道）",
            font=("Microsoft YaHei", 9, "bold"),
            bg=self.C["orange"], fg="white",
            activebackground=self.C["orange2"], relief="flat",
            cursor="hand2", padx=10, pady=5,
            command=lambda: self._sync_category_ui(None))
        self._all_btn.pack(fill="x", padx=6, pady=(8, 10))

        # 右侧
        right = tk.Frame(main, bg=self.C["bg"])
        right.pack(side="left", fill="both", expand=True)

        # 抽选按钮（先创建）
        self._pick_btn = tk.Button(
            right, text="🎰  点我抽选！",
            font=("Microsoft YaHei", 20, "bold"),
            bg=self.C["red"], fg="white",
            activebackground=self.C["red2"], relief="flat",
            cursor="hand2", padx=50, pady=14,
            command=self._do_pick)
        self._pick_btn.pack(pady=(8, 12))

        # 结果卡片
        card = tk.Frame(right, bg=self.C["white"], relief="solid", bd=1)
        card.pack(fill="both", expand=True, padx=4, pady=4)

        self._lbl_main = tk.Label(
            card, text="🤔 还在纠结？\n点击按钮试试手气！",
            font=("Microsoft YaHei", 24, "bold"),
            bg=self.C["white"], fg=self.C["dark"], justify="center")
        self._lbl_main.pack(pady=(25, 18))

        # 饮品
        df = tk.Frame(card, bg=self.C["white"])
        df.pack()
        tk.Label(df, text="🥤", font=("Segoe UI Emoji", 32),
                 bg=self.C["white"]).pack(side="left", padx=(0, 10))
        di = tk.Frame(df, bg=self.C["white"])
        di.pack(side="left")
        tk.Label(di, text="推荐饮品", font=("Microsoft YaHei", 9),
                 fg=self.C["gray"], bg=self.C["white"]).pack(anchor="w")
        self._lbl_drink = tk.Label(
            di, text="—", font=("Microsoft YaHei", 14, "bold"),
            bg=self.C["white"], fg=self.C["blue"])
        self._lbl_drink.pack(anchor="w")

        self._lbl_info = tk.Label(
            card, text="", font=("Microsoft YaHei", 9),
            bg=self.C["white"], fg=self.C["gray"])
        self._lbl_info.pack(pady=(18, 8))

    # ── 底部 ──
    def _build_footer(self):
        f = tk.LabelFrame(self.root, text="  📋 最近选择  ",
                          font=("Microsoft YaHei", 9, "bold"),
                          bg=self.C["white"], fg=self.C["dark"],
                          padx=8, pady=6)
        f.pack(fill="x", padx=12, pady=(0, 8))

        self._hist = tk.Text(f, height=3, font=("Microsoft YaHei", 9),
                             bg=self.C["hist"], fg=self.C["dark"],
                             relief="flat", state="disabled", wrap="none")
        self._hist.pack(fill="both", expand=True)

        bb = tk.Frame(f, bg=self.C["white"])
        bb.pack(fill="x", pady=(4, 0))
        tk.Button(bb, text="🗑️ 清空历史", font=("Microsoft YaHei", 8),
                  bg=self.C["light"], relief="flat", cursor="hand2",
                  command=self._clear_history).pack(side="right", padx=2)

        self._refresh_history()

    # ═══════════════════════════════════════════════
    #  逻辑
    # ═══════════════════════════════════════════════

    def _sync_category_ui(self, cat):
        """同步分类按钮高亮 + 抽选按钮文字"""
        self.selected_category = cat
        for c, btn in self._cat_btns.items():
            if c == cat:
                btn.configure(bg=self.C["pink"], font=("Microsoft YaHei", 9, "bold"))
            else:
                btn.configure(bg=self.C["cream"], font=("Microsoft YaHei", 9))
        if self._all_btn:
            self._all_btn.configure(bg=self.C["orange2"] if cat is None else self.C["orange"])
        if self._pick_btn:
            self._pick_btn.configure(
                text=f"🎰  从「{cat}」中抽选！" if cat else "🎰  点我抽选！")

    def _do_pick(self):
        """随机抽选"""
        if self.selected_category:
            pool = self.menu[self.selected_category][:]
            cat_name = self.selected_category
        else:
            pool = []
            for v in self.menu.values():
                pool.extend(v)
            cat_name = "🎲 全局随机"

        if not pool:
            messagebox.showwarning("提示", "该分类下没有菜品！")
            return

        dish = random.choice(pool)
        drink = pair_drink(cat_name)
        now = datetime.now().strftime("%H:%M")

        self._lbl_main.configure(text=dish, font=("Microsoft YaHei", 24, "bold"))
        self._lbl_drink.configure(text=drink)
        self._lbl_info.configure(text=f"📂 {cat_name}  │  ⏰ {now}")

        self.history.append({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "main": dish, "drink": drink, "category": cat_name,
        })
        self.history = self.history[-200:]
        save_history(self.history)
        self._refresh_history()

    # ── 历史 ──
    def _refresh_history(self):
        if not hasattr(self, "_hist"):
            return
        self._hist.configure(state="normal")
        self._hist.delete("1.0", "end")
        recent = self.history[-15:]
        if not recent:
            self._hist.insert("1.0", "  还没有记录，快来试试吧！✨")
        else:
            for h in reversed(recent):
                self._hist.insert("end",
                    f"  {h['time']}  │  🍽 {h['main']}  ＋ 🥤 {h['drink']}\n")
        self._hist.configure(state="disabled")

    def _clear_history(self):
        if messagebox.askyesno("确认", "清空所有历史记录？"):
            self.history.clear()
            save_history(self.history)
            self._refresh_history()

    # ── 菜单管理 ──
    def _open_manager(self):
        w = tk.Toplevel(self.root)
        w.title("📝 菜单管理")
        w.geometry("680x500")
        w.configure(bg=self.C["white"])
        w.transient(self.root)
        w.grab_set()

        nb = ttk.Notebook(w)
        nb.pack(fill="both", expand=True, padx=8, pady=8)

        # 浏览
        t1 = tk.Frame(nb, bg=self.C["white"])
        nb.add(t1, text=" 📋 浏览 ")
        tx = tk.Text(t1, font=("Microsoft YaHei", 9), bg=self.C["hist"],
                     relief="flat", wrap="word", padx=10, pady=10)
        tx.pack(fill="both", expand=True)
        total = 0
        for cat, dishes in self.menu.items():
            tx.insert("end", f"\n  {cat}（{len(dishes)}道）：\n", "h")
            for i in range(0, len(dishes), 4):
                tx.insert("end", "    " + "  ·  ".join(dishes[i:i+4]) + "\n", "b")
            total += len(dishes)
        tx.insert("end", f"\n  📊 共 {len(self.menu)} 分类，{total} 道\n", "s")
        tx.configure(state="disabled")
        tx.tag_configure("h", font=("Microsoft YaHei", 11, "bold"), foreground="#E74C3C")
        tx.tag_configure("b", font=("Microsoft YaHei", 9), foreground="#2C3E50")
        tx.tag_configure("s", font=("Microsoft YaHei", 10, "bold"), foreground="#27AE60")

        # 编辑
        t2 = tk.Frame(nb, bg=self.C["white"])
        nb.add(t2, text=" ✏️ 编辑 ")

        # 添加
        af = tk.LabelFrame(t2, text=" ➕ 添加 ",
                           font=("Microsoft YaHei", 10, "bold"),
                           bg=self.C["white"], padx=10, pady=10)
        af.pack(fill="x", padx=10, pady=(10, 5))
        tk.Label(af, text="分类:", bg=self.C["white"]).grid(row=0, column=0, sticky="e")
        cv = tk.StringVar(value=list(self.menu.keys())[0])
        ttk.Combobox(af, textvariable=cv, values=list(self.menu.keys()),
                     state="readonly", width=16).grid(row=0, column=1, padx=6)
        tk.Label(af, text="菜名:", bg=self.C["white"]).grid(row=1, column=0, sticky="e", pady=4)
        ev = tk.Entry(af, font=("Microsoft YaHei", 10), width=18, relief="solid")
        ev.grid(row=1, column=1, padx=6)

        def do_add():
            d = ev.get().strip()
            c = cv.get()
            if not d:
                messagebox.showwarning("提示", "请输入菜名", parent=w); return
            if d in self.menu.get(c, []):
                messagebox.showwarning("提示", "已存在", parent=w); return
            self.menu.setdefault(c, []).append(d)
            save_menu(self.menu)
            ev.delete(0, "end")
            self._rebuild_categories()
            messagebox.showinfo("OK", f"「{d}」已添加", parent=w)

        tk.Button(af, text="添加", font=("Microsoft YaHei", 9, "bold"),
                  bg=self.C["green"], fg="white", relief="flat",
                  padx=16, command=do_add).grid(row=2, column=1, pady=(8, 0), sticky="w")

        # 删除
        df = tk.LabelFrame(t2, text=" 🗑️ 删除 ",
                           font=("Microsoft YaHei", 10, "bold"),
                           bg=self.C["white"], padx=10, pady=10)
        df.pack(fill="x", padx=10, pady=5)
        tk.Label(df, text="关键词:", bg=self.C["white"]).grid(row=0, column=0, sticky="e")
        dv = tk.Entry(df, font=("Microsoft YaHei", 10), width=18, relief="solid")
        dv.grid(row=0, column=1, padx=6)

        def do_del():
            kw = dv.get().strip()
            if not kw:
                messagebox.showwarning("提示", "请输入关键词", parent=w); return
            found = [(c, d) for c, ds in self.menu.items() for d in ds if kw in d]
            if not found:
                messagebox.showinfo("提示", "未找到", parent=w); return
            if len(found) == 1:
                c, d = found[0]
                if messagebox.askyesno("确认", f"删除「{c}」的「{d}」？", parent=w):
                    self.menu[c].remove(d)
                    save_menu(self.menu)
                    self._rebuild_categories()
            else:
                idx = simpledialog.askinteger(
                    "选择", "输入序号：\n" +
                    "\n".join(f"  {i+1}. [{c}] {d}" for i, (c, d) in enumerate(found)),
                    parent=w, minvalue=1, maxvalue=len(found))
                if idx:
                    c, d = found[idx - 1]
                    self.menu[c].remove(d)
                    save_menu(self.menu)
                    self._rebuild_categories()

        tk.Button(df, text="搜索删除", font=("Microsoft YaHei", 9, "bold"),
                  bg=self.C["red"], fg="white", relief="flat",
                  padx=12, command=do_del).grid(row=1, column=1, pady=(8, 0), sticky="w")

        # 重置
        rf = tk.Frame(t2, bg=self.C["white"])
        rf.pack(fill="x", padx=10, pady=10)
        tk.Button(rf, text="🔄 恢复默认菜单", font=("Microsoft YaHei", 9),
                  bg=self.C["gray2"], fg="white", relief="flat",
                  padx=14, pady=4,
                  command=lambda: self._reset(w)).pack()

    def _reset(self, w):
        if messagebox.askyesno("⚠️", "恢复默认菜单？自定义将丢失。", parent=w):
            self.menu = {k: v[:] for k, v in MENU.items()}
            save_menu(self.menu)
            self._rebuild_categories()
            messagebox.showinfo("OK", "已恢复！", parent=w)

    def _rebuild_categories(self):
        for w in self._cat_frame.winfo_children():
            w.destroy()
        self._cat_btns.clear()
        for cat in sorted(self.menu.keys()):
            btn = tk.Button(
                self._cat_frame, text=f"{cat}  ({len(self.menu[cat])})",
                font=("Microsoft YaHei", 9), bg=self.C["cream"],
                fg=self.C["dark"], activebackground=self.C["pink"],
                relief="flat", cursor="hand2", anchor="w", padx=10, pady=3,
                command=lambda c=cat: self._sync_category_ui(c))
            btn.pack(fill="x", padx=6, pady=1)
            self._cat_btns[cat] = btn
        total = sum(len(v) for v in self.menu.values())
        self._all_btn = tk.Button(
            self._cat_frame,
            text=f"🎲  全部随机（{total}道）",
            font=("Microsoft YaHei", 9, "bold"),
            bg=self.C["orange"], fg="white",
            activebackground=self.C["orange2"], relief="flat",
            cursor="hand2", padx=10, pady=5,
            command=lambda: self._sync_category_ui(None))
        self._all_btn.pack(fill="x", padx=6, pady=(8, 10))
        self._sync_category_ui(None)

    # ── 统计 ──
    def _show_stats(self):
        t1 = sum(len(v) for v in self.menu.values())
        t2 = sum(len(v) for v in DRINKS.values())
        m = f"📊 统计\n\n  菜品: {t1}道 / {len(self.menu)}类\n  饮品: {t2}款\n  组合: {t1*t2:,}种\n  历史: {len(self.history)}条\n"
        if self.history:
            fm, fd = {}, {}
            for h in self.history:
                fm[h["main"]] = fm.get(h["main"], 0) + 1
                fd[h["drink"]] = fd.get(h["drink"], 0) + 1
            m += "\n🔥 最爱主食 TOP5：\n"
            for d, c in sorted(fm.items(), key=lambda x: -x[1])[:5]:
                m += f"  {d:<10s} {'▓'*min(c,15)} ×{c}\n"
            m += "\n🥤 最爱饮品 TOP5：\n"
            for d, c in sorted(fd.items(), key=lambda x: -x[1])[:5]:
                m += f"  {d:<10s} {'▓'*min(c,15)} ×{c}\n"
        messagebox.showinfo("📊 统计", m)

    def _on_close(self):
        save_menu(self.menu)
        save_history(self.history)
        self.root.destroy()


def main():
    root = tk.Tk()
    app = LunchPickerApp(root)  # noqa: F841
    root.mainloop()

if __name__ == "__main__":
    main()