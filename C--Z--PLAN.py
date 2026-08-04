#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
☀️ 暑假玩什么？—— 2026暑期选择器 (初中生专属版)
纯 tkinter · 零花钱友好 · 无需手机 · 超多户外活动
"""

import tkinter as tk
from tkinter import ttk, messagebox
import random
from dataclasses import dataclass
from typing import List, Optional

# ============================================================
# 推荐条目
# ============================================================
@dataclass
class Recommendation:
    name: str
    category: str
    subcategory: str
    description: str
    hot_label: str
    cost: str
    solo_friendly: bool
    social: bool
    platform: str
    url: str = ""

# ============================================================
# 🎯 2026年暑期推荐数据库（初中生专属·户外+免费为主）
# ============================================================
RECOMMENDATIONS: List[Recommendation] = [

    # ======================== 🎮 游戏篇（全部低价/免费PC游戏） ========================
    Recommendation("我的世界 (Minecraft)", "游戏", "创造生存",
        "全球销量第一的游戏！方块世界里建房子、挖矿、打怪、种地。网易版免费玩，Java版加MOD无限可能。一个人是建筑师，和朋友联机是整个暑假的快乐源泉。",
        "⭐永远的神", "💰免费(网易版)", True, True, "电脑(低配也能跑)",
        "https://mc.163.com/"),
    Recommendation("星露谷物语 (Stardew Valley)", "游戏", "农场模拟",
        "继承爷爷的农场，种菜、钓鱼、挖矿、交朋友。像素画风超治愈，一玩就停不下来。48块能玩几百小时，史上最值游戏之一。",
        "⭐治愈神作", "💸约¥48", True, True, "电脑(低配也能跑)"),
    Recommendation("泰拉瑞亚 (Terraria)", "游戏", "沙盒冒险",
        "2D版我的世界+恶魔城！挖矿打BOSS、造装备、建基地。经常打折只要18块，内容多到玩不完。和同学联机打BOSS超爽。",
        "⭐神作白菜价", "💸约¥18-36", True, True, "电脑(低配也能跑)"),
    Recommendation("植物大战僵尸", "游戏", "塔防",
        "经典永不过时！种植物打僵尸，关卡设计精妙绝伦。电脑免费就能玩，配置要求极低。十几年了还是那么好玩，没玩过一定要试试。",
        "⭐经典免费", "💰完全免费", True, False, "电脑(低配也能跑)"),
    Recommendation("小丑牌 (Balatro)", "游戏", "肉鸽卡牌",
        "扑克牌+肉鸽，规则五分钟学会，好玩到停不下来。2024年独立游戏黑马，电脑配置要求极低。写完作业来一把（然后天就亮了）。",
        "⭐独立神作", "💸约¥54", True, False, "电脑(低配也能跑)"),
    Recommendation("空洞骑士 (Hollow Knight)", "游戏", "类银河城",
        "手绘昆虫世界冒险！画面美到每一帧都是壁纸。难度有点高但成就感爆棚。经常打折只要二十几块，内容量远超价格。",
        "⭐独立精品", "💸约¥24-48", True, False, "电脑(低配也能跑)"),
    Recommendation("B站云游戏 / 免费小游戏", "游戏", "零成本",
        "B站搜「游戏实况」云通关大作；4399上有海量免费小游戏：黄金矿工、火柴人、闪客快打……不花一分钱也能玩一整个暑假。",
        "💰真·零花钱", "💰完全免费", True, False, "电脑浏览器"),
    Recommendation("Scratch 自己做游戏", "游戏", "编程创造",
        "用Scratch（免费，拖拽式编程）自己做小游戏！飞机大战、跑酷、弹球……做完分享给同学玩。玩别人游戏是快乐，让别人玩自己的游戏是双倍快乐。",
        "🆕创造的快乐", "💰完全免费", True, True, "电脑浏览器"),

    # ======================== 🏕️ 活动篇 ========================

    # ======= 户外运动（超多） =======
    Recommendation("每天晨跑/夜跑", "活动", "户外运动",
        "暑假最容易坚持的运动！早上趁凉快跑2公里，或者晚饭后和爸妈散步慢跑。不需要任何器材，一双运动鞋就能出发。坚持一个暑假，开学体测轻松满分。",
        "📰零成本运动", "💰完全免费", True, True, "小区/公园/河边"),
    Recommendation("跳绳挑战", "活动", "户外运动",
        "一根跳绳只要10块钱，却是最燃脂的运动！每天跳500下，一个暑假长高3厘米不是梦。可以在楼下空地跳，还能约同学PK看谁跳得多。",
        "📰长高神器", "💰跳绳约¥10", True, True, "楼下空地"),
    Recommendation("学会骑自行车", "活动", "户外运动",
        "如果还不会骑车，暑假正是学的最好时机！借爸妈或同学的自行车，在小区或公园里练。会骑车以后能去的地方一下子大了十倍，自由的感觉无价。",
        "📰自由技能", "💰借用免费", True, True, "小区/公园"),
    Recommendation("自行车探索城市", "活动", "户外探索",
        "骑上自行车探索从没去过的街区：河边绿道、老城墙、新建的公园、郊外田野……带上一瓶水一个面包，花一个下午去冒险。零成本，大收获。",
        "📰小探险家", "💰几乎免费", True, True, "城市各处"),
    Recommendation("公园徒步/爬山", "活动", "户外探索",
        "搜一下你家附近的公园或小山，周末让爸妈带你去爬山徒步。带上水壶和零食，爬到山顶看风景。很多城市公园免费开放，亲近大自然的最好方式。",
        "📰亲近自然", "💰完全免费", True, True, "公园/山"),
    Recommendation("钓龙虾 / 捉知了", "活动", "自然野趣",
        "暑假最经典的户外活动！河边一根线+一小块肉就能钓龙虾，树下找蝉蜕做标本，草丛里捉蚂蚱、看蚂蚁搬家。80后爸妈最美的童年回忆，现在该你了。",
        "📰童年野趣", "💰几乎免费", True, True, "河边/公园/树林"),
    Recommendation("公园观鸟/认植物", "活动", "自然观察",
        "带上一本从图书馆借的《常见鸟类图鉴》或《植物识别手册》，去公园里当半天「博物学家」。看到不认识的鸟拍下来回家查，比刷视频有意思一百倍。",
        "📰小小博物家", "💰借书免费", True, True, "公园/湿地"),
    Recommendation("打篮球/踢足球", "活动", "户外运动",
        "约上同学或小区里的小伙伴，去免费篮球场或草坪踢球。一个球几十块大家可以凑钱买。出汗的感觉比空调房打游戏爽多了，还能长个子！",
        "📰运动社交", "💰凑钱买球约¥30", False, True, "小区/学校操场"),
    Recommendation("打乒乓球/羽毛球", "活动", "户外运动",
        "小区或公园里免费乒乓球台多的是！一副乒乓球拍20块、羽毛球拍30块就能入门。约同学对打，技术越练越好，开学你就是班里的球王。",
        "📰球王之路", "💰球拍约¥20-50", True, True, "小区/公园"),
    Recommendation("学会游泳", "活动", "户外运动",
        "暑假学游泳是实用技能第一名！很多城市公共游泳馆学生票只要10-20块。每天泡在水里又凉快又锻炼，开学多一项保命技能，爸妈也更放心。",
        "📰夏日必备", "💰学生票¥10-20/次", True, True, "公共游泳馆"),
    Recommendation("飞盘 / 踢毽子", "活动", "户外运动",
        "一个飞盘20块、一个毽子5块钱，玩一整个暑假！公园草地上和同学扔飞盘，或者比赛踢毽子看谁多。规则简单，快乐翻倍，成本几乎为零。",
        "📰草地快乐", "💰约¥5-20", False, True, "公园/小区草坪"),
    Recommendation("户外写生 / 摄影", "活动", "户外创作",
        "带一个本子一支铅笔去公园写生，或者借爸妈的相机/旧手机去拍城市风景。不必专业，画得开心拍得高兴就行。暑假结束你能攒一本自己的作品集。",
        "📰小艺术家", "💰纸笔约¥10", True, True, "公园/街头"),
    Recommendation("帮爸妈买菜/跑腿", "活动", "户外生活",
        "主动帮爸妈去菜市场买菜！认识各种蔬菜水果，学会挑新鲜的，还能和摊贩阿姨叔叔聊天。既帮了家里的忙又锻炼了生活能力，爸妈开心你也有成就感。",
        "📰家务小能手", "💰倒赚零花钱", True, True, "菜市场/超市"),

    # ======= 室内免费/极低成本活动 =======
    Recommendation("B站免费学技能", "活动", "自学充电",
        "B站是全中国最大的免费学习网站！学画画、学吉他入门、学魔术、学做菜、学摄影……搜「零基础入门」啥都有。暑假每天一小时，开学变身技能达人。",
        "🔥免费宝藏", "💰完全免费", True, False, "电脑"),
    Recommendation("暑假读书计划", "活动", "阅读",
        "去市图书馆办张借书卡（完全免费！），暑假借5本书读完。科幻、奇幻、冒险、历史……每天读一小时，作文水平蹭蹭涨。图书馆空调免费吹，夏天最佳避暑地。",
        "📰自我投资", "💰借书卡免费", True, False, "图书馆/家里"),
    Recommendation("练字 / 学画画", "活动", "书法绘画",
        "一本字帖10块钱，一支钢笔20块，每天练半小时。或者铅笔+白纸学素描，B站免费教程超多。两个月后字迹变化自己都惊讶，画画作品贴满房间当装饰。",
        "📰修身养性", "💰材料约¥10-30", True, False, "家里"),
    Recommendation("跟爸妈学做菜", "活动", "生活技能",
        "让爸妈教你做几道家常菜：番茄炒蛋、蛋炒饭、可乐鸡翅、包饺子……暑假能吃自己做的饭超有成就感。材料家里就有，成本为零，还能帮爸妈分担家务。",
        "📰小厨神", "💰家里食材", True, True, "家里厨房"),
    Recommendation("折纸/剪纸/手工", "活动", "手工创造",
        "一张纸就能创造整个世界！折纸飞机大赛、剪窗花、做纸模型。B站有海量免费教程，材料就是家里废纸和旧报纸。成本为零，创意无限。",
        "📰指尖魔法", "💰完全免费", True, True, "家里"),
    Recommendation("写日记 / 暑假手账", "活动", "记录生活",
        "一个本子一支笔，记录暑假每一天的有趣瞬间。贴门票、画小画、写感想。开学翻看满满一本回忆，以后长大了再看会感动到哭。",
        "📰时光胶囊", "💰本子约¥5-15", True, False, "家里"),
    Recommendation("整理房间/断舍离", "活动", "整理收纳",
        "暑假花一天彻底整理自己的房间！把旧书旧玩具整理出来，不用的捐掉或卖掉。一个整洁的房间让心情变好，爸妈看到也会猛夸你长大了。",
        "📰焕然一新", "💰倒赚零花钱", True, False, "家里"),
    Recommendation("学一首歌/一支舞", "活动", "才艺",
        "选一首喜欢的歌，跟着B站教程学唱或学跳。没有观众也没关系，对着镜子练。开学文艺汇演或班级活动时露一手，惊呆全班同学。",
        "📰才艺少年", "💰完全免费", True, False, "家里"),
    Recommendation("学魔方/转笔/手指极限", "活动", "指尖技巧",
        "一个魔方10块钱，B站教程从入门到竞速。或者练转笔（一支笔就行），练手指滑板。这些小技巧随时能秀，同学看了直呼牛。",
        "📰炫酷技能", "💰魔方约¥10", True, False, "家里"),

    # ======= 社交聚会（极低成本） =======
    Recommendation("同学聚会·桌游派对", "活动", "社交聚会",
        "叫三五好友来家里：UNO牌（15块）、大富翁、狼人杀（免费打印角色卡）、扑克牌（5块）。或者一起写暑假作业互相帮助，写完再痛快玩。成本极低，快乐翻倍。",
        "🔥社交快乐", "💰约¥5-20", False, True, "家里"),
    Recommendation("和同学组队写作业", "活动", "学习互助",
        "约同学互相监督写暑假作业，遇到难题一起讨论。写完作业剩下的时间尽情玩，再也不用开学前疯狂补。学霸带飞，友谊和成绩双丰收。",
        "📰抱团学习", "💰完全免费", False, True, "家里/图书馆"),
    Recommendation("和同学比赛背单词", "活动", "学习竞赛",
        "和好朋友约定每天背20个英语单词，互相打卡检查。谁输了请对方吃一根冰棍（2块钱）。暑假下来词汇量暴涨，开学英语课如鱼得水。",
        "📰趣味学习", "💰约¥2/次", False, True, "线上/家里"),
    Recommendation("和同学玩纸牌/下棋", "活动", "棋牌对决",
        "一副象棋15块、一副扑克5块，和同学杀一个下午。象棋、五子棋、斗地主、21点……动脑子比打游戏还有意思。输了做俯卧撑，赢了吹牛一整天。",
        "📰脑力对决", "💰约¥5-15", False, True, "家里/小区石桌"),

    # ======= 影视/观赛（免费/低价） =======
    Recommendation("经典电影/纪录片马拉松", "活动", "观影",
        "豆瓣Top250电影清单，B站大量免费纪录片：《地球脉动》《蓝色星球》《河西走廊》……暑假每天一部，开阔眼界不花钱。比刷短视频有意思一百倍。",
        "📰开阔眼界", "💰完全免费", True, False, "电脑"),
    Recommendation("2026世界杯家庭观赛", "活动", "体育盛事",
        "🏆 2026年6-7月世界杯！和爸妈一起在电视上看球，认识球星、了解规则。如果中国队进了世界杯那更是历史性时刻！啃着西瓜看球赛，免费的家庭欢乐时光。",
        "🔥全球盛事", "💰电视免费", True, True, "家里电视"),
    Recommendation("暑假家庭电影日", "活动", "家庭时光",
        "周末让爸妈带你去看一场暑期档电影，或者在家用电脑一起看。重要的不是看什么，是全家窝在一起吃零食、讨论剧情的温暖时光。",
        "📰家庭时光", "🎫电影票约¥40", True, True, "电影院/家里"),

    # ======= 社会实践 =======
    Recommendation("暑假志愿服务", "活动", "公益实践",
        "去社区报名当小志愿者：整理图书室、帮老人读报、垃圾分类宣传……不仅充实暑假，还能盖社会实践章（很多学校要求），认识热心的叔叔阿姨和哥哥姐姐。",
        "📰有意义", "💰完全免费", False, True, "社区/街道"),
    Recommendation("摆摊/跳蚤市场", "活动", "社会实践",
        "把家里不用的旧书、旧玩具整理出来，周末去小区或公园摆个小摊。定价1-5块钱，体验当老板的感觉。赚到的钱给爸妈买个小礼物，超有成就感。",
        "📰小老板体验", "💰倒赚零花钱", True, True, "小区/公园"),
    Recommendation("种一盆植物", "活动", "自然观察",
        "一颗绿豆、一个酸奶盒、一点棉花就能种出豆芽。或者花5块钱买包花种子种在阳台花盆里。每天浇水观察它长大，一个暑假看着生命从种子变成绿植。",
        "📰生命奇迹", "💰种子约¥2-5", True, False, "家里阳台"),
]

# ============================================================
# 颜色主题
# ============================================================
C = {
    "bg":       "#f0f4f8",
    "sidebar":  "#1e293b",
    "header":   "#0ea5e9",
    "gold":     "#f59e0b",
    "gold_hv":  "#d97706",
    "slate":    "#334155",
    "active":   "#0ea5e9",
    "hot":      "#fef2f2",
    "new":      "#f0fdf4",
    "free":     "#f0fdf4",
    "classic":  "#faf5ff",
    "status":   "#e2e8f0",
    "white":    "#ffffff",
    "text":     "#1e293b",
    "muted":    "#64748b",
}

# ============================================================
# 主应用
# ============================================================
class App:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("☀️ 暑假玩什么？2026 · 初中生版")
        self.root.geometry("680x510")
        self.root.minsize(580, 420)
        self.root.configure(bg=C["bg"])

        self.current_filter: Optional[str] = None
        self.search_text = ""
        self.animating = False
        self.filtered_data: List[Recommendation] = list(RECOMMENDATIONS)

        self._center()
        self._build()
        self._refresh()

    def _center(self):
        self.root.update_idletasks()
        w, h = 680, 510
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        self.root.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")

    # ================================================================
    # UI 构建
    # ================================================================
    def _build(self):
        # ---- 标题栏 ----
        hdr = tk.Frame(self.root, bg=C["header"], height=52)
        hdr.pack(fill=tk.X, side=tk.TOP)
        hdr.pack_propagate(False)
        tk.Label(hdr, text="☀️  暑 假 玩 什 么 ？  2026  初中生专属版",
                 font=("微软雅黑", 16, "bold"), fg="white", bg=C["header"]).pack(expand=True)

        # ---- 主体 ----
        body = tk.Frame(self.root, bg=C["bg"])
        body.pack(fill=tk.BOTH, expand=True)

        # === 左侧导航 ===
        nav = tk.Frame(body, bg=C["sidebar"], width=145)
        nav.pack(fill=tk.Y, side=tk.LEFT)
        nav.pack_propagate(False)

        tk.Label(nav, text="📂  分  类", font=("微软雅黑", 10, "bold"),
                 fg=C["status"], bg=C["sidebar"]).pack(pady=(14, 8))

        btns_def = [
            ("🎲  随 机 抽 取",   None,         True),
            ("📋  全 部 推 荐",   None,         False),
            ("🎮  电 脑 游 戏",   "游戏",       False),
            ("🏕️  活 动 出 行",   "活动",       False),
            ("🌳  户 外 活 动",   "__outdoor__", False),
            ("🔥  时 事 热 点",   "__hot__",    False),
            ("💰  完 全 免 费",   "__free__",   False),
            ("👥  和 朋 友 玩",   "__social__", False),
            ("🧘  一 个 人 玩",   "__solo__",   False),
        ]

        self.nav_btns = {}
        for text, fv, is_rand in btns_def:
            bg = C["gold"] if is_rand else C["slate"]
            fg = "#1e293b" if is_rand else "#e2e8f0"
            btn = tk.Button(nav, text=text, font=("微软雅黑", 12), bg=bg, fg=fg,
                            activebackground=C["active"], activeforeground="white",
                            relief=tk.FLAT, cursor="hand2", anchor="center",
                            padx=10, pady=10, bd=0, highlightthickness=0)
            btn.pack(fill=tk.X, padx=8, pady=5)
            btn.configure(command=lambda f=fv, r=is_rand, b=btn: self._nav_click(f, r, b))
            key = "__rand__" if is_rand else (fv or "__all__")
            self.nav_btns[key] = btn

        tk.Label(nav, text="v2026.07 初中生版", font=("微软雅黑", 8),
                 fg="#64748b", bg=C["sidebar"]).pack(side=tk.BOTTOM, pady=8)

        # === 右侧 ===
        rhs = tk.Frame(body, bg=C["bg"])
        rhs.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)

        # 搜索栏
        sf = tk.Frame(rhs, bg=C["bg"])
        sf.pack(fill=tk.X, padx=14, pady=(12, 2))
        tk.Label(sf, text="🔍", font=("微软雅黑", 12), bg=C["bg"]).pack(side=tk.LEFT, padx=(0, 4))
        self.sv = tk.StringVar()
        self.sv.trace_add("write", lambda *_: self._search())
        self._placeholder = "搜索名称或类别..."
        se = tk.Entry(sf, textvariable=self.sv, font=("微软雅黑", 11),
                      relief=tk.FLAT, bg="white", fg=C["text"], insertbackground=C["active"])
        se.pack(fill=tk.X, side=tk.LEFT, expand=True, ipady=5)
        self._add_placeholder(se, self._placeholder)

        # 列表
        lf = tk.Frame(rhs, bg="white")
        lf.pack(fill=tk.BOTH, expand=True, padx=14, pady=(2, 6))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("S.Treeview", background="white", foreground=C["text"],
                        rowheight=34, fieldbackground="white", font=("微软雅黑", 10), borderwidth=0)
        style.configure("S.Treeview.Heading", background="#f1f5f9", foreground="#475569",
                        font=("微软雅黑", 9, "bold"), borderwidth=0, relief=tk.FLAT)
        style.map("S.Treeview", background=[("selected", C["active"])],
                  foreground=[("selected", "white")])

        cols = ("tag", "name", "cat", "cost", "platform")
        self.tree = ttk.Treeview(lf, columns=cols, show="headings",
                                 selectmode="browse", style="S.Treeview")
        self.tree.heading("tag",      text=" 标签 ")
        self.tree.heading("name",     text=" 名称 ")
        self.tree.heading("cat",      text=" 类别 ")
        self.tree.heading("cost",     text=" 费用 ")
        self.tree.heading("platform", text=" 场地/平台 ")

        self.tree.column("tag",      width=105, anchor="center", stretch=False)
        self.tree.column("name",     width=230, anchor="w")
        self.tree.column("cat",      width=80,  anchor="center")
        self.tree.column("cost",     width=125, anchor="center")
        self.tree.column("platform", width=125, anchor="center")

        sb = ttk.Scrollbar(lf, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        sb.pack(fill=tk.Y, side=tk.RIGHT)
        self.tree.bind("<Double-1>", lambda e: self._detail())

        # 状态栏
        st = tk.Frame(self.root, bg=C["status"], height=26)
        st.pack(fill=tk.X, side=tk.BOTTOM)
        st.pack_propagate(False)
        self.st_lbl = tk.Label(st, text="", font=("微软雅黑", 9), fg=C["muted"],
                               bg=C["status"], anchor="w")
        self.st_lbl.pack(fill=tk.X, padx=12, pady=2)

    def _add_placeholder(self, entry, ph):
        def fi(e):
            if entry.get() == ph:
                entry.delete(0, tk.END); entry.configure(fg=C["text"])
        def fo(e):
            if not entry.get():
                entry.insert(0, ph); entry.configure(fg="#94a3b8")
        entry.insert(0, ph); entry.configure(fg="#94a3b8")
        entry.bind("<FocusIn>", fi); entry.bind("<FocusOut>", fo)

    # ================================================================
    # 导航
    # ================================================================
    def _nav_click(self, fv, is_rand, btn):
        if is_rand:
            self._random()
            return
        self.current_filter = fv
        self.sv.set("")
        self._highlight(fv or "__all__")
        self._refresh()

    def _highlight(self, key):
        for k, b in self.nav_btns.items():
            if k == key:
                b.configure(bg=C["active"], fg="white")
            elif k == "__rand__":
                b.configure(bg=C["gold"], fg="#1e293b")
            else:
                b.configure(bg=C["slate"], fg="#e2e8f0")

    def _search(self):
        raw = self.sv.get()
        self.search_text = "" if raw == self._placeholder else raw.strip()
        self._refresh()

    # ================================================================
    # 筛选
    # ================================================================
    # 户外活动关键词
    OUTDOOR_KEYWORDS = ["户外", "公园", "楼下", "小区", "河边", "爬山", "自行车",
                         "跑步", "跳绳", "游泳", "篮球", "足球", "乒乓球", "羽毛球",
                         "飞盘", "毽子", "龙虾", "知了", "写生", "摄影", "种", "摆摊",
                         "菜市场", "观鸟", "自然", "徒步"]

    def _filtered(self) -> List[Recommendation]:
        data = list(RECOMMENDATIONS)
        cf = self.current_filter
        if cf == "游戏":
            data = [r for r in data if r.category == "游戏"]
        elif cf == "活动":
            data = [r for r in data if r.category == "活动"]
        elif cf == "__outdoor__":
            data = [r for r in data if any(kw in r.subcategory or kw in r.platform
                    for kw in self.OUTDOOR_KEYWORDS)]
        elif cf == "__hot__":
            data = [r for r in data if any(c in r.hot_label for c in "🔥📰🆕")]
        elif cf == "__free__":
            data = [r for r in data if "免费" in r.cost or "几乎" in r.cost or "倒赚" in r.cost]
        elif cf == "__social__":
            data = [r for r in data if r.social]
        elif cf == "__solo__":
            data = [r for r in data if r.solo_friendly]

        if self.search_text:
            q = self.search_text.lower()
            data = [r for r in data if q in r.name.lower() or q in r.subcategory.lower()
                    or q in r.category.lower() or q in r.platform.lower()]
        return data

    def _refresh(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.filtered_data = self._filtered()

        for tag_name, color in [("hot", C["hot"]), ("new", C["new"]),
                                 ("free", C["free"]), ("classic", C["classic"]),
                                 ("normal", "white")]:
            self.tree.tag_configure(tag_name, background=color)

        for rec in self.filtered_data:
            row_tag = "normal"
            if "免费" in rec.cost or "几乎" in rec.cost or "倒赚" in rec.cost:
                row_tag = "free"
            elif "🔥" in rec.hot_label or "📰" in rec.hot_label:
                row_tag = "hot"
            elif "🆕" in rec.hot_label:
                row_tag = "new"
            elif "⭐" in rec.hot_label:
                row_tag = "classic"

            self.tree.insert("", tk.END, values=(
                rec.hot_label, rec.name, rec.subcategory, rec.cost, rec.platform),
                tags=(row_tag,))

        total = len(RECOMMENDATIONS)
        shown = len(self.filtered_data)
        name_map = {
            None: "全部", "游戏": "电脑游戏", "活动": "活动出行",
            "__outdoor__": "户外活动", "__hot__": "热点",
            "__free__": "完全免费", "__social__": "和朋友玩", "__solo__": "一个人玩",
        }
        # 统计免费数量
        free_count = sum(1 for r in self.filtered_data
                         if "免费" in r.cost or "几乎" in r.cost or "倒赚" in r.cost)
        self.st_lbl.configure(
            text=f"  📊 {name_map.get(self.current_filter, '全部')}  |  共 {shown} 条  |  "
                 f"🆓 免费/几乎免费 {free_count} 条  |  💡 双击查看详情  |  🎲 点随机抽取试试手气")

    # ================================================================
    # 随机抽取
    # ================================================================
    def _random(self):
        if self.animating:
            return
        if not self.filtered_data:
            messagebox.showinfo("😢", "当前筛选结果为空，无法随机抽取！")
            return
        self.animating = True
        self._highlight("__rand__")

        data = self.filtered_data
        kids = self.tree.get_children()
        total_steps = 28

        step = [0]
        def animate():
            if step[0] >= total_steps:
                chosen = random.choice(data)
                idx = data.index(chosen)
                kid = kids[idx]
                self.tree.selection_set(kid)
                self.tree.see(kid)
                self.tree.focus(kid)
                self.animating = False
                self.root.after(200, lambda: self._detail(chosen, is_random_result=True))
                return
            rk = random.choice(kids)
            self.tree.selection_set(rk)
            self.tree.see(rk)
            step[0] += 1
            progress = step[0] / total_steps
            delay = int(25 + 130 * progress * progress)
            self.root.after(delay, animate)

        animate()

    # ================================================================
    # 详情弹窗
    # ================================================================
    def _detail(self, rec: Optional[Recommendation] = None, is_random_result: bool = False):
        if rec is None:
            sel = self.tree.selection()
            if not sel:
                return
            vals = self.tree.item(sel[0], "values")
            matches = [r for r in self.filtered_data if r.name == vals[1]]
            if not matches:
                return
            rec = matches[0]

        dlg = tk.Toplevel(self.root)
        title_prefix = "🎉 就决定是这个！—— " if is_random_result else "📋 "
        dlg.title(f"{title_prefix}推荐详情")
        dlg.geometry("500x440")
        dlg.minsize(400, 350)
        dlg.configure(bg="white")
        dlg.transient(self.root)
        dlg.grab_set()

        dlg.update_idletasks()
        px = self.root.winfo_x() + (self.root.winfo_width() - 500) // 2
        py = self.root.winfo_y() + (self.root.winfo_height() - 440) // 2
        dlg.geometry(f"+{px}+{py}")

        # 头部（免费项目用绿色背景，随机结果用金色）
        is_free = "免费" in rec.cost or "几乎" in rec.cost or "倒赚" in rec.cost
        if is_random_result:
            hdr_bg = C["gold"]
        elif is_free:
            hdr_bg = "#22c55e"
        else:
            hdr_bg = C["header"]

        hdr = tk.Frame(dlg, bg=hdr_bg, height=60)
        hdr.pack(fill=tk.X)
        hdr.pack_propagate(False)

        prefix = "🎉 " if is_random_result else ("🆓 " if is_free else "")
        tk.Label(hdr, text=f"{prefix}{rec.hot_label}  {rec.name}",
                 font=("微软雅黑", 16, "bold"), fg="white", bg=hdr_bg).pack(expand=True)

        # 信息
        info = tk.Frame(dlg, bg="white")
        info.pack(fill=tk.X, padx=24, pady=(14, 6))

        items = [
            ("📂 类别", rec.subcategory),
            ("📍 场地", rec.platform),
            ("💵 费用", rec.cost),
        ]
        mode_parts = []
        if rec.solo_friendly:
            mode_parts.append("🧘 一个人也行")
        else:
            mode_parts.append("👥 需要同伴")
        if rec.social:
            mode_parts.append("👥 和朋友一起更好玩")
        items.append(("🏷️ 玩法", "  |  ".join(mode_parts)))

        for label, value in items:
            row = tk.Frame(info, bg="white")
            row.pack(fill=tk.X, pady=3)
            tk.Label(row, text=label, font=("微软雅黑", 11, "bold"),
                     fg=C["muted"], bg="white", width=8, anchor="w").pack(side=tk.LEFT)
            tk.Label(row, text=value, font=("微软雅黑", 11),
                     fg=C["text"], bg="white", anchor="w").pack(side=tk.LEFT, fill=tk.X, expand=True)

        tk.Frame(dlg, bg="#e2e8f0", height=1).pack(fill=tk.X, padx=24, pady=8)

        tk.Label(dlg, text="📝 详细描述", font=("微软雅黑", 11, "bold"),
                 fg=C["muted"], bg="white").pack(anchor="w", padx=24)

        desc_frame = tk.Frame(dlg, bg="#f8fafc", highlightthickness=1, highlightbackground="#e2e8f0")
        desc_frame.pack(fill=tk.BOTH, expand=True, padx=24, pady=(4, 10))

        dt = tk.Text(desc_frame, font=("微软雅黑", 10), wrap=tk.WORD,
                     bg="#f8fafc", fg="#334155", relief=tk.FLAT,
                     padx=12, pady=10, height=5, borderwidth=0)
        dt.insert("1.0", rec.description)
        dt.configure(state="disabled")
        dt.pack(fill=tk.BOTH, expand=True)

        if rec.url:
            lf = tk.Frame(dlg, bg="white")
            lf.pack(fill=tk.X, padx=24, pady=(0, 6))
            tk.Label(lf, text=f"🔗 {rec.url}", font=("微软雅黑", 9, "underline"),
                     fg=C["active"], bg="white", cursor="hand2").pack(anchor="w")

        btnf = tk.Frame(dlg, bg="white")
        btnf.pack(fill=tk.X, padx=24, pady=(0, 14))

        if is_random_result:
            tk.Button(btnf, text="🔄 再来一次！", font=("微软雅黑", 11, "bold"),
                      bg=C["gold"], fg="#1e293b", activebackground=C["gold_hv"],
                      activeforeground="white", relief=tk.FLAT, cursor="hand2",
                      padx=16, pady=5,
                      command=lambda: [dlg.destroy(), self._random()]).pack(side=tk.LEFT)
        tk.Button(btnf, text="关闭", font=("微软雅黑", 10),
                  bg="#e2e8f0", fg="#334155", activebackground="#cbd5e1",
                  activeforeground=C["text"], relief=tk.FLAT, cursor="hand2",
                  padx=20, pady=5, command=dlg.destroy).pack(side=tk.RIGHT)

        dlg.wait_window()

# ============================================================
# 入口
# ============================================================
def main():
    root = tk.Tk()
    App(root)
    root.mainloop()

if __name__ == "__main__":
    main()