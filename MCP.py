#!/usr/bin/env python3
"""
Minecraft 种子生成器 v3.0 — 支持多版本选择 + 文本转种子 + 神种图鉴
可打包为 .exe:  pyinstaller --onefile --windowed --name "MC种子生成器" mc_seedgen.py
"""

import secrets
import subprocess
import sys
import tkinter as tk
from tkinter import ttk, messagebox
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional, List

# ========================================================================
#  神种分类
# ========================================================================
class GodSeedCategory(Enum):
    LEGENDARY      = "⭐ 传奇经典"
    CROSS_VERSION  = "🌍 全版本通用"
    TERRAIN_118    = "🏔 1.18+ 史诗地形"
    NETHER_116     = "🔥 1.16+ 下界冒险"
    ANCIENT_119    = "🏛 1.19+ 远古城市"
    CHERRY_120     = "🌸 1.20+ 樱花考古"
    TRIAL_121      = "⚡ 1.21+ 试炼密室"
    BEDROCK        = "📱 基岩版专属"
    SPEEDRUN       = "🏃 速通神种"
    BUILDER        = "🏗 建筑美学"
    SURVIVAL       = "🛡 生存天堂"
    FUN            = "🎪 奇葩趣味"


@dataclass
class GodSeed:
    """神种条目"""
    seed_value: str          # 数字或文本种子
    name: str                # 中文名称
    category: GodSeedCategory
    compatible_versions: List[str]  # 兼容的版本名称列表（对应 VERSIONS）
    description: str         # 详细说明
    highlights: List[str]    # 关键亮点
    is_text_seed: bool = False  # 是否为文本种子
    
    @property
    def display_seed(self) -> str:
        if self.is_text_seed:
            return f'"{self.seed_value}"'
        return self.seed_value


# ========================================================================
#  Minecraft 版本定义
# ========================================================================
@dataclass
class MCVersion:
    name: str
    edition: str          # "java" | "bedrock"
    seed_bits: int
    seed_max: int
    description: str
    key_features: str


VERSIONS: List[MCVersion] = [
    # ---- Java Edition ----
    MCVersion("Java 1.21",     "java",    64, (1 << 63) - 1,
              "Tricky Trials — 试炼密室与犰狳", "试炼大厅、微风怪、犰狳、铜灯"),
    MCVersion("Java 1.20",     "java",    64, (1 << 63) - 1,
              "Trails & Tales — 足迹与故事", "樱花林、考古系统、嗅探兽、骆驼"),
    MCVersion("Java 1.19",     "java",    64, (1 << 63) - 1,
              "The Wild Update — 荒野更新", "深暗之域、远古城市、监守者、红树林"),
    MCVersion("Java 1.18",     "java",    64, (1 << 63) - 1,
              "Caves & Cliffs II — 洞穴与山崖", "全新地形、64层深洞穴、高山"),
    MCVersion("Java 1.17",     "java",    64, (1 << 63) - 1,
              "Caves & Cliffs I", "繁茂洞穴、紫晶洞、美西螈、铜矿"),
    MCVersion("Java 1.16",     "java",    64, (1 << 63) - 1,
              "Nether Update — 下界更新", "新生下界、猪灵、灵魂沙谷、堡垒遗迹"),
    MCVersion("Java 1.14",     "java",    64, (1 << 63) - 1,
              "Village & Pillage", "新版村庄、掠夺者、铁傀儡机制改动"),
    MCVersion("Java 1.13",     "java",    64, (1 << 63) - 1,
              "Update Aquatic", "海洋群系、沉船、海豚、珊瑚礁"),
    MCVersion("Java 1.12",     "java",    64, (1 << 63) - 1,
              "World of Color", "染色床、鹦鹉、配方书、混凝土"),
    MCVersion("Java 1.8",      "java",    64, (1 << 63) - 1,
              "Bountiful Update", "海底神殿、远古守卫者、史莱姆块"),
    MCVersion("Java 1.7",      "java",    64, (1 << 63) - 1,
              "改变世界的更新", "全新生物群系、染色玻璃、大量新群系"),
    MCVersion("Java Beta 1.7", "java",    64, (1 << 63) - 1,
              "经典旧世界 — Beta 1.7.3", "旧版地形算法、怀旧地形生成"),

    # ---- Bedrock Edition ----
    MCVersion("基岩 1.21",     "bedrock", 32, (1 << 31) - 1,
              "Tricky Trials", "试炼密室、犰狳（与 Java 对等）"),
    MCVersion("基岩 1.20",     "bedrock", 32, (1 << 31) - 1,
              "Trails & Tales", "樱花林、考古、骆驼、竹木"),
    MCVersion("基岩 1.19",     "bedrock", 32, (1 << 31) - 1,
              "The Wild Update", "深暗之域、远古城市、监守者"),
    MCVersion("基岩 1.18",     "bedrock", 32, (1 << 31) - 1,
              "Caves & Cliffs II", "世界高度 -64~320"),
]

# 生成版本名列表方便神种匹配
ALL_VERSION_NAMES = [v.name for v in VERSIONS]
JAVA_VERSION_NAMES = [v.name for v in VERSIONS if v.edition == "java"]
BEDROCK_VERSION_NAMES = [v.name for v in VERSIONS if v.edition == "bedrock"]


# ========================================================================
#  神种数据库 — 30+ 经过验证的种子
# ========================================================================
GOD_SEEDS: List[GodSeed] = [

    # ═══════ ⭐ 传奇经典 ═══════
    GodSeed(
        seed_value="Glacier", name="冰川 — 传奇经典",
        category=GodSeedCategory.LEGENDARY,
        compatible_versions=["Java Beta 1.7"],
        description="Minecraft 历史上最著名的种子之一。出生点就在壮丽的冰川山脉与悬崖之间，Beta 版地形算法造就了独一无二的奇观。",
        highlights=["出生点冰川悬崖", "旧版地形奇观", "被 Notch 本人称赞过"],
        is_text_seed=True,
    ),
    GodSeed(
        seed_value="gargamel", name="格格巫 — 巨型洞穴",
        category=GodSeedCategory.LEGENDARY,
        compatible_versions=["Java Beta 1.7"],
        description="Beta 时期传奇种子，出生点直接落入一个巨型洞穴系统，地下世界壮观无比，是无数老玩家的童年记忆。",
        highlights=["出生即入巨型洞穴", "错综复杂的地下网络", "生存挑战经典"],
        is_text_seed=True,
    ),
    GodSeed(
        seed_value="404", name="404 — 极限生存挑战",
        category=GodSeedCategory.LEGENDARY,
        compatible_versions=["Java Beta 1.7"],
        description="著名的 404 挑战种子：出生点是一个砾石坑，必须在砾石塌陷前逃离，曾是 YouTube 上最火的 MC 挑战之一。",
        highlights=["出生点砾石坑", "极限生存挑战", "YouTube 经典"],
        is_text_seed=True,
    ),
    GodSeed(
        seed_value="Notch", name="Notch — 创始人同名种子",
        category=GodSeedCategory.LEGENDARY,
        compatible_versions=["Java 1.7", "Java 1.8", "Java 1.12", "Java 1.13", "Java 1.14", "Java 1.16"],
        description="以 Minecraft 创始人的名字作为文本种子，1.7~1.16 版本内生成独特地形，具有纪念意义。",
        highlights=["Minecraft 之父同名", "跨版本通用文本种子", "纪念意义"],
        is_text_seed=True,
    ),
    GodSeed(
        seed_value="5890542", name="经典村庄种子",
        category=GodSeedCategory.LEGENDARY,
        compatible_versions=["Java 1.7", "Java 1.8", "Java 1.12", "Java 1.13"],
        description="早期版本最著名的村庄种子之一，出生点附近多个村庄紧邻，是旧时代的生存天堂。",
        highlights=["多个村庄密集分布", "旧版生存首选", "社区经典"],
    ),

    # ═══════ 🌍 全版本通用 ═══════
    GodSeed(
        seed_value="302304127329527063", name="四村环绕出生点",
        category=GodSeedCategory.CROSS_VERSION,
        compatible_versions=["Java 1.18", "Java 1.19", "Java 1.20", "Java 1.21",
                             "基岩 1.18", "基岩 1.19", "基岩 1.20", "基岩 1.21"],
        description="2026 年最佳新手种子。出生点四面被四个村庄环绕，食物、木材、村民、铁一应俱全，矿井就在地表下方几格。",
        highlights=["出生点 200 格内四个村庄", "地表下即矿井", "新手最佳选择", "Java & 基岩通用"],
    ),
    GodSeed(
        seed_value="69420018030897796", name="冰河雪村",
        category=GodSeedCategory.CROSS_VERSION,
        compatible_versions=["Java 1.18", "Java 1.19", "Java 1.20", "Java 1.21",
                             "基岩 1.18", "基岩 1.19", "基岩 1.20", "基岩 1.21"],
        description="大型针叶林村庄坐落在冻河之上，雪花飘落的木屋群犹如童话世界，冻河即是天然溜冰场。",
        highlights=["冻河上的大型雪村", "童话般的美景", "天然冰道交通", "出生即安全据点"],
    ),
    GodSeed(
        seed_value="8074986196338038296", name="繁茂洞穴中的村庄",
        category=GodSeedCategory.CROSS_VERSION,
        compatible_versions=["Java 1.18", "Java 1.19", "Java 1.20", "Java 1.21"],
        description="出生点旁一个村庄坐落在巨大繁茂洞穴内部——这是游戏中最罕见的自然生成之一。美西螈在旁游弋，发光浆果点亮洞顶。",
        highlights=["繁茂洞穴中的村庄", "美西螈栖息地", "极为罕见的生成", "绝美光影效果"],
    ),
    GodSeed(
        seed_value="-128114970508797305", name="出生即地狱门",
        category=GodSeedCategory.CROSS_VERSION,
        compatible_versions=["Java 1.18", "Java 1.19", "Java 1.20", "Java 1.21"],
        description="废弃传送门直接出现在出生点，且附带可立即激活的黑曜石与打火石——速度通关者的梦想起点。",
        highlights=["出生点废弃传送门", "自带黑曜石+打火石", "最快进入下界", "速通玩家首选"],
    ),

    # ═══════ 🏔 1.18+ 史诗地形 ═══════
    GodSeed(
        seed_value="2151901553968352745", name="豪华蘑菇岛",
        category=GodSeedCategory.TERRAIN_118,
        compatible_versions=["Java 1.18", "Java 1.19", "Java 1.20", "Java 1.21"],
        description="1.18 之后最著名的种子之一。出生点附近即是巨大蘑菇岛，无怪物生成，周围环绕壮丽山脉与温暖海洋，是建造基地的完美之地。",
        highlights=["巨大蘑菇岛", "无怪物生成", "壮丽山脉环绕", "1.18+ 社区神种"],
    ),
    GodSeed(
        seed_value="1669320484", name="全景山脉",
        category=GodSeedCategory.TERRAIN_118,
        compatible_versions=["Java 1.18", "Java 1.19", "Java 1.20", "Java 1.21"],
        description="1.18 公认的最美山脉种子之一。出生点直面一座壮观的高山，雪顶、瀑布、山谷层次分明，是截图党和建筑师的挚爱。",
        highlights=["壮丽全景山脉", "雪顶+瀑布+山谷", "截图党圣地", "建筑绝佳背景"],
    ),
    GodSeed(
        seed_value="5313654000673944644", name="樱花巨峰",
        category=GodSeedCategory.TERRAIN_118,
        compatible_versions=["Java 1.20", "Java 1.21", "基岩 1.20", "基岩 1.21"],
        description="高耸的樱花山峰拔地而起，山顶有多层平坦台地——天然的空中建筑平台。粉色花瓣从空中飘落，堪称游戏中最美的自然景观。",
        highlights=["樱花高山 + 多层台地", "天然建造平台", "粉色花雨", "建筑美学首选"],
    ),
    GodSeed(
        seed_value="4405134068028", name="竹林天坑峡谷",
        category=GodSeedCategory.TERRAIN_118,
        compatible_versions=["Java 1.18", "Java 1.19", "Java 1.20", "Java 1.21"],
        description="巨大峡谷切穿多个生物群系，峡谷壁裸露矿脉和洞穴系统。两侧竹林茂密，提供无限脚手架材料。垂直建造者的天堂。",
        highlights=["巨型峡谷切穿多群系", "裸露矿脉", "无限竹子=无限脚手架", "垂直建造天堂"],
    ),
    GodSeed(
        seed_value="7598363429859286340", name="恶地火山湖",
        category=GodSeedCategory.TERRAIN_118,
        compatible_versions=["Java 1.19", "Java 1.20", "Java 1.21"],
        description="彩色陶瓦悬崖环绕一个平坦开阔的湖泊——游戏中最震撼的自然构造之一。湖岸平坦适合大规模建造，附近繁茂洞穴和废弃传送门触手可及。",
        highlights=["彩色陶瓦悬崖环湖", "平坦建造用地", "繁茂洞穴+废弃传送门", "建筑师梦想"],
    ),

    # ═══════ 🏛 1.19+ 远古城市 ═══════
    GodSeed(
        seed_value="-3227758055243832981", name="巨型远古城市群",
        category=GodSeedCategory.ANCIENT_119,
        compatible_versions=["Java 1.19", "Java 1.20", "Java 1.21"],
        description="公认的最强远古城市种子。多个远古城市合并成一个史无前例的巨大地下堡垒——疾行潜行附魔书、回响碎片、唱片碎片应有尽有。",
        highlights=["多个远古城市合并", "最大地下堡垒", "顶级战利品集中", "资深玩家必玩"],
    ),
    GodSeed(
        seed_value="2482490754905255652", name="天光远古城市",
        category=GodSeedCategory.ANCIENT_119,
        compatible_versions=["Java 1.19", "Java 1.20", "Java 1.21"],
        description="你出生在 Y=-49 层——因为头顶什么都没有。阳光直射远古城市地板，你能看见周围散落的钻石矿。这是最离奇的出生点。",
        highlights=["出生即 Y=-49", "阳光直射远古城市", "出生可见钻石矿", "最离奇出生点"],
    ),

    # ═══════ 🌸 1.20+ 樱花考古 ═══════
    GodSeed(
        seed_value="5313654000673944644", name="樱花山建筑神种",
        category=GodSeedCategory.CHERRY_120,
        compatible_versions=["Java 1.20", "Java 1.21", "基岩 1.20", "基岩 1.21"],
        description="与「樱花巨峰」相同，1.20 加入樱花群系后，这座山的粉色花瓣让其成为建筑美学的终极之选。",
        highlights=["1.20+ 樱花群系", "粉色花瓣满山", "多层建造平台", "建筑美学巅峰"],
    ),
    GodSeed(
        seed_value="-7417157268905316998", name="村子+传送门+试炼密室",
        category=GodSeedCategory.CHERRY_120,
        compatible_versions=["Java 1.20", "Java 1.21"],
        description="一切生存所需都在出生点附近：村庄是你最初的家，废弃传送门几步之遥直通下界，试炼密室在 300 格内等你挑战。",
        highlights=["村庄+传送门+试炼密室", "全部 300 格内", "完美生存节奏", "海洋遗迹也在附近"],
    ),

    # ═══════ ⚡ 1.21+ 试炼密室 ═══════
    GodSeed(
        seed_value="-7417157268905316998", name="生存全能王 (1.21)",
        category=GodSeedCategory.TRIAL_121,
        compatible_versions=["Java 1.21"],
        description="1.21 版本最佳全能种子。村庄、废弃传送门、试炼密室、海洋遗迹全部围绕出生点密集分布，从新手到通关一气呵成。",
        highlights=["1.21 全能种子", "村庄→下界→试炼全流程", "结构密集分布", "最佳 1.21 体验"],
    ),

    # ═══════ 📱 基岩版专属 ═══════
    GodSeed(
        seed_value="-6018321323546593994", name="河环岛 (基岩)",
        category=GodSeedCategory.BEDROCK,
        compatible_versions=["基岩 1.18", "基岩 1.19", "基岩 1.20", "基岩 1.21"],
        description="基岩版经典：一条河流完美地环绕一个大岛形成闭环，宛如天然护城河。建造城堡或中世纪城镇的绝佳选址。",
        highlights=["河流完美环岛", "天然护城河", "中世纪建筑首选", "基岩版专属"],
    ),

    # ═══════ 🏃 速通神种 ═══════
    GodSeed(
        seed_value="-128114970508797305", name="出生即地狱 (速通)",
        category=GodSeedCategory.SPEEDRUN,
        compatible_versions=["Java 1.18", "Java 1.19", "Java 1.20", "Java 1.21"],
        description="速通首选：废弃传送门 + 即用打火石出现在出生点，省去寻找黑曜石和燧石的漫长过程，几分钟即可进入下界。",
        highlights=["零延迟进入下界", "废弃传送门自带激活材料", "省去大量收集时间", "速通世界纪录级种子"],
    ),
    GodSeed(
        seed_value="302304127329527063", name="四村速通 (资源型)",
        category=GodSeedCategory.SPEEDRUN,
        compatible_versions=["Java 1.18", "Java 1.19", "Java 1.20", "Java 1.21"],
        description="四个村庄意味着海量资源：铁匠铺的铁矿、村民交易、食物补给，速通前期准备被压缩到极致。",
        highlights=["四个村庄=海量资源", "铁匠铺铁矿", "村民交易加速", "初期准备极速完成"],
    ),

    # ═══════ 🏗 建筑美学 ═══════
    GodSeed(
        seed_value="7598363429859286340", name="恶地湖 — 建筑师的画布",
        category=GodSeedCategory.BUILDER,
        compatible_versions=["Java 1.19", "Java 1.20", "Java 1.21"],
        description="彩色陶瓦悬崖环抱的平坦湖区是最完美的建筑场地。自然色彩丰富的恶地背景+湖面反射=任何建筑都自带滤镜。",
        highlights=["天然建筑场地", "彩色陶瓦背景", "湖面反射效果", "大规模建造首选"],
    ),
    GodSeed(
        seed_value="5313654000673944644", name="樱花山 — 空中花园",
        category=GodSeedCategory.BUILDER,
        compatible_versions=["Java 1.20", "Java 1.21", "基岩 1.20", "基岩 1.21"],
        description="多层樱花台地为空中花园、浮空岛、山城提供了完美的天然基础。每一个平台都是一个建造位面。",
        highlights=["多层台地=多个建造位面", "粉色樱花背景", "浮空岛/山城首选", "截图即壁纸"],
    ),
    GodSeed(
        seed_value="4405134068028", name="竹林天坑 — 垂直城市",
        category=GodSeedCategory.BUILDER,
        compatible_versions=["Java 1.18", "Java 1.19", "Java 1.20", "Java 1.21"],
        description="峡谷壁是天然的摩天楼地基。从谷底到谷顶建造垂直城市，竹子提供无限脚手架，矿脉直接外露省去挖矿。",
        highlights=["峡谷=天然摩天楼地基", "垂直城市概念", "无限竹子建材", "矿脉外露省挖矿"],
    ),

    # ═══════ 🛡 生存天堂 ═══════
    GodSeed(
        seed_value="302304127329527063", name="四村环绕 — 新手乐土",
        category=GodSeedCategory.SURVIVAL,
        compatible_versions=["Java 1.18", "Java 1.19", "Java 1.20", "Java 1.21",
                             "基岩 1.18", "基岩 1.19", "基岩 1.20", "基岩 1.21"],
        description="被四个村庄包围的出生点——新手第一天就能拥有安全的床、充足的食物和铁质工具。老玩家也能快速建立村民交易大厅。",
        highlights=["出生即安全区", "四村资源叠加", "村民交易大厅首选", "Java & 基岩通用"],
    ),
    GodSeed(
        seed_value="2151901553968352745", name="蘑菇岛安全基地",
        category=GodSeedCategory.SURVIVAL,
        compatible_versions=["Java 1.18", "Java 1.19", "Java 1.20", "Java 1.21"],
        description="蘑菇岛是唯一不生成敌对生物的生物群系，在上面建造基地意味着永远不会被苦力怕炸毁。结合周围壮丽山脉，美与安全兼得。",
        highlights=["绝对零怪物", "永远不会被炸", "自然美景环绕", "终极安全基地"],
    ),
    GodSeed(
        seed_value="8074986196338038296", name="洞穴村庄 — 地下天堂",
        category=GodSeedCategory.SURVIVAL,
        compatible_versions=["Java 1.18", "Java 1.19", "Java 1.20", "Java 1.21"],
        description="村庄在繁茂洞穴内部——天生被洞穴穹顶保护，僵尸围城被天然阻隔。美西螈在附近帮忙战斗。最安逸的地下生活。",
        highlights=["天然洞穴保护", "僵尸围城被阻隔", "美西螈助战", "最安逸地下家园"],
    ),

    # ═══════ 🎪 奇葩趣味 ═══════
    GodSeed(
        seed_value="2482490754905255652", name="出生在远古城市",
        category=GodSeedCategory.FUN,
        compatible_versions=["Java 1.19", "Java 1.20", "Java 1.21"],
        description="你出生在 Y=-49 的远古城市地面上——没有方块在你头顶。阳光直射古城地板，你能直接看见钻石。这可能是 Minecraft 史上最疯狂的出生点。",
        highlights=["出生即 Y=-49 远古城市", "头上没有方块", "阳光+钻石同框", "Minecraft 史上最疯狂"],
    ),
    GodSeed(
        seed_value="gargamel", name="格格巫巨型洞穴",
        category=GodSeedCategory.FUN,
        compatible_versions=["Java Beta 1.7"],
        description="Beta 版传奇。出生即掉入一个堪比地下城市的巨型洞穴系统。没有现代 Minecraft 的繁茂洞穴装饰，只有纯粹的、原始的、巨大的黑暗空间。",
        highlights=["出生即掉入巨洞", "最原始的地下奇观", "纯黑暗空旷洞穴", "老玩家终极情怀"],
        is_text_seed=True,
    ),
]

# ═══════ 分类排序（UI 展示顺序）═══════
CATEGORY_ORDER = [
    GodSeedCategory.LEGENDARY,
    GodSeedCategory.CROSS_VERSION,
    GodSeedCategory.TERRAIN_118,
    GodSeedCategory.ANCIENT_119,
    GodSeedCategory.CHERRY_120,
    GodSeedCategory.TRIAL_121,
    GodSeedCategory.BEDROCK,
    GodSeedCategory.SPEEDRUN,
    GodSeedCategory.BUILDER,
    GodSeedCategory.SURVIVAL,
    GodSeedCategory.FUN,
]

# ========================================================================
#  核心：种子生成 & 转换
# ========================================================================
def java_string_hashcode(s: str) -> int:
    h = 0
    for ch in s:
        h = (31 * h + ord(ch)) & 0xFFFFFFFF
    if h > 0x7FFFFFFF:
        h -= 0x100000000
    return h


def text_to_seed(text: str, edition: str) -> int:
    return java_string_hashcode(text)


def generate_numeric_seed(version: MCVersion) -> int:
    if version.seed_bits == 64:
        return secrets.randbits(64) - (1 << 63)
    else:
        return secrets.randbits(32) - (1 << 31)


def generate_seed(version: MCVersion, text: Optional[str] = None) -> tuple[int, str, str]:
    if text and text.strip():
        text = text.strip()
        num = text_to_seed(text, version.edition)
        return num, text, f"文本「{text}」→ 数值"
    else:
        num = generate_numeric_seed(version)
        return num, str(num), "随机数值"


def analyze_seed(num: int, version: MCVersion) -> list:
    info = []
    s = str(num)
    info.append(("数值", f"{num:,}"))
    info.append(("十六进制", f"0x{num & ((1 << version.seed_bits) - 1):0{version.seed_bits // 4}X}"))
    info.append(("位数", f"{len(s.lstrip('-'))} 位"))
    info.append(("正负", "正数" if num >= 0 else "负数"))

    if num == 0:
        info.append(("✨ 特殊", "零种子 — 经典平坦地形"))
    if s == s[::-1]:
        info.append(("🪞 特殊", "回文种子"))
    if len(set(s.replace('-', ''))) <= 2:
        info.append(("🔢 特殊", "重复数字种子"))
    if abs(num) < 1000:
        info.append(("⚡ 特殊", "小数值种子"))

    # 著名种子检查
    for gs in GOD_SEEDS:
        try:
            gs_int = int(gs.seed_value)
        except ValueError:
            continue
        if gs_int == num:
            info.append(("🌟 神种", f"已收录：{gs.name}"))
            break

    if version.edition == "java" and any(v in version.name for v in ["1.18", "1.19", "1.20", "1.21"]):
        info.append(("⛰ 地形", "1.18+ 高山水世界"))
    if "1.16" in version.name:
        info.append(("🔥 下界", "猪灵交易与玄武岩三角洲"))
    if version.edition == "bedrock":
        info.append(("📱 提示", "基岩版种子低 32 位与 Java 通用"))

    return info


def seed_to_minecraft_command(seed: int, text: str, version: MCVersion) -> str:
    if version.edition == "java":
        return f'/seed   （在游戏中查看；创建世界时粘贴数值 {seed} 或文本 "{text}"）'
    else:
        return f'创建世界 → 高级 → 种子：{seed}（或直接输入文本种子）'


# ========================================================================
#  跨平台剪贴板
# ========================================================================
def copy_to_clipboard(text: str) -> bool:
    try:
        if sys.platform == "darwin":
            subprocess.run("pbcopy", input=text.encode(), check=True)
            return True
        elif sys.platform.startswith("linux"):
            for cmd in [["wl-copy"], ["xclip", "-selection", "c"]]:
                try:
                    subprocess.run(cmd, input=text.encode(), check=True)
                    return True
                except FileNotFoundError:
                    continue
            r = tk.Tk()
            r.withdraw()
            r.clipboard_clear()
            r.clipboard_append(text)
            r.update()
            r.destroy()
            return True
        else:
            subprocess.run("clip", input=text.encode("utf-16-le"), check=True, shell=True)
            return True
    except Exception:
        return False


# ========================================================================
#  GUI 应用
# ========================================================================
class MCSeedGeneratorApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Minecraft 种子生成器 v3.0")
        self.root.geometry("760x700")
        self.root.resizable(True, True)
        self.root.minsize(680, 620)

        self.COLORS = {
            "bg":       "#1a1a0f",
            "fg":       "#e0d8b0",
            "accent":   "#7ec850",
            "accent2":  "#c8a048",
            "btn_bg":   "#2d2d1a",
            "entry_bg": "#252515",
            "list_bg":  "#1f1f12",
            "frame_bg": "#222214",
            "warn":     "#e04040",
            "info":     "#6090c0",
            "god_tag":  "#ffd700",
        }
        c = self.COLORS
        self.root.configure(bg=c["bg"])

        self.current_version: MCVersion = VERSIONS[0]
        self.seed_history: list = []
        self.current_seed_num: Optional[int] = None
        self.current_seed_text: str = ""

        self._build_ui()
        self._on_version_change()

    # ==================== UI 构建 ====================
    def _build_ui(self):
        c = self.COLORS

        # --- ttk 样式 ---
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame",       background=c["bg"])
        style.configure("TLabelframe",  background=c["bg"], foreground=c["accent"],
                        bordercolor=c["accent"], borderwidth=1)
        style.configure("TLabelframe.Label", background=c["bg"], foreground=c["accent"],
                        font=("Segoe UI", 10, "bold"))
        style.configure("TLabel",       background=c["bg"], foreground=c["fg"], font=("Segoe UI", 9))
        style.configure("TButton",      background=c["btn_bg"], foreground=c["fg"],
                        font=("Segoe UI", 9, "bold"), borderwidth=0, padding=6)
        style.map("TButton", background=[("active", "#3d3d2a")])
        style.configure("TNotebook",    background=c["bg"], bordercolor=c["accent"], borderwidth=1)
        style.configure("TNotebook.Tab", background=c["btn_bg"], foreground=c["fg"],
                        font=("Segoe UI", 10, "bold"), padding=[18, 6])
        style.map("TNotebook.Tab",
                  background=[("selected", c["accent"])],
                  foreground=[("selected", "#000000")])

        # ========== 标题栏 ==========
        title_frame = tk.Frame(self.root, bg=c["bg"])
        title_frame.pack(fill="x", padx=20, pady=(16, 0))

        tk.Label(title_frame, text="⛏ Minecraft 种子生成器",
                 font=("Segoe UI", 20, "bold"), fg=c["accent"], bg=c["bg"]).pack(side="left")
        tk.Label(title_frame, text="v3.0 — 神种图鉴版",
                 font=("Segoe UI", 9), fg=c["god_tag"], bg=c["bg"]).pack(side="left", padx=(8, 0), pady=(8, 0))

        # ========== 主标签页 ==========
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=20, pady=(10, 12))

        # --- 标签页 1：生成器 ---
        self.tab_generate = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_generate, text="  🎲 种子生成  ")
        self._build_generate_tab()

        # --- 标签页 2：神种图鉴 ---
        self.tab_godseeds = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_godseeds, text="  🌟 神种图鉴  ")
        self._build_godseeds_tab()

        # ========== 状态栏 ==========
        status_frame = tk.Frame(self.root, bg="#0d0d07", height=24)
        status_frame.pack(fill="x", side="bottom")
        self.status_var = tk.StringVar(value="就绪 — 选择版本后生成种子，或切换到「神种图鉴」浏览精选种子")
        tk.Label(status_frame, textvariable=self.status_var,
                 font=("Segoe UI", 8), fg="#888870", bg="#0d0d07",
                 anchor="w", padx=10).pack(fill="x")

    # ==================== Tab 1: 种子生成 ====================
    def _build_generate_tab(self):
        c = self.COLORS
        tab = self.tab_generate

        # --- 版本选择器 ---
        ver_frame = ttk.Frame(tab)
        ver_frame.pack(fill="x", pady=(12, 8))

        ttk.Label(ver_frame, text="🎮 游戏版本：").pack(side="left", padx=(0, 6))
        self.version_var = tk.StringVar(value=VERSIONS[0].name)
        self.version_combo = ttk.Combobox(
            ver_frame, textvariable=self.version_var,
            values=[v.name for v in VERSIONS], state="readonly",
            font=("Segoe UI", 10), width=22
        )
        self.version_combo.pack(side="left")
        self.version_combo.bind("<<ComboboxSelected>>", self._on_version_change)

        self.version_desc_label = tk.Label(
            ver_frame, text="", font=("Segoe UI", 8, "italic"),
            fg=c["accent2"], bg=c["bg"], anchor="w"
        )
        self.version_desc_label.pack(side="left", padx=(12, 0))

        # --- 生成模式 ---
        mode_frame = ttk.LabelFrame(tab, text=" 生成模式 ", padding=(12, 8))
        mode_frame.pack(fill="x", pady=(8, 6))

        self.mode_var = tk.StringVar(value="random")
        radio_frame = ttk.Frame(mode_frame)
        radio_frame.pack(anchor="w")

        ttk.Radiobutton(radio_frame, text="🎲 随机数值种子", variable=self.mode_var,
                        value="random", command=self._on_mode_change).pack(side="left", padx=(0, 20))
        ttk.Radiobutton(radio_frame, text="✏️ 文本转换种子", variable=self.mode_var,
                        value="text", command=self._on_mode_change).pack(side="left")

        self.text_frame = ttk.Frame(mode_frame)
        self.text_entry = tk.Entry(
            self.text_frame, font=("Cascadia Code", 13),
            bg=c["entry_bg"], fg=c["accent"], insertbackground=c["accent"],
            relief="flat", borderwidth=0, width=30
        )
        self.text_entry.pack(side="left", padx=(0, 8))
        self.text_entry.bind("<Return>", lambda e: self._on_generate())
        self.text_entry.insert(0, "例如: Notch")

        # --- 按钮行 ---
        btn_frame = ttk.Frame(tab)
        btn_frame.pack(fill="x", pady=(4, 8))

        self.btn_generate = tk.Button(
            btn_frame, text="✨ 生成种子", font=("Segoe UI", 12, "bold"),
            bg="#5a9a30", fg="#ffffff", activebackground="#6ab840",
            activeforeground="#ffffff", relief="flat", padx=24, pady=8,
            cursor="hand2", command=self._on_generate
        )
        self.btn_generate.pack(side="left")

        self.btn_copy_num = tk.Button(
            btn_frame, text="📋 复制数值", font=("Segoe UI", 9),
            bg=c["btn_bg"], fg=c["fg"], activebackground="#3d3d2a",
            relief="flat", padx=12, pady=6, cursor="hand2",
            command=lambda: self._copy_seed("num")
        )
        self.btn_copy_num.pack(side="left", padx=4)

        self.btn_copy_text = tk.Button(
            btn_frame, text="📝 复制文本", font=("Segoe UI", 9),
            bg=c["btn_bg"], fg=c["fg"], activebackground="#3d3d2a",
            relief="flat", padx=12, pady=6, cursor="hand2",
            command=lambda: self._copy_seed("text")
        )
        self.btn_copy_text.pack(side="left", padx=4)

        # --- 结果显示 ---
        result_frame = ttk.LabelFrame(tab, text=" 🎯 当前种子 ", padding=(12, 8))
        result_frame.pack(fill="x", pady=(4, 6))

        self.seed_num_label = tk.Label(
            result_frame, text="—", font=("Cascadia Code", 16, "bold"),
            fg=c["accent"], bg=c["bg"], anchor="center"
        )
        self.seed_num_label.pack(fill="x", pady=(4, 2))

        self.seed_text_label = tk.Label(
            result_frame, text="", font=("Cascadia Code", 10),
            fg=c["accent2"], bg=c["bg"], anchor="center"
        )
        self.seed_text_label.pack(fill="x")

        self.cmd_label = tk.Label(
            result_frame, text="", font=("Segoe UI", 8, "italic"),
            fg=c["info"], bg=c["bg"], anchor="center", wraplength=680
        )
        self.cmd_label.pack(fill="x", pady=(4, 0))

        # --- 分析 + 历史 (左右分栏) ---
        bottom_frame = ttk.Frame(tab)
        bottom_frame.pack(fill="both", expand=True, pady=(4, 0))

        analysis_frame = ttk.LabelFrame(bottom_frame, text=" 🔍 种子分析 ", padding=(8, 4))
        analysis_frame.pack(side="left", fill="both", expand=True, padx=(0, 6))

        self.analysis_text = tk.Text(
            analysis_frame, font=("Cascadia Code", 9),
            bg=c["list_bg"], fg=c["fg"], relief="flat",
            borderwidth=0, height=8, width=30, wrap="word", state="disabled"
        )
        self.analysis_text.pack(fill="both", expand=True)

        history_frame = ttk.LabelFrame(bottom_frame, text=" 📜 生成历史 ", padding=(8, 4))
        history_frame.pack(side="right", fill="both", expand=True, padx=(6, 0))

        list_container = tk.Frame(history_frame, bg=c["list_bg"])
        list_container.pack(fill="both", expand=True)

        self.history_listbox = tk.Listbox(
            list_container, font=("Cascadia Code", 9),
            bg=c["list_bg"], fg=c["fg"],
            selectbackground=c["accent"], selectforeground="#000000",
            activestyle="none", borderwidth=0, highlightthickness=0, relief="flat", height=8
        )
        scrollbar = tk.Scrollbar(list_container, orient="vertical", command=self.history_listbox.yview)
        self.history_listbox.configure(yscrollcommand=scrollbar.set)
        self.history_listbox.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.history_listbox.bind("<Double-Button-1>", self._on_history_select)

    # ==================== Tab 2: 神种图鉴 ====================
    def _build_godseeds_tab(self):
        c = self.COLORS
        tab = self.tab_godseeds

        # 顶部：分类筛选 + 版本筛选
        filter_frame = ttk.Frame(tab)
        filter_frame.pack(fill="x", padx=0, pady=(12, 6))

        ttk.Label(filter_frame, text="🏷 分类：").pack(side="left", padx=(0, 4))

        self.god_category_var = tk.StringVar(value="全部")
        cat_values = ["全部"] + [cat.value for cat in CATEGORY_ORDER]
        self.god_category_combo = ttk.Combobox(
            filter_frame, textvariable=self.god_category_var,
            values=cat_values, state="readonly", font=("Segoe UI", 9), width=20
        )
        self.god_category_combo.pack(side="left", padx=(0, 16))
        self.god_category_combo.bind("<<ComboboxSelected>>", self._refresh_godseed_list)

        ttk.Label(filter_frame, text="🎮 版本筛选：").pack(side="left", padx=(0, 4))

        self.god_version_var = tk.StringVar(value="全部")
        ver_values = ["全部"] + [v.name for v in VERSIONS]
        self.god_version_combo = ttk.Combobox(
            filter_frame, textvariable=self.god_version_var,
            values=ver_values, state="readonly", font=("Segoe UI", 9), width=18
        )
        self.god_version_combo.pack(side="left")
        self.god_version_combo.bind("<<ComboboxSelected>>", self._refresh_godseed_list)

        # 统计
        self.god_count_label = tk.Label(
            filter_frame, text="", font=("Segoe UI", 9, "italic"),
            fg=c["accent2"], bg=c["bg"]
        )
        self.god_count_label.pack(side="right")

        # 神种列表
        list_frame = ttk.Frame(tab)
        list_frame.pack(fill="both", expand=True, pady=(4, 0))

        self.godseed_listbox = tk.Listbox(
            list_frame, font=("Cascadia Code", 10),
            bg=c["list_bg"], fg=c["fg"],
            selectbackground=c["accent"], selectforeground="#000000",
            activestyle="none", borderwidth=0, highlightthickness=0, relief="flat",
            height=16
        )
        gs_scrollbar = tk.Scrollbar(list_frame, orient="vertical", command=self.godseed_listbox.yview)
        self.godseed_listbox.configure(yscrollcommand=gs_scrollbar.set)
        self.godseed_listbox.pack(side="left", fill="both", expand=True)
        gs_scrollbar.pack(side="right", fill="y")
        self.godseed_listbox.bind("<<ListboxSelect>>", self._on_godseed_select)

        # 详情面板
        detail_frame = ttk.LabelFrame(tab, text=" 📖 种子详情 ", padding=(12, 8))
        detail_frame.pack(fill="x", pady=(6, 0))

        self.god_detail_title = tk.Label(
            detail_frame, text="选择一个神种查看详情", font=("Segoe UI", 13, "bold"),
            fg=c["god_tag"], bg=c["bg"], anchor="w"
        )
        self.god_detail_title.pack(fill="x")

        self.god_detail_seed = tk.Label(
            detail_frame, text="", font=("Cascadia Code", 11),
            fg=c["accent"], bg=c["bg"], anchor="w"
        )
        self.god_detail_seed.pack(fill="x", pady=(2, 0))

        self.god_detail_desc = tk.Label(
            detail_frame, text="", font=("Segoe UI", 9),
            fg=c["fg"], bg=c["bg"], anchor="w", wraplength=700, justify="left"
        )
        self.god_detail_desc.pack(fill="x", pady=(4, 2))

        self.god_detail_hl = tk.Label(
            detail_frame, text="", font=("Segoe UI", 9, "italic"),
            fg=c["accent2"], bg=c["bg"], anchor="w", wraplength=700, justify="left"
        )
        self.god_detail_hl.pack(fill="x")

        self.god_detail_ver = tk.Label(
            detail_frame, text="", font=("Segoe UI", 8),
            fg=c["info"], bg=c["bg"], anchor="w"
        )
        self.god_detail_ver.pack(fill="x", pady=(4, 0))

        # 使用此种子按钮
        btn_frame = ttk.Frame(tab)
        btn_frame.pack(fill="x", pady=(8, 4))

        self.btn_use_godseed = tk.Button(
            btn_frame, text="🎯 使用此种子", font=("Segoe UI", 10, "bold"),
            bg="#c8a048", fg="#1a1a0f", activebackground="#dab858",
            activeforeground="#1a1a0f", relief="flat", padx=20, pady=6,
            cursor="hand2", command=self._on_use_godseed
        )
        self.btn_use_godseed.pack(side="left")

        self.btn_copy_godseed = tk.Button(
            btn_frame, text="📋 复制种子码", font=("Segoe UI", 9),
            bg=c["btn_bg"], fg=c["fg"], activebackground="#3d3d2a",
            relief="flat", padx=14, pady=6, cursor="hand2",
            command=self._on_copy_godseed
        )
        self.btn_copy_godseed.pack(side="left", padx=6)

        # 初始化列表
        self._filtered_god_seeds: List[GodSeed] = []
        self._selected_god_seed: Optional[GodSeed] = None
        self._refresh_godseed_list()

    # ==================== 神种筛选与展示 ====================
    def _get_filtered_god_seeds(self) -> List[GodSeed]:
        cat = self.god_category_var.get()
        ver = self.god_version_var.get()

        filtered = list(GOD_SEEDS)

        if cat != "全部":
            filtered = [gs for gs in filtered if gs.category.value == cat]

        if ver != "全部":
            filtered = [gs for gs in filtered if ver in gs.compatible_versions]

        # 按分类顺序排序
        def sort_key(gs: GodSeed):
            try:
                cat_idx = CATEGORY_ORDER.index(gs.category)
            except ValueError:
                cat_idx = 99
            return (cat_idx, gs.name)
        filtered.sort(key=sort_key)
        return filtered

    def _refresh_godseed_list(self, event=None):
        self._filtered_god_seeds = self._get_filtered_god_seeds()
        self.godseed_listbox.delete(0, tk.END)

        for gs in self._filtered_god_seeds:
            cat_icon = gs.category.value[:2]  # 取 emoji
            display = f"{cat_icon}  {gs.name}"
            # 截断
            if len(display) > 52:
                display = display[:51] + "…"
            self.godseed_listbox.insert(tk.END, display)

        self.god_count_label.config(text=f"共 {len(self._filtered_god_seeds)} 个神种")

    def _on_godseed_select(self, event):
        sel = self.godseed_listbox.curselection()
        if not sel:
            return
        idx = sel[0]
        if 0 <= idx < len(self._filtered_god_seeds):
            gs = self._filtered_god_seeds[idx]
            self._selected_god_seed = gs

            self.god_detail_title.config(text=f"🌟 {gs.name}")
            self.god_detail_seed.config(text=f"种子：{gs.display_seed}")
            self.god_detail_desc.config(text=gs.description)
            self.god_detail_hl.config(text="✨ " + "  |  ".join(gs.highlights))
            self.god_detail_ver.config(
                text=f"📦 兼容版本：{'、'.join(gs.compatible_versions)}"
            )

    def _on_use_godseed(self):
        if not self._selected_god_seed:
            messagebox.showinfo("提示", "请先在列表中选择一个神种")
            return
        gs = self._selected_god_seed

        # 自动切换到「种子生成」标签页
        self.notebook.select(0)

        # 尝试匹配兼容版本
        ver_name = gs.compatible_versions[0] if gs.compatible_versions else "Java 1.21"
        # 在 VERSIONS 中精确查找
        matched_ver = None
        for v in VERSIONS:
            if v.name == ver_name:
                matched_ver = v
                break
        if not matched_ver:
            matched_ver = VERSIONS[0]

        self.current_version = matched_ver
        self.version_var.set(matched_ver.name)
        self._on_version_change()

        if gs.is_text_seed:
            self.mode_var.set("text")
            self._on_mode_change()
            self.text_entry.delete(0, tk.END)
            self.text_entry.insert(0, gs.seed_value)
            # 使用文本种子生成
            num, text, source = generate_seed(matched_ver, text=gs.seed_value)
        else:
            try:
                num = int(gs.seed_value)
            except ValueError:
                num = 0
            self.mode_var.set("random")
            self._on_mode_change()
            text = gs.seed_value
            source = f"神种「{gs.name}」"

        self.current_seed_num = num
        self.current_seed_text = text
        self._update_display(num, text, matched_ver, source)

        now = datetime.now().strftime("%H:%M:%S")
        self.seed_history.append((num, text, matched_ver, now))
        self._update_history()

        self.status_var.set(f"🌟 已加载神种「{gs.name}」— {source}")

    def _on_copy_godseed(self):
        if not self._selected_god_seed:
            messagebox.showinfo("提示", "请先在列表中选择一个神种")
            return
        gs = self._selected_god_seed
        ok = copy_to_clipboard(gs.seed_value)
        if ok:
            self.status_var.set(f"📋 已复制神种「{gs.name}」→ {gs.display_seed}")
        else:
            messagebox.showwarning("剪贴板", "复制失败，请手动复制")

    # ==================== 原有方法 ====================
    def _on_version_change(self, event=None):
        name = self.version_var.get()
        for v in VERSIONS:
            if v.name == name:
                self.current_version = v
                break
        self.version_desc_label.config(text=f"— {self.current_version.description}")

    def _on_mode_change(self):
        mode = self.mode_var.get()
        if mode == "text":
            self.text_frame.pack(anchor="w", pady=(8, 0))
            self.text_entry.focus_set()
            self.text_entry.select_range(0, tk.END)
        else:
            self.text_frame.pack_forget()

    def _on_generate(self):
        mode = self.mode_var.get()
        version = self.current_version
        try:
            if mode == "text":
                text = self.text_entry.get().strip()
                if not text:
                    messagebox.showwarning("提示", "请输入文字以转换为种子")
                    return
                num, text_seed, source = generate_seed(version, text=text)
            else:
                num, text_seed, source = generate_seed(version)

            self.current_seed_num = num
            self.current_seed_text = text_seed
            self._update_display(num, text_seed, version, source)

            now = datetime.now().strftime("%H:%M:%S")
            self.seed_history.append((num, text_seed, version, now))
            self._update_history()

            self.status_var.set(f"✅ 已生成 — {source}")
        except Exception as e:
            messagebox.showerror("错误", f"生成失败：{e}")

    def _update_display(self, num: int, text: str, version: MCVersion, source: str):
        self.seed_num_label.config(text=str(num))
        self.seed_text_label.config(text=f"文本种子: {text}")
        self.cmd_label.config(text=seed_to_minecraft_command(num, text, version))

        info = analyze_seed(num, version)
        self.analysis_text.config(state="normal")
        self.analysis_text.delete("1.0", tk.END)
        for label, detail in info:
            self.analysis_text.insert(tk.END, f"  {label}:  {detail}\n")
        self.analysis_text.config(state="disabled")

    def _copy_seed(self, which: str):
        if self.current_seed_num is None:
            messagebox.showinfo("提示", "请先生成种子")
            return
        if which == "num":
            text = str(self.current_seed_num)
        else:
            text = self.current_seed_text
        ok = copy_to_clipboard(text)
        if ok:
            self.status_var.set(f"📋 已复制「{text}」到剪贴板")
        else:
            messagebox.showwarning("剪贴板", "复制失败，请手动复制")

    def _update_history(self):
        self.history_listbox.delete(0, tk.END)
        for i, (num, text, ver, ts) in enumerate(reversed(self.seed_history[-30:]), 1):
            short_ver = ver.name.replace("Java ", "J").replace("基岩 ", "B")
            display = f"[{ts}] {short_ver} | {num}"
            if len(display) > 48:
                display = display[:47] + "…"
            self.history_listbox.insert(tk.END, display)

    def _on_history_select(self, event):
        sel = self.history_listbox.curselection()
        if not sel:
            return
        idx = len(self.seed_history) - 1 - sel[0]
        if 0 <= idx < len(self.seed_history):
            num, text, ver, ts = self.seed_history[idx]
            self.current_seed_num = num
            self.current_seed_text = text
            self.current_version = ver
            self.version_var.set(ver.name)
            self._on_version_change()
            self._update_display(num, text, ver, f"从历史恢复 (#{idx + 1})")
            self.status_var.set(f"📜 恢复历史记录 #{idx + 1} ({ts})")


# ========================================================================
#  入口
# ========================================================================
if __name__ == "__main__":
    root = tk.Tk()
    app = MCSeedGeneratorApp(root)
    root.mainloop()