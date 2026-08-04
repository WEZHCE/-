#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🪨✂️📄 石头剪刀布 · 终极心理战
Rock-Paper-Scissors: Ultimate Psychological Warfare
纯 tkinter 标准库 · 防卡死优化版
"""

import tkinter as tk
import random
import math

# ============================================================
# 话术数据 · 反向谎报型（30 句）
# ============================================================
PHRASES_REVERSE = [
    "哈哈，我准备出石头了，你可别出布啊！",
    "悄悄告诉你，我这把要出剪刀～",
    "布！布！布！我肯定出布！信不信由你～",
    "这把石头稳了，你看着办吧。",
    "我的直觉告诉我，这局出剪刀赢面大。",
    "别出石头哦，因为我就会出石头！",
    "我要是出布我就是小狗……汪！",
    "你猜我出什么？反正不是剪刀。",
    "我发誓这把出石头，骗你是机器人。",
    "看我的手势——✌️ 对，就是剪刀！",
    "等等，我换个策略……嗯，出布。真的。",
    "跟你直说吧，我只会出石头。",
    "你信不信我连续三把出剪刀？这是第一把！",
    "我的算法告诉我：这局布是最优解。",
    "出石头？不不不，那是骗你的～",
    "我脑海里全是剪刀，根本停不下来。",
    "这把我故意出布让你赢……才怪！",
    "提示：我上一把赢了，所以这把会换剪刀。",
    "根据概率论，我这把最可能出石头。",
    "你看我眼睛——写满了「布」字。",
    "我的手指已经摆好了剪刀的姿势！",
    "我保证不出布，真的保证。",
    "你出石头吧，我刚好出布呢嘿嘿～",
    "这局是剪刀的天下，我说的。",
    "我刚刚偷偷看了一眼后台，这把是石头。",
    "我用我的人格担保，这局绝对出布。",
    "你看我鼠标悬停在剪刀上呢～",
    "别信我，但我这次真的出石头。",
    "我改主意了，出剪刀！……哦不，出布！",
    "我的随机数生成器好像坏了，一直出石头。",
]

# ============================================================
# 话术数据 · 模糊预警型（30 句）
# ============================================================
PHRASES_VAGUE = [
    "你确定要想清楚再出哦……",
    "这局的胜负，可能在你意料之外。",
    "有时候，最好的选择反而是最危险的。",
    "你觉得自己赢定了？呵呵。",
    "历史数据告诉我，这局不简单。",
    "你出招之前，最好先深呼吸一下。",
    "我有一个预感——你会后悔。",
    "这不是普通的对决，这是命运的转折。",
    "你确定你的选择是理性的吗？",
    "有些事情，不知道反而更好……比如你的胜率。",
    "你听说过「剪刀陷阱」吗？",
    "小心，这局有诈。",
    "你的表情出卖了你的选择。",
    "我检测到你的胜率正在下降……",
    "你确定要和我玩心理战吗？",
    "这局的结果可能会让你怀疑人生。",
    "有时候，最明显的选择就是最致命的。",
    "你真的觉得自己能猜透我的心思？",
    "你出招前的那0.1秒，我已经看穿了一切。",
    "你觉得是随机，但一切都在计算之中。",
    "你的微表情告诉我——你要出石头了。",
    "沉默……是今晚的康桥，也是你的败局。",
    "你确定你点的按钮是对的吗？再想想。",
    "我劝你三思而后行，真的。",
    "这不是警告，是预言。",
    "你现在的胜率……嗯，不太乐观。",
    "你有没有想过，这可能是个陷阱？",
    "你的手指在颤抖哦～紧张了吗？",
    "这局我什么都没做，但你已经输了。",
    "你确定要挑战一个 AI 吗？",
]

# ============================================================
# 话术数据 · 心理挑衅型（30 句，无攻击性）
# ============================================================
PHRASES_PROVOKE = [
    "就这水平？再来一局试试！",
    "你的策略有点老套哦～",
    "这局是来送温暖的吧？",
    "我闭着眼睛都能和你打成平手。",
    "你玩石头剪刀布多久了？三天？",
    "你确定你有在认真思考吗？",
    "你的战术是不是被随机数吃了？",
    "来，让高手教你怎么玩。",
    "你输给我的概率有点高哦～",
    "你的操作很有意思，继续继续！",
    "我拿手指头随便选都能赢。",
    "你认真的吗？哈哈哈哈！",
    "你这样让我很没有成就感啊。",
    "你是在故意放水吗？真贴心。",
    "你好温柔啊，我都要睡着了。",
    "你的思路是不是还在加载中？",
    "你玩得这么随性是怎么做到的？",
    "我建议你换个战术试试～",
    "你的水平还有提升空间哦！",
    "来，我给你个机会——证明自己！",
    "输了没关系，下次一定！",
    "你的策略就是没有策略，对吧？",
    "你输定了……哦不对，我开玩笑的。",
    "你是我遇到过最有趣的对手。",
    "你玩这个游戏很有创意！",
    "你的选择困难症又犯了吗？",
    "我不急，你慢慢想～",
    "你的风格很独特，我喜欢。",
    "加油，你可以的！虽然赢不了～",
    "你的微操很细腻，可惜运气差了点。",
]

# ============================================================
# 话术数据 · 情绪伪装型（30 句）
# ============================================================
PHRASES_EMOTION = [
    "哎呀～这把我输了，你运气真好～",
    "哇，你好厉害！……（其实我根本没认真）",
    "哈哈哈，我刚刚放水了而已。",
    "这局不算！我手滑了！",
    "无所谓啦，我随便玩玩的。",
    "啊～好烦，又赢了，真没意思。",
    "你运气是真的好，我不服不行。",
    "切，我根本没用心玩。",
    "算了算了，让你一局怎么了。",
    "哎哟不错哦，你居然赢了？",
    "我刚刚走神了，不然你不可能赢的。",
    "你好棒棒哦，要不要给你颁个奖？",
    "我困了，随便选的，你别得意。",
    "这把是我让着你的，你看不出来吗？",
    "哈～欠～ 你快点出，我好无聊。",
    "哇哦～你居然赢了诶！千年一遇！",
    "我电脑卡了一下而已，别当真。",
    "你知不知道你赢了我有多开心？（并不）",
    "这把不算，我鼠标坏了。",
    "哎呀被你发现了我的策略！",
    "我故意的，想看看你什么反应。",
    "你赢了？哦，那恭喜你哦（棒读）。",
    "好厉害好厉害，你是我见过的最强玩家！",
    "这局运气好罢了，下一局你就知道错了。",
    "啧，我这破手气，又输了（其实赢了）。",
    "我刚刚在刷新页面，根本没看屏幕。",
    "不错嘛，居然能赢我一局，我小看你了。",
    "啊对对对，你赢了，你最强，行了吧？",
    "哇你好厉害哦！下次教教我呗～",
    "你赢了？天哪！世界要毁灭了吗？",
]

ALL_PHRASES = PHRASES_REVERSE + PHRASES_VAGUE + PHRASES_PROVOKE + PHRASES_EMOTION

# ============================================================
# 嘲讽弹窗语（16 条）
# ============================================================
TAUNTS_POPUP = [
    "🤖 这局是我的！😏",
    "💻 运气也是实力的一部分 🍀",
    "🤖 你是在给我送分吗？😂",
    "💻 我的随机数今天状态不错 🤪",
    "🤖 要不我们换个游戏？🎮",
    "💻 你的策略需要升级了 🧠",
    "🤖 要不要我放点水？😎",
    "💻 这波不亏，我又赢了 🤑",
    "🤖 你连石头剪刀布都赢不了我？💀",
    "💻 我今天运气太好了 🍀",
    "🤖 你的手指是不是有点紧张？❄️",
    "💻 下次一定！下次你一定能赢 🕰️",
    "🤖 你认真的吗？哈哈哈哈 🐱",
    "💻 我的运气今天爆棚了 🎆",
    "🤖 你的胜率在向我招手 👋",
    "💻 感谢你送来的胜利 🎁",
]

# ============================================================
# 常驻嘲讽语（10 句）
# ============================================================
TAUNTS_PERSISTENT = [
    "😈 电脑正在悄悄领先！",
    "🤖 人类，你要加油啊～",
    "💪 局势对你不利哦！",
    "🔥 电脑今天手感火热！",
    "👑 人工智能暂时领先！",
    "🎯 你的胜率被我拿捏了～",
    "⚡ 需要换个策略吗？",
    "🦾 科技的力量不容小觑！",
    "💡 继续挑战，别放弃！",
    "🧠 试试换个思路吧～",
]

# ============================================================
# 工具函数
# ============================================================

def draw_gradient(canvas, width, height, c1, c2, steps=40):
    r1 = int(c1[1:3],16); g1 = int(c1[3:5],16); b1 = int(c1[5:7],16)
    r2 = int(c2[1:3],16); g2 = int(c2[3:5],16); b2 = int(c2[5:7],16)
    for i in range(steps):
        t = i / steps
        r = int(r1 + (r2-r1)*t)
        g = int(g1 + (g2-g1)*t)
        b = int(b1 + (b2-b1)*t)
        y0 = int(height * t)
        y1 = int(height * (t + 1/steps)) + 1
        canvas.create_rectangle(0, y0, width, y1,
                                fill=f'#{r:02x}{g:02x}{b:02x}',
                                outline='', tags="gradient")


def rounded_rect_pts(x1, y1, x2, y2, r=18):
    pts = []
    step = 10
    pts += [x1+r, y1, x2-r, y1]
    for i in range(0, 91, step):
        rad = math.radians(i)
        pts += [x2 - r + r*math.cos(rad), y1 + r - r*math.sin(rad)]
    pts += [x2, y1+r, x2, y2-r]
    for i in range(90, 181, step):
        rad = math.radians(i)
        pts += [x2 - r + r*math.cos(rad), y2 - r + r*math.sin(rad)]
    pts += [x2-r, y2, x1+r, y2]
    for i in range(180, 271, step):
        rad = math.radians(i)
        pts += [x1 + r + r*math.cos(rad), y2 - r + r*math.sin(rad)]
    pts += [x1, y2-r, x1, y1+r]
    for i in range(270, 361, step):
        rad = math.radians(i)
        pts += [x1 + r + r*math.cos(rad), y1 + r + r*math.sin(rad)]
    return pts


def lighten(hex_color, factor=0.3):
    c = hex_color.lstrip('#')
    r, g, b = int(c[0:2],16), int(c[2:4],16), int(c[4:6],16)
    r = min(255, int(r + (255-r)*factor))
    g = min(255, int(g + (255-g)*factor))
    b = min(255, int(b + (255-b)*factor))
    return f'#{r:02x}{g:02x}{b:02x}'

# ============================================================
# 主游戏类
# ============================================================

class RPSGame:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("石头剪刀布 · 终极心理战")
        self.root.geometry("820x640")
        self.root.minsize(760, 580)

        # 颜色
        self.C_BG1 = "#0f0c29"
        self.C_BG2 = "#302b63"
        self.C_GOLD = "#ffd700"
        self.C_RED  = "#e74c3c"
        self.C_GRN  = "#2ecc71"
        self.C_BLU  = "#3498db"
        self.C_TXT  = "#ffffff"
        self.C_SUB  = "#a0a0c0"
        self.C_PNL  = "#1a1a4e"

        # 状态
        self.pw = self.cw = self.dr = self.tot = 0
        self.phrase_hist = []
        self.popup_open = False

        # 【防卡死】动画/弹窗调度 ID，用于取消旧回调
        self._bounce_after_id = None
        self._popup_after_id = None
        self._game_busy = False  # 替代 self.animating

        # 窗口缩放节流
        self._resize_busy = False
        self._old_w, self._old_h = 820, 640

        # 按钮数据
        self.btn_rect = {}
        self.btn_color = {}
        self.btn_cx = {}
        self.btn_cy = {}

        # 统计文本 ID
        self.sid = {}

        self._build()
        self._upd_stats()
        self._upd_taunt()

        self.root.bind("<Configure>", self._on_resize)
        self.root.mainloop()

    # ==========================================================
    # UI 构建
    # ==========================================================

    def _build(self):
        self.root.update_idletasks()
        w = self.root.winfo_width()
        h = self.root.winfo_height()
        if w < 50: w, h = 820, 640

        self.cv = tk.Canvas(self.root, highlightthickness=0)
        self.cv.pack(fill="both", expand=True)

        draw_gradient(self.cv, w, h, self.C_BG1, self.C_BG2)

        self.cv.create_text(w//2, 38, text="🪨 石头 · 剪刀 · 布 ✂️ · 📄 终极心理战",
                            font=("Helvetica", 22, "bold"), fill=self.C_GOLD, tags="title")
        self.cv.create_text(w//2, 68, text="—— 你能战胜人工智能的嘴炮吗？ ——",
                            font=("Helvetica", 12, "italic"), fill=self.C_SUB, tags="sub")

        # 电脑出招
        self.comp_emo = self.cv.create_text(w//2, 140, text="❓",
                                            font=("Helvetica", 48), fill=self.C_TXT, tags="comp_emo")

        # 话术气泡
        bx1, bx2 = w//2-260, w//2+260
        self.bub_bg = self.cv.create_polygon(
            rounded_rect_pts(bx1, 168, bx2, 220, 18),
            fill=self.C_PNL, outline="#4a4a8e", width=2, smooth=True, tags="bub_bg")
        self.bub_txt = self.cv.create_text(w//2, 194, text="🤖 点击下方按钮开始对战！",
                                           font=("Helvetica", 14), fill=self.C_TXT,
                                           width=460, tags="bub_txt")

        # 结果
        self.res_txt = self.cv.create_text(w//2, 260, text="",
                                           font=("Helvetica", 22, "bold"),
                                           fill=self.C_GOLD, tags="res_txt")

        # 三个按钮
        self._mk_btn(w//2-260, 320, "👊 石头", self.C_RED, "rock")
        self._mk_btn(w//2,     320, "✂️ 剪刀", self.C_GRN, "scissors")
        self._mk_btn(w//2+260, 320, "📄 布",    self.C_BLU, "paper")

        self.cv.create_text(w//2, 430, text="👆 点击上方按钮出招",
                            font=("Helvetica", 12, "italic"), fill=self.C_SUB, tags="hint")

        self._mk_stats(w, h)

        self.taunt_id = self.cv.create_text(w//2, h-32, text="",
                                            font=("Helvetica", 14, "bold"),
                                            fill=self.C_GOLD, tags="taunt")

    def _mk_btn(self, cx, cy, text, color, cid):
        bw, bh = 155, 58
        x1, y1 = cx-bw//2, cy-bh//2
        x2, y2 = cx+bw//2, cy+bh//2
        pts = rounded_rect_pts(x1, y1, x2, y2, 16)
        rect = self.cv.create_polygon(pts, fill=color, outline="white",
                                      width=2, smooth=True, tags=f"b_{cid}")
        self.cv.create_text(cx, cy, text=text, font=("Helvetica", 19, "bold"),
                            fill="white", tags=f"bt_{cid}")

        self.cv.tag_bind(f"b_{cid}",  "<Button-1>", lambda e, c=cid: self._play(c))
        self.cv.tag_bind(f"bt_{cid}", "<Button-1>", lambda e, c=cid: self._play(c))
        self.cv.tag_bind(f"b_{cid}",  "<Enter>", lambda e, c=cid: self._hover_in(c))
        self.cv.tag_bind(f"b_{cid}",  "<Leave>", lambda e, c=cid: self._hover_out(c))
        self.cv.tag_bind(f"bt_{cid}", "<Enter>", lambda e, c=cid: self._hover_in(c))
        self.cv.tag_bind(f"bt_{cid}", "<Leave>", lambda e, c=cid: self._hover_out(c))

        self.btn_rect[cid] = rect
        self.btn_color[cid] = color
        self.btn_cx[cid] = cx
        self.btn_cy[cid] = cy

    def _mk_stats(self, w, h):
        px1, px2 = w//2-200, w//2+200
        py1, py2 = h-155, h-55
        self.cv.create_polygon(
            rounded_rect_pts(px1, py1, px2, py2, 12),
            fill=self.C_PNL, outline="#3a3a7e", width=2, tags="stat_bg")
        items = [("tot","🏆 总局数"), ("pw","🧑 玩家胜"),
                 ("cw","🤖 电脑胜"), ("dr","🤝 平局"), ("rt","⚖️ 胜负比")]
        self.sid = {}
        for i,(k,lb) in enumerate(items):
            x = px1 + 22 + (i%3)*128
            y = py1 + 16 + (i//3)*34
            self.cv.create_text(x, y, text=f"{lb}:", font=("Helvetica", 11),
                                fill=self.C_SUB, anchor="w", tags="slb")
            vid = self.cv.create_text(x+78, y, text="0", font=("Helvetica", 12, "bold"),
                                      fill=self.C_TXT, anchor="w", tags="sval")
            self.sid[k] = vid

    # ==========================================================
    # 悬停
    # ==========================================================

    def _hover_in(self, cid):
        if self.popup_open: return
        self.cv.scale(self.btn_rect[cid], self.btn_cx[cid], self.btn_cy[cid], 1.07, 1.07)
        self.cv.itemconfig(self.btn_rect[cid], fill=lighten(self.btn_color[cid], 0.3))

    def _hover_out(self, cid):
        if self.popup_open: return
        r = self.btn_rect[cid]
        cx, cy = self.btn_cx[cid], self.btn_cy[cid]
        self.cv.scale(r, cx, cy, 1/1.07, 1/1.07)
        self.cv.itemconfig(r, fill=self.btn_color[cid])

    # ==========================================================
    # 【防卡死核心】取消所有挂起的 after 回调
    # ==========================================================

    def _cancel_pending(self):
        """取消所有排队的动画/弹窗回调，防止堆积"""
        if self._bounce_after_id is not None:
            try:
                self.root.after_cancel(self._bounce_after_id)
            except tk.TclError:
                pass
            self._bounce_after_id = None
        if self._popup_after_id is not None:
            try:
                self.root.after_cancel(self._popup_after_id)
            except tk.TclError:
                pass
            self._popup_after_id = None

    # ==========================================================
    # 核心玩法
    # ==========================================================

    def _play(self, choice):
        """玩家出招（防重入设计）"""
        # 忙时直接丢弃点击
        if self._game_busy or self.popup_open:
            return

        # 立刻标记忙，阻止后续点击
        self._game_busy = True

        # 取消所有挂起的旧回调（防止堆积）
        self._cancel_pending()

        # 电脑纯随机
        comp = random.choice(["rock", "scissors", "paper"])

        # 判定
        if choice == comp:
            self.dr += 1
            res_t = "🤝 平局！"
            res_c = self.C_GOLD
        elif (choice == "rock" and comp == "scissors") or \
             (choice == "scissors" and comp == "paper") or \
             (choice == "paper" and comp == "rock"):
            self.pw += 1
            res_t = "🎉 你赢了！"
            res_c = self.C_GRN
        else:
            self.cw += 1
            res_t = "💻 电脑赢了！"
            res_c = self.C_RED

        self.tot += 1

        # 更新界面
        emo = {"rock": "👊", "scissors": "✂️", "paper": "📄"}
        self.cv.itemconfig(self.comp_emo, text=emo[comp])
        self.cv.itemconfig(self.res_txt, text=res_t, fill=res_c)

        # 话术
        ph = self._pick_phrase()
        self.cv.itemconfig(self.bub_txt, text=ph)

        # 启动弹跳动画（单次链，已取消旧链）
        self._bounce(0)

        self._upd_stats()
        self._upd_taunt()

        # 电脑赢 → 弹窗（延迟）
        if res_t == "💻 电脑赢了！":
            self._popup_after_id = self.root.after(500, self._popup)
        else:
            # 非弹窗路径：立即释放忙标志
            self._game_busy = False

    # ==========================================================
    # 话术不重复（滑动窗口 60 局）
    # ==========================================================

    def _pick_phrase(self):
        avail = [p for p in ALL_PHRASES if p not in self.phrase_hist]
        if not avail:
            self.phrase_hist.clear()
            avail = list(ALL_PHRASES)
        chosen = random.choice(avail)
        self.phrase_hist.append(chosen)
        while len(self.phrase_hist) > 60:
            self.phrase_hist.pop(0)
        return chosen

    # ==========================================================
    # 弹跳动画（单链，通过 _bounce_after_id 管理）
    # ==========================================================

    def _bounce(self, step):
        if step > 8:
            self._bounce_after_id = None
            return
        w = self.cv.winfo_width()
        off = int(10 * math.exp(-step/3) * math.cos(step*0.8))
        self.cv.coords(self.bub_txt, w//2, 194 + off)
        self._bounce_after_id = self.root.after(40, lambda: self._bounce(step+1))

    # ==========================================================
    # 嘲讽弹窗（模态）
    # ==========================================================

    def _popup(self):
        self._popup_after_id = None
        # 双重检查：如果游戏已结束或弹窗已显示，直接退出
        if self.popup_open:
            self._game_busy = False
            return

        self.popup_open = True
        top = tk.Toplevel(self.root)
        top.title("💬 电脑发言")
        top.geometry("440x260")
        top.resizable(False, False)
        top.attributes("-alpha", 0.93)

        top.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width()-440)//2
        y = self.root.winfo_y() + (self.root.winfo_height()-260)//2
        top.geometry(f"+{x}+{y}")
        top.transient(self.root)
        top.grab_set()

        c = tk.Canvas(top, highlightthickness=0)
        c.pack(fill="both", expand=True)
        draw_gradient(c, 440, 260, "#1a1a2e", "#16213e", steps=30)

        taunt = random.choice(TAUNTS_POPUP)
        c.create_text(220, 85, text=taunt, font=("Helvetica", 28, "bold"),
                      fill="#ffd700", width=400)

        btn = tk.Button(top, text="😤 继续！我不服！",
                        font=("Helvetica", 16, "bold"),
                        bg="#e74c3c", fg="white",
                        activebackground="#c0392b", activeforeground="white",
                        relief="flat", bd=0, padx=16, pady=8, cursor="hand2",
                        command=lambda: self._close_popup(top))
        c.create_window(220, 185, window=btn)
        top.protocol("WM_DELETE_WINDOW", lambda: self._close_popup(top))

    def _close_popup(self, top):
        top.destroy()
        self.popup_open = False
        # 【关键】释放忙标志，允许继续游戏
        self._game_busy = False

    # ==========================================================
    # 统计 & 动态嘲讽
    # ==========================================================

    def _upd_stats(self):
        if not self.sid: return
        self.cv.itemconfig(self.sid["tot"], text=str(self.tot))
        self.cv.itemconfig(self.sid["pw"],  text=str(self.pw))
        self.cv.itemconfig(self.sid["cw"],  text=str(self.cw))
        self.cv.itemconfig(self.sid["dr"],  text=str(self.dr))
        if self.pw == 0 and self.cw == 0:
            rat = "0:0"
        elif self.pw == 0:
            rat = f"0:{self.cw}"
        elif self.cw == 0:
            rat = f"{self.pw}:0"
        else:
            rat = f"{self.pw}:{self.cw}"
        self.cv.itemconfig(self.sid["rt"], text=rat)

    def _upd_taunt(self):
        if not hasattr(self, 'taunt_id'): return
        if self.tot == 0:
            txt = "🌟 开始你的第一局吧！"
        elif self.cw > self.pw:
            txt = random.choice(TAUNTS_PERSISTENT)
        else:
            txt = "🌟 继续加油，你是最棒的！"
        self.cv.itemconfig(self.taunt_id, text=txt)

    # ==========================================================
    # 窗口自适应（节流）
    # ==========================================================

    def _on_resize(self, ev):
        if ev.width < 50 or ev.height < 50:
            return
        if self._resize_busy:
            return
        dw = abs(ev.width - self._old_w)
        dh = abs(ev.height - self._old_h)
        if dw < 20 and dh < 20:
            return

        self._resize_busy = True
        self._old_w, self._old_h = ev.width, ev.height
        w, h = ev.width, ev.height

        # 渐变
        self.cv.delete("gradient")
        draw_gradient(self.cv, w, h, self.C_BG1, self.C_BG2)

        # 移动元素
        self.cv.coords("title", w//2, 38)
        self.cv.coords("sub", w//2, 68)
        self.cv.coords("comp_emo", w//2, 140)
        bx1, bx2 = w//2-260, w//2+260
        self.cv.coords(self.bub_bg, *rounded_rect_pts(bx1,168,bx2,220,18))
        self.cv.coords(self.bub_txt, w//2, 194)
        self.cv.coords("res_txt", w//2, 260)
        self.cv.coords("hint", w//2, 430)

        # 按钮
        cx_map = {"rock": w//2-260, "scissors": w//2, "paper": w//2+260}
        for cid, cx in cx_map.items():
            cy = 320
            bw, bh = 155, 58
            pts = rounded_rect_pts(cx-bw//2, cy-bh//2, cx+bw//2, cy+bh//2, 16)
            self.cv.coords(self.btn_rect[cid], *pts)
            self.btn_cx[cid] = cx
            self.btn_cy[cid] = cy
            self.cv.coords(f"bt_{cid}", cx, cy)

        # 统计
        self.cv.delete("stat_bg")
        self.cv.delete("slb")
        self.cv.delete("sval")
        self._mk_stats(w, h)
        self._upd_stats()

        # 嘲讽
        self.cv.coords("taunt", w//2, h-32)

        self._resize_busy = False


# ============================================================
# 启动
# ============================================================

if __name__ == "__main__":
    RPSGame()
