# -*- coding: utf-8 -*-
"""
MBTI 人格测试 - 详细版 (40题)
基于 MBTI 四维度模型: E/I, S/N, T/F, J/P
"""

import tkinter as tk
from tkinter import ttk, messagebox


# ============================================================
# 题目数据
# 每道题包含: 题干、选项A、选项B、A对应的维度方向、B对应的维度方向
# 维度字母: E/I, S/N, T/F, J/P
# ============================================================

QUESTIONS = [
    # ---------- E/I 维度 (10题) ----------
    {"q": "在派对或聚会中,你更倾向于:", "a": ("主动认识很多新朋友", "E"),
     "b": ("和几个熟人进行深入交流", "I")},
    {"q": "经过一整天紧张的工作,你更想:", "a": ("约朋友出门放松一下", "E"),
     "b": ("一个人独处充电", "I")},
    {"q": "在群体讨论中,你通常:", "a": ("主动发言,不介意成为焦点", "E"),
     "b": ("更倾向倾听,话不多", "I")},
    {"q": "你更喜欢的工作环境是:", "a": ("团队协作、互动频繁", "E"),
     "b": ("独立工作、安静专注", "I")},
    {"q": "学习新东西时,你倾向于:", "a": ("边讨论边学习", "E"),
     "b": ("自己研读后再思考", "I")},
    {"q": "对你而言,精力来源于:", "a": ("和人相处让我精神振奋", "E"),
     "b": ("长时间社交会让我疲惫", "I")},
    {"q": "周末闲暇时你更愿意:", "a": ("约朋友聚会或出游", "E"),
     "b": ("在家看书、看电影", "I")},
    {"q": "面对新想法时,你会:", "a": ("立刻说出来一起讨论", "E"),
     "b": ("先在脑子里想清楚再说", "I")},
    {"q": "你的朋友圈:", "a": ("广泛,认识很多人", "E"),
     "b": ("精而少,关系都很深", "I")},
    {"q": "在陌生人面前:", "a": ("我能很快打开话匣子", "E"),
     "b": ("我需要时间才能放松下来", "I")},

    # ---------- S/N 维度 (10题) ----------
    {"q": "你日常更关注:", "a": ("现实、具体的事实", "S"),
     "b": ("想法、可能性、未来", "N")},
    {"q": "你更欣赏的人是:", "a": ("脚踏实地、务实的人", "S"),
     "b": ("富有想象力、有远见的人", "N")},
    {"q": "阅读时你更喜欢:", "a": ("按字面意思理解内容", "S"),
     "b": ("寻找深层含义和隐喻", "N")},
    {"q": "描述事情时你倾向于:", "a": ("具体细节、步骤明确", "S"),
     "b": ("概括大意、抓住本质", "N")},
    {"q": "做决定时你更依赖:", "a": ("过去的经验和事实", "S"),
     "b": ("直觉和灵感", "N")},
    {"q": "你对待新事物:", "a": ("看重它是否符合现实", "S"),
     "b": ("关心它可能带来的变化", "N")},
    {"q": "在工作中你更擅长:", "a": ("处理具体明确的事务", "S"),
     "b": ("进行抽象的构思和策划", "N")},
    {"q": "你认为更有价值的是:", "a": ("经过验证的传统方法", "S"),
     "b": ("创新的奇思妙想", "N")},
    {"q": "看到一幅画,你首先会注意:", "a": ("颜色、线条、构图等细节", "S"),
     "b": ("整体氛围和意境", "N")},
    {"q": "你思考问题的方式:", "a": ("一步步按部就班", "S"),
     "b": ("跳跃式联想", "N")},

    # ---------- T/F 维度 (10题) ----------
    {"q": "做决定时,你更看重:", "a": ("客观逻辑和事实", "T"),
     "b": ("个人价值观和他人感受", "F")},
    {"q": "朋友向你倾诉烦恼时,你通常:", "a": ("帮他分析问题找办法", "T"),
     "b": ("先共情、安慰他的情绪", "F")},
    {"q": "你更欣赏的品质是:", "a": ("理性、公正、能力强", "T"),
     "b": ("温暖、善良、有同理心", "F")},
    {"q": "评价一件事时,你倾向:", "a": ("客观判断对错", "T"),
     "b": ("考虑它对人的影响", "F")},
    {"q": "发生争执时,你更在意:", "a": ("弄清谁对谁错", "T"),
     "b": ("维护关系和谐", "F")},
    {"q": "你认为好的领导应该:", "a": ("公平公正、赏罚分明", "T"),
     "b": ("体恤下属、关心团队", "F")},
    {"q": "接到任务时你优先考虑:", "a": ("是否合理可行", "T"),
     "b": ("是否符合大家的意愿", "F")},
    {"q": "给反馈时你倾向于:", "a": ("直接指出问题", "T"),
     "b": ("委婉表达避免伤人", "F")},
    {"q": "当别人批评你时:", "a": ("我会客观评估他说得对不对", "T"),
     "b": ("我会比较在意他的态度", "F")},
    {"q": "看电影时你更容易:", "a": ("分析情节逻辑是否合理", "T"),
     "b": ("被角色的情感打动", "F")},

    # ---------- J/P 维度 (10题) ----------
    {"q": "关于计划:", "a": ("我喜欢提前制定详细计划", "J"),
     "b": ("我喜欢灵活应对、随机应变", "P")},
    {"q": "你的工作区:", "a": ("整洁有序", "J"),
     "b": ("有点乱,但我知道东西在哪", "P")},
    {"q": "完成任务时你倾向于:", "a": ("提前完成,避免最后赶工", "J"),
     "b": ("在截止线前才最有灵感", "P")},
    {"q": "出门旅行你:", "a": ("行程安排得明明白白", "J"),
     "b": ("走到哪算哪,保留弹性", "P")},
    {"q": "你对规则的态度:", "a": ("规则应该遵守", "J"),
     "b": ("规则是死的,可以灵活处理", "P")},
    {"q": "做选择时你倾向于:", "a": ("尽早做决定、确定方向", "J"),
     "b": ("多收集信息、保持开放选项", "P")},
    {"q": "你生活中的节奏:", "a": ("有规律,按部就班", "J"),
     "b": ("比较随性,变化多", "P")},
    {"q": "看到待办清单上没完成的事:", "a": ("我会焦虑,想立刻完成", "J"),
     "b": ("我觉得没关系,慢慢来", "P")},
    {"q": "你喜欢的生活是:", "a": ("稳定、可预期", "J"),
     "b": ("多变、充满惊喜", "P")},
    {"q": "对待截止日期:", "a": ("总是提前交付", "J"),
     "b": ("经常踩点完成", "P")},
]


# ============================================================
# 16 型人格详细分析库
# 每个类型包含: 别名、群体、标签、特点、优势、弱点、职业建议、人际建议、名人
# ============================================================

TYPE_PROFILES = {
    "INTJ": {
        "name": "建筑师", "group": "分析员 (NT)", "emoji": "♟",
        "tags": ["独立", "战略型", "理性", "有远见"],
        "summary": "富有想象力又有决断力的战略思考者,凡事都有计划。私底下浪漫、敏感,但表面冷静理性。",
        "strengths": ["快速学习,擅长抽象思考", "战略眼光长远,能洞察趋势",
                      "独立自主,不盲从", "理性、有决断力"],
        "weaknesses": ["可能显得冷漠、傲慢", "对低效率的人和事缺乏耐心",
                       "情感表达不够", "容易陷入完美主义"],
        "careers": "适合:战略规划、科学研究、投资分析、系统架构、技术管理、咨询顾问",
        "relationship": "需要独处空间,渴望深度交流。恋爱中忠诚但表达含蓄,找一个能理解你内心世界的伴侣很重要。",
        "celebrities": "代表人物:马斯克(Elon Musk)、尼采、弗里斯·容格",
    },
    "INTP": {
        "name": "逻辑学家", "group": "分析员 (NT)", "emoji": "🔬",
        "tags": ["分析型", "好奇", "理论", "独立"],
        "summary": "对知识有强烈渴求的思考者,喜欢拆解事物弄清原理。脑子里有无数个有趣的想法。",
        "strengths": ["逻辑思维极强", "充满好奇心,知识面广",
                      "独立、富有创造力", "客观公正"],
        "weaknesses": ["容易想得多、做得少", "对常规琐事缺乏耐心",
                       "不擅长情感表达", "有时过于挑剔"],
        "careers": "适合:科学研究、软件工程、数据分析、数学、哲学、理论物理",
        "relationship": "重视精神层面的契合,需要伴侣能跟上你的思维节奏。约会对你来说像头脑风暴。",
        "celebrities": "代表人物:爱因斯坦、比尔·盖茨、笛卡尔",
    },
    "ENTJ": {
        "name": "指挥官", "group": "分析员 (NT)", "emoji": "👑",
        "tags": ["领导力", "果断", "高效", "战略型"],
        "summary": "天生的领导者,富有魅力、自信,能把一群人组织起来朝共同目标前进。",
        "strengths": ["天生的领导力", "高效、执行力强",
                      "战略思维清晰", "自信、果断"],
        "weaknesses": ["有时过于强势、不留情面", "对效率低的人缺乏耐心",
                       "工作狂倾向", "情感敏感度较低"],
        "careers": "适合:企业管理、创业、投行、律师、政治、高管",
        "relationship": "关系中也是主导者,需要一个独立、能与你并肩作战的伴侣。注意倾听伴侣的感受。",
        "celebrities": "代表人物:乔布斯、拿破仑、玛格丽特·撒切尔",
    },
    "ENTP": {
        "name": "辩论家", "group": "分析员 (NT)", "emoji": "💡",
        "tags": ["创新", "机智", "好奇", "辩论"],
        "summary": "聪明、好奇的思想者,无法抗拒思维上的挑战。喜欢打破常规、质疑权威。",
        "strengths": ["创新思维活跃", "口才极佳、善于说服",
                      "适应力强", "充满好奇心和想象力"],
        "weaknesses": ["容易厌倦、虎头蛇尾", "好辩,有时让身边的人不舒服",
                       "不擅长落地执行", "对细节缺乏耐心"],
        "careers": "适合:创业、律师、市场营销、媒体、发明家、咨询师",
        "relationship": "恋爱中喜欢思想上的火花,需要一个能与你唇枪舌剑、又彼此欣赏的伴侣。",
        "celebrities": "代表人物:爱迪生、达·芬奇、马克·吐温",
    },

    "INFJ": {
        "name": "提倡者", "group": "外交家 (NF)", "emoji": "🌙",
        "tags": ["理想主义", "深刻", "有同理心", "有远见"],
        "summary": "安静而神秘,同时又鼓舞人心、不知疲倦的理想主义者。罕见而有洞察力。",
        "strengths": ["洞察力强,能看透本质", "深刻的同理心",
                      "有理想、有使命感", "坚定、有原则"],
        "weaknesses": ["容易过度敏感", "完美主义,容易精疲力竭",
                       "不轻易敞开心扉", "对冲突极度反感"],
        "careers": "适合:心理咨询、写作、教育、公益、艺术、人文研究",
        "relationship": "深情而专一,渴望灵魂伴侣。慢热但一旦投入便全心全意。需要被理解,而非被改变。",
        "celebrities": "代表人物:特蕾莎修女、马丁·路德·金、柏拉图",
    },
    "INFP": {
        "name": "调停者", "group": "外交家 (NF)", "emoji": "🕊",
        "tags": ["理想主义", "浪漫", "真诚", "富有想象"],
        "summary": "诗意、善良的利他主义者,总是热切地为正义事业而努力。内心世界丰富而美丽。",
        "strengths": ["富有想象力和创造力", "真诚、有同理心",
                      "理想主义、有原则", "对人对事充满热情"],
        "weaknesses": ["容易陷入自我怀疑", "对批评过度敏感",
                       "现实中容易失落", "有时过于理想化"],
        "careers": "适合:写作、艺术、心理咨询、公益、人文社科、音乐",
        "relationship": "渴望深刻、真实的情感联结。恋爱中的浪漫主义者,愿意为爱人付出,但也需要被珍视。",
        "celebrities": "代表人物:莎士比亚、J.R.R.托尔金、海伦·凯勒",
    },
    "ENFJ": {
        "name": "主人公", "group": "外交家 (NF)", "emoji": "🌟",
        "tags": ["魅力型", "热心", "有感染力", "利他"],
        "summary": "富有魅力、鼓舞人心的领导者,能让听众为之倾倒。天生的导师和组织者。",
        "strengths": ["天生的感染力和领导力", "极强的人际敏感度",
                      "热心助人、利他", "善于沟通和组织"],
        "weaknesses": ["过于在意他人评价", "有时过于管控他人",
                       "容易忽视自己的需求", "理想化人际关系"],
        "careers": "适合:教育、培训、HR、公关、政治、心理咨询、销售管理",
        "relationship": "温暖的伴侣和导师,会主动营造关系的氛围。注意给伴侣独立空间。",
        "celebrities": "代表人物:奥巴马、奥普拉、曼德拉",
    },
    "ENFP": {
        "name": "竞选者", "group": "外交家 (NF)", "emoji": "🌈",
        "tags": ["热情", "创意", "自由", "好奇"],
        "summary": "热情、有创造力、爱社交的自由灵魂,总能找到理由微笑。世界对他们来说是充满可能性的游乐场。",
        "strengths": ["热情洋溢、有感染力", "想象力丰富、有创意",
                      "好奇心强、人际敏感", "适应力强"],
        "weaknesses": ["注意力容易分散", "讨厌琐碎和重复",
                       "容易想得太多", "有时缺乏条理"],
        "careers": "适合:创意行业、市场营销、媒体、心理咨询、艺术、创业",
        "relationship": "恋爱中热情似火,需要自由和新鲜感。找一个能跟你一起探索世界的伴侣。",
        "celebrities": "代表人物:罗宾·威廉姆斯、沃尔特·迪士尼、马克·吐温",
    },

    "ISTJ": {
        "name": "物流师", "group": "守护者 (SJ)", "emoji": "📋",
        "tags": ["务实", "可靠", "严谨", "守秩序"],
        "summary": "实际、注重事实的人,可靠性不容怀疑。默默把事情做好的中流砥柱。",
        "strengths": ["可靠、责任心强", "事实导向、严谨",
                      "有条理、守时守信", "踏实、稳定"],
        "weaknesses": ["有时过于刻板、固执", "对抽象理论缺乏耐心",
                       "不擅长表达情感", "抗拒变化"],
        "careers": "适合:会计、审计、工程、法律、军事、行政管理、IT运维",
        "relationship": "忠诚踏实的伴侣,表达爱意靠行动而非甜言蜜语。重视承诺和稳定。",
        "celebrities": "代表人物:乔治·华盛顿、沃伦·巴菲特、安吉拉·默克尔",
    },
    "ISFJ": {
        "name": "守护者", "group": "守护者 (SJ)", "emoji": "🛡",
        "tags": ["温暖", "尽职", "细心", "忠诚"],
        "summary": "非常专注、温暖的守护者,时刻准备保护爱的人。世界背后默默付出的英雄。",
        "strengths": ["细心周到、有同理心", "忠诚、可靠",
                      "记忆力好、注重细节", "乐于奉献"],
        "weaknesses": ["不善表达自己的需求", "容易过度付出而疲惫",
                       "抗拒变化", "对冲突敏感"],
        "careers": "适合:护理、教育、医疗、社工、行政、客服、室内设计",
        "relationship": "体贴入微的伴侣,记得爱人所有的偏好和重要日子。要学着接受关怀而非只是给予。",
        "celebrities": "代表人物:特蕾莎修女(也有说INFJ)、凯特·米德尔顿",
    },
    "ESTJ": {
        "name": "总经理", "group": "守护者 (SJ)", "emoji": "⚙",
        "tags": ["组织力", "果断", "务实", "管理型"],
        "summary": "出色的管理者,在管理事物或人员方面无与伦比。秩序和效率的化身。",
        "strengths": ["组织管理能力强", "果断、执行力强",
                      "务实、负责", "公正、有原则"],
        "weaknesses": ["有时过于强势、不灵活", "对情感不敏感",
                       "固执、抗拒变化", "对低效零容忍"],
        "careers": "适合:企业管理、公务员、金融、法官、项目经理、军官",
        "relationship": "踏实可靠的伴侣,把家庭经营得井井有条。学着放下掌控,多倾听伴侣的心声。",
        "celebrities": "代表人物:米歇尔·奥巴马、亨利·福特、詹姆斯·门罗",
    },
    "ESFJ": {
        "name": "执政官", "group": "守护者 (SJ)", "emoji": "💝",
        "tags": ["热心", "合群", "细心", "传统"],
        "summary": "极有同情心、受欢迎的人,总是热心帮助别人。社交圈里温暖的中心。",
        "strengths": ["热心、有同理心", "组织能力强、受欢迎",
                      "忠诚、负责", "注重细节和传统"],
        "weaknesses": ["过于在意他人看法", "有时爱管闲事",
                       "对变化敏感", "容易忽略自我"],
        "careers": "适合:教育、HR、护理、活动策划、销售、餐饮管理、社工",
        "relationship": "温暖体贴的伴侣,经营家庭和关系如鱼得水。学会给自己留点空间。",
        "celebrities": "代表人物:泰勒·斯威夫特、比尔·克林顿、詹妮弗·加纳",
    },

    "ISTP": {
        "name": "鉴赏家", "group": "探险家 (SP)", "emoji": "🔧",
        "tags": ["冷静", "实用", "动手能力", "独立"],
        "summary": "大胆而实际的实验家,擅长使用各种工具。危机中最冷静的那个人。",
        "strengths": ["动手能力极强", "冷静、临场反应快",
                      "实用主义、灵活", "独立、低调"],
        "weaknesses": ["不擅表达情感", "容易厌倦常规",
                       "有时显得冷漠", "对承诺有时抗拒"],
        "careers": "适合:工程师、机械师、飞行员、消防员、程序员、外科医生",
        "relationship": "独立而自由的伴侣,用行动而非言语表达爱。需要私人空间和刺激感。",
        "celebrities": "代表人物:史蒂夫·乔布斯(也有说ENTP)、克林特·伊斯特伍德、迈克尔·乔丹",
    },
    "ISFP": {
        "name": "探险家", "group": "探险家 (SP)", "emoji": "🎨",
        "tags": ["艺术型", "温和", "敏感", "自由"],
        "summary": "灵活、有魅力的艺术家,随时准备探索和尝试新事物。生活本身就是他们的画布。",
        "strengths": ["艺术天赋和审美", "温和、有同理心",
                      "灵活、活在当下", "忠诚于自己的价值观"],
        "weaknesses": ["容易怀疑自己", "回避冲突和压力",
                       "缺乏长远规划", "对批评敏感"],
        "careers": "适合:艺术家、设计师、音乐家、厨师、摄影师、兽医、按摩师",
        "relationship": "温柔而深情的伴侣,用细腻的行动表达爱。渴望自由和被理解。",
        "celebrities": "代表人物:迈克尔·杰克逊、鲍勃·迪伦、弗里达·卡罗",
    },
    "ESTP": {
        "name": "企业家", "group": "探险家 (SP)", "emoji": "⚡",
        "tags": ["行动派", "大胆", "机智", "爱冒险"],
        "summary": "聪明、精力充沛的感知者,真心享受生活在边缘的感觉。永远在行动的人。",
        "strengths": ["行动力强、果断", "临场应变能力佳",
                      "善于观察、社交魅力", "敢于冒险"],
        "weaknesses": ["容易冲动、缺乏规划", "对理论和长篇大论不耐烦",
                       "容易厌倦", "有时忽视他人感受"],
        "careers": "适合:销售、创业、运动、紧急救援、警察、股票交易、市场营销",
        "relationship": "热情直接的伴侣,恋爱像冒险。需要新鲜感和刺激,避免因无聊而出轨。",
        "celebrities": "代表人物:麦当娜、唐纳德·特朗普、欧内斯特·海明威",
    },
    "ESFP": {
        "name": "表演者", "group": "探险家 (SP)", "emoji": "🎭",
        "tags": ["热情", "活力", "享受当下", "社交型"],
        "summary": "自发、精力充沛、热情的表演者,生活在他们周围永远不会无聊。聚会中的灵魂人物。",
        "strengths": ["热情洋溢、有感染力", "审美和品味出色",
                      "观察力强、人际敏感", "享受生活、活在当下"],
        "weaknesses": ["容易厌倦、缺乏长远规划", "回避冲突和压力",
                       "对理论缺乏耐心", "有时过于追求享乐"],
        "careers": "适合:表演、活动策划、销售、导游、时尚、儿童教育、餐饮",
        "relationship": "热情似火、令人愉悦的伴侣,生活因此色彩斑斓。学着面对关系中的现实问题。",
        "celebrities": "代表人物:玛丽莲·梦露、埃尔顿·约翰、阿黛尔",
    },
}

# 维度说明(用于结果页展示偏好强度)
DIMENSION_INFO = {
    "E": ("Extraversion 外向", "精力来源:外部世界的人与活动"),
    "I": ("Introversion 内向", "精力来源:内部世界的思想与情感"),
    "S": ("Sensing 感觉", "信息获取:具体事实、细节、经验"),
    "N": ("Intuition 直觉", "信息获取:可能性、关联、未来"),
    "T": ("Thinking 思考", "决策方式:逻辑、客观、公平"),
    "F": ("Feeling 情感", "决策方式:价值观、和谐、感受"),
    "J": ("Judging 判断", "生活方式:计划、有序、确定"),
    "P": ("Perceiving 知觉", "生活方式:灵活、开放、随性"),
}


# ============================================================
# GUI 应用
# ============================================================

class MBTIApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MBTI 人格测试 - 详细版")
        self.root.geometry("720x560")
        self.root.minsize(680, 520)

        # 配色
        self.bg = "#F7F8FC"
        self.card = "#FFFFFF"
        self.primary = "#5B6CFF"
        self.primary_dark = "#3F4FD8"
        self.text = "#222831"
        self.muted = "#6B7280"
        self.root.configure(bg=self.bg)

        # 状态
        self.answers = {}   # 题号 -> 'A'/'B'
        self.current = 0
        self.total = len(QUESTIONS)

        # 字体(Windows 默认)
        self.f_title = ("Microsoft YaHei", 22, "bold")
        self.f_h = ("Microsoft YaHei", 14, "bold")
        self.f_body = ("Microsoft YaHei", 11)
        self.f_small = ("Microsoft YaHei", 10)
        self.f_opt = ("Microsoft YaHei", 11)

        self._build_start_view()

    # ---------- 启动页 ----------
    def _build_start_view(self):
        self._clear_root()
        wrap = tk.Frame(self.root, bg=self.bg)
        wrap.pack(expand=True, fill="both", padx=40, pady=40)

        tk.Label(wrap, text="🧠  MBTI 人格测试", font=self.f_title,
                 bg=self.bg, fg=self.primary).pack(pady=(20, 8))
        tk.Label(wrap, text="详细版 · 40 题", font=self.f_h,
                 bg=self.bg, fg=self.text).pack(pady=(0, 16))

        intro = ("本测试基于 MBTI 四维度模型,帮你了解自己的人格偏好。\n"
                 "·  E / I  外向 vs 内向   (精力来源)\n"
                 "·  S / N  感觉 vs 直觉   (信息获取)\n"
                 "·  T / F  思考 vs 情感   (决策方式)\n"
                 "·  J / P  判断 vs 知觉   (生活方式)\n\n"
                 "请凭第一直觉作答,没有对错之分。耗时约 8-12 分钟。")
        tk.Label(wrap, text=intro, font=self.f_body, bg=self.bg,
                 fg=self.muted, justify="left").pack(pady=(0, 8))

        tk.Label(wrap, text="提示:不要过度思考,选最像你的那个选项。", font=self.f_small,
                 bg=self.bg, fg=self.muted).pack(pady=(4, 24))

        btn = tk.Button(wrap, text="开 始 测 试  →", font=self.f_h,
                        bg=self.primary, fg="white", activebackground=self.primary_dark,
                        activeforeground="white", relief="flat", cursor="hand2",
                        padx=24, pady=10, command=self._build_quiz_view)
        btn.pack()

    # ---------- 测试页 ----------
    def _build_quiz_view(self):
        self._clear_root()
        self.answers = {}
        self.current = 0

        # 顶部
        top = tk.Frame(self.root, bg=self.bg)
        top.pack(fill="x", padx=30, pady=(20, 6))
        tk.Label(top, text=f"MBTI 测试", font=self.f_h, bg=self.bg,
                 fg=self.text).pack(side="left")
        self.progress_label = tk.Label(top, text="", font=self.f_small,
                                       bg=self.bg, fg=self.muted)
        self.progress_label.pack(side="right")

        # 进度条
        self.progress_var = tk.DoubleVar(value=0)
        self.progress_bar = ttk.Progressbar(self.root, orient="horizontal",
                                            length=640, mode="determinate",
                                            maximum=self.total, variable=self.progress_var)
        self.progress_bar.pack(fill="x", padx=30, pady=(0, 16))

        # 题目卡片
        card = tk.Frame(self.root, bg=self.card, relief="flat", bd=0,
                        highlightbackground="#E5E7EB", highlightthickness=1)
        card.pack(fill="both", expand=True, padx=30, pady=(0, 12))

        self.q_index_label = tk.Label(card, text="", font=self.f_small,
                                      bg=self.card, fg=self.primary)
        self.q_index_label.pack(anchor="w", padx=24, pady=(20, 4))

        self.q_text_label = tk.Label(card, text="", font=self.f_h, bg=self.card,
                                     fg=self.text, wraplength=580, justify="left",
                                     anchor="w")
        self.q_text_label.pack(anchor="w", padx=24, pady=(0, 16))

        # 选项
        self.opt_var = tk.StringVar(value="")
        self.opt_a = tk.Radiobutton(card, text="", font=self.f_opt, bg=self.card,
                                    fg=self.text, activebackground=self.card,
                                    selectcolor=self.card, variable=self.opt_var,
                                    value="A", cursor="hand2", anchor="w",
                                    justify="left", wraplength=560,
                                    command=self._on_select)
        self.opt_a.pack(fill="x", padx=20, pady=6)

        self.opt_b = tk.Radiobutton(card, text="", font=self.f_opt, bg=self.card,
                                    fg=self.text, activebackground=self.card,
                                    selectcolor=self.card, variable=self.opt_var,
                                    value="B", cursor="hand2", anchor="w",
                                    justify="left", wraplength=560,
                                    command=self._on_select)
        self.opt_b.pack(fill="x", padx=20, pady=6)

        # 底部按钮
        bottom = tk.Frame(self.root, bg=self.bg)
        bottom.pack(fill="x", padx=30, pady=(4, 20))

        self.prev_btn = tk.Button(bottom, text="← 上一题", font=self.f_body,
                                  bg="#E5E7EB", fg=self.text, relief="flat",
                                  cursor="hand2", padx=14, pady=6,
                                  command=self._prev_question)
        self.prev_btn.pack(side="left")

        self.next_btn = tk.Button(bottom, text="下一题 →", font=self.f_body,
                                  bg=self.primary, fg="white", relief="flat",
                                  cursor="hand2", padx=14, pady=6,
                                  command=self._next_question)
        self.next_btn.pack(side="right")

        self._render_question()

    def _render_question(self):
        q = QUESTIONS[self.current]
        self.q_index_label.config(text=f"第 {self.current + 1} / {self.total} 题")
        self.q_text_label.config(text=q["q"])
        self.opt_a.config(text="A. " + q["a"][0])
        self.opt_b.config(text="B. " + q["b"][0])

        # 恢复已选答案
        prev = self.answers.get(self.current, "")
        self.opt_var.set(prev)

        # 进度
        answered = len(self.answers)
        self.progress_var.set(answered)
        self.progress_label.config(text=f"已答 {answered} / {self.total}")

        # 按钮状态
        self.prev_btn.config(state="normal" if self.current > 0 else "disabled")
        if self.current == self.total - 1:
            self.next_btn.config(text="查看结果 ✦")
        else:
            self.next_btn.config(text="下一题 →")

    def _on_select(self):
        self.answers[self.current] = self.opt_var.get()
        self.progress_var.set(len(self.answers))
        self.progress_label.config(text=f"已答 {len(self.answers)} / {self.total}")

    def _next_question(self):
        if self.opt_var.get() not in ("A", "B"):
            messagebox.showinfo("提示", "请先选择一个选项")
            return
        self.answers[self.current] = self.opt_var.get()
        if self.current < self.total - 1:
            self.current += 1
            self._render_question()
        else:
            self._show_result()

    def _prev_question(self):
        if self.current > 0:
            self.current -= 1
            self._render_question()

    # ---------- 结果页 ----------
    def _show_result(self):
        # 统计各维度计数
        scores = {"E": 0, "I": 0, "S": 0, "N": 0,
                  "T": 0, "F": 0, "J": 0, "P": 0}
        for idx, ans in self.answers.items():
            q = QUESTIONS[idx]
            scores[q[ans.lower()][1]] += 1

        # 确定类型
        mbti = ""
        mbti += "E" if scores["E"] >= scores["I"] else "I"
        mbti += "S" if scores["S"] >= scores["N"] else "N"
        mbti += "T" if scores["T"] >= scores["F"] else "F"
        mbti += "J" if scores["J"] >= scores["P"] else "P"

        profile = TYPE_PROFILES[mbti]
        self._build_result_view(mbti, scores, profile)

    def _build_result_view(self, mbti, scores, profile):
        self._clear_root()

        # 容器(支持滚动)
        canvas = tk.Canvas(self.root, bg=self.bg, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        content = tk.Frame(canvas, bg=self.bg)
        content_window = canvas.create_window((0, 0), window=content, anchor="nw")

        def _on_configure(event):
            canvas.configure(scrollregion=canvas.bbox("all"))
        content.bind("<Configure>", _on_configure)

        def _resize_width(event):
            canvas.itemconfig(content_window, width=event.width)
        canvas.bind("<Configure>", _resize_width)

        # 滚轮支持
        def _on_wheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        canvas.bind_all("<MouseWheel>", _on_wheel)
        self._bound_wheel = True

        # ===== 标题区 =====
        header = tk.Frame(content, bg=self.primary, padx=30, pady=24)
        header.pack(fill="x", padx=30, pady=(20, 14))

        tk.Label(header, text=f"{profile['emoji']}  {mbti}  ·  {profile['name']}",
                 font=("Microsoft YaHei", 26, "bold"), bg=self.primary,
                 fg="white").pack(anchor="w")
        tk.Label(header, text=f"{profile['group']}    |    {', '.join(profile['tags'])}",
                 font=self.f_body, bg=self.primary, fg="#E0E3FF").pack(anchor="w", pady=(4, 0))

        # ===== 维度偏好强度 =====
        dim_card = tk.Frame(content, bg=self.card, highlightbackground="#E5E7EB",
                            highlightthickness=1, padx=20, pady=16)
        dim_card.pack(fill="x", padx=30, pady=(0, 14))
        tk.Label(dim_card, text="📊  四维度偏好强度", font=self.f_h, bg=self.card,
                 fg=self.text).pack(anchor="w", pady=(0, 10))

        for pair in [("E", "I"), ("S", "N"), ("T", "F"), ("J", "P")]:
            a, b = pair
            total_pair = scores[a] + scores[b]
            pct_a = int(scores[a] / total_pair * 100) if total_pair else 50
            pct_b = 100 - pct_a
            self._draw_bar(dim_card, a, b, pct_a, pct_b)

        # ===== 概述 =====
        sum_card = self._section(content, "✦  人格概述")
        tk.Label(sum_card, text=profile["summary"], font=self.f_body, bg=self.card,
                 fg=self.text, wraplength=600, justify="left", anchor="w").pack(anchor="w")

        # ===== 优势 =====
        st_card = self._section(content, "💪  核心优势")
        for s in profile["strengths"]:
            tk.Label(st_card, text=f"·  {s}", font=self.f_body, bg=self.card,
                     fg=self.text, anchor="w").pack(anchor="w", padx=8)

        # ===== 弱点 =====
        wk_card = self._section(content, "⚠  潜在盲点")
        for w in profile["weaknesses"]:
            tk.Label(wk_card, text=f"·  {w}", font=self.f_body, bg=self.card,
                     fg=self.text, anchor="w").pack(anchor="w", padx=8)

        # ===== 职业 =====
        car_card = self._section(content, "💼  职业建议")
        tk.Label(car_card, text=profile["careers"], font=self.f_body, bg=self.card,
                 fg=self.text, wraplength=600, justify="left", anchor="w").pack(anchor="w")

        # ===== 关系 =====
        rel_card = self._section(content, "❤  人际与亲密关系")
        tk.Label(rel_card, text=profile["relationship"], font=self.f_body, bg=self.card,
                 fg=self.text, wraplength=600, justify="left", anchor="w").pack(anchor="w")

        # ===== 名人 =====
        cel_card = self._section(content, "🌟  同类名人")
        tk.Label(cel_card, text=profile["celebrities"], font=self.f_body, bg=self.card,
                 fg=self.muted, wraplength=600, justify="left", anchor="w").pack(anchor="w")

        # ===== 提示 =====
        tip_card = tk.Frame(content, bg="#FFF8E6", padx=20, pady=14,
                            highlightbackground="#F0D77B", highlightthickness=1)
        tip_card.pack(fill="x", padx=30, pady=(0, 20))
        tk.Label(tip_card, text=(
            "💡  MBTI 是了解自我的一种工具,不是标签或枷锁。\n"
            "人格类型描述的是「偏好」而非「能力」。每个维度上的强度越接近 50%,说明你越平衡。\n"
            "把它当成自我觉察的起点,而不是定义自己的终点。"
        ), font=self.f_small, bg="#FFF8E6", fg="#7A5A00",
            justify="left", anchor="w", wraplength=600).pack(anchor="w")

        # ===== 底部按钮 =====
        btns = tk.Frame(content, bg=self.bg)
        btns.pack(fill="x", padx=30, pady=(0, 28))

        tk.Button(btns, text="重新测试", font=self.f_body, bg="#E5E7EB",
                  fg=self.text, relief="flat", cursor="hand2", padx=18, pady=8,
                  command=self._build_start_view).pack(side="left")

        def _copy():
            self.root.clipboard_clear()
            self.root.clipboard_append(f"{mbti} - {profile['name']}")
            messagebox.showinfo("已复制", f"已复制到剪贴板:\n{mbti} - {profile['name']}")

        tk.Button(btns, text="复制结果", font=self.f_body, bg=self.primary,
                  fg="white", relief="flat", cursor="hand2", padx=18, pady=8,
                  command=_copy).pack(side="right")

    def _section(self, parent, title):
        card = tk.Frame(parent, bg=self.card, highlightbackground="#E5E7EB",
                        highlightthickness=1, padx=20, pady=14)
        card.pack(fill="x", padx=30, pady=(0, 12))
        tk.Label(card, text=title, font=self.f_h, bg=self.card,
                 fg=self.text).pack(anchor="w", pady=(0, 8))
        return card

    def _draw_bar(self, parent, a, b, pct_a, pct_b):
        row = tk.Frame(parent, bg=self.card)
        row.pack(fill="x", pady=6)

        a_label, a_desc = DIMENSION_INFO[a]
        b_label, b_desc = DIMENSION_INFO[b]

        tk.Label(row, text=f"{a_label}", font=self.f_small, bg=self.card,
                 fg=self.text, width=18, anchor="w").pack(side="left")

        bar = tk.Frame(row, bg="#EEF0F5", height=14)
        bar.pack(side="left", fill="x", expand=True, padx=8)

        fill = tk.Frame(bar, bg=self.primary, height=14)
        # 用 place 在 Frame 里精确控制宽度比例
        bar.pack_propagate(False)
        bar.update_idletasks()
        bar.bind("<Configure>", lambda e, f=fill, p=pct_a:
                 f.place(x=0, y=0, relheight=1, width=int(e.width * p / 100)))

        tk.Label(row, text=f"{pct_a}% / {pct_b}%", font=self.f_small, bg=self.card,
                 fg=self.muted, width=10, anchor="e").pack(side="right")

        # 第二行:对比说明
        desc = tk.Frame(parent, bg=self.card)
        desc.pack(fill="x", padx=0, pady=(0, 4))
        tk.Label(desc, text=a_desc, font=("Microsoft YaHei", 8), bg=self.card,
                 fg=self.muted, width=24, anchor="w", justify="left").pack(side="left")
        tk.Label(desc, text=b_desc, font=("Microsoft YaHei", 8), bg=self.card,
                 fg=self.muted, width=24, anchor="e", justify="right").pack(side="right")

    # ---------- 工具 ----------
    def _clear_root(self):
        # 解绑滚轮(如果之前绑定过)
        if getattr(self, "_bound_wheel", False):
            self.root.unbind_all("<MouseWheel>")
            self._bound_wheel = False
        for w in self.root.winfo_children():
            w.destroy()


def main():
    root = tk.Tk()
    MBTIApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
