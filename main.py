import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QButtonGroup, QRadioButton, 
    QScrollArea, QFrame, QGraphicsOpacityEffect, QSpacerItem, QSizePolicy
)
from PyQt6.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve, QPoint, QSize
from PyQt6.QtGui import QFont, QColor, QPalette, QLinearGradient, QPainter, QPen, QBrush, QPainterPath
from PyQt6.QtGui import QPixmap

MBTI_QUESTIONS = [
    {"id": 1, "dimension": "EI", "question": "在社交场合中，你通常会：", 
     "options": [
         {"text": "主动与陌生人交谈，感到精力充沛", "value": "E"},
         {"text": "先观察，等待合适的时机再加入对话", "value": "I"}
     ]},
    {"id": 2, "dimension": "EI", "question": "周末休息时，你更倾向于：", 
     "options": [
         {"text": "约朋友出去聚会或参加活动", "value": "E"},
         {"text": "在家享受独处时光，做自己喜欢的事", "value": "I"}
     ]},
    {"id": 3, "dimension": "EI", "question": "工作学习时，你更喜欢：", 
     "options": [
         {"text": "在有其他人的环境中，可以偶尔交流", "value": "E"},
         {"text": "在安静的环境中专注完成任务", "value": "I"}
     ]},
    {"id": 4, "dimension": "EI", "question": "你处理问题时：", 
     "options": [
         {"text": "喜欢先和别人讨论，边说边理清思路", "value": "E"},
         {"text": "先自己思考清楚，再和别人分享", "value": "I"}
     ]},
    {"id": 5, "dimension": "EI", "question": "你对参加大型聚会的感受是：", 
     "options": [
         {"text": "兴奋，能够认识很多新朋友", "value": "E"},
         {"text": "有些疲惫，需要独处时间恢复精力", "value": "I"}
     ]},
    {"id": 6, "dimension": "SN", "question": "你更关注：", 
     "options": [
         {"text": "具体的事实和细节", "value": "S"},
         {"text": "整体的模式和可能性", "value": "N"}
     ]},
    {"id": 7, "dimension": "SN", "question": "你处理信息的方式是：", 
     "options": [
         {"text": "依靠过去的经验和已有的知识", "value": "S"},
         {"text": "寻找新的方法和可能性", "value": "N"}
     ]},
    {"id": 8, "dimension": "SN", "question": "你更喜欢哪种描述更符合你：", 
     "options": [
         {"text": "注重实际，喜欢具体明确的事物", "value": "S"},
         {"text": "富有想象力，经常思考未来的可能性", "value": "N"}
     ]},
    {"id": 9, "dimension": "SN", "question": "当别人给你讲述一个故事时：", 
     "options": [
         {"text": "更关注具体的细节和事实", "value": "S"},
         {"text": "更关注背后的含义和整体印象", "value": "N"}
     ]},
    {"id": 10, "dimension": "SN", "question": "你学习新事物时：", 
     "options": [
         {"text": "喜欢从具体的例子和实践开始", "value": "S"},
         {"text": "喜欢先理解整体概念和理论", "value": "N"}
     ]},
    {"id": 11, "dimension": "TF", "question": "做决定时，你更依赖：", 
     "options": [
         {"text": "逻辑分析和客观事实", "value": "T"},
         {"text": "个人价值观和他人的感受", "value": "F"}
     ]},
    {"id": 12, "dimension": "TF", "question": "当朋友遇到困难时：", 
     "options": [
         {"text": "首先分析问题，提供解决方案", "value": "T"},
         {"text": "首先表达理解和支持，给予情感安慰", "value": "F"}
     ]},
    {"id": 13, "dimension": "TF", "question": "你认为更重要的是：", 
     "options": [
         {"text": "保持公正和客观", "value": "T"},
         {"text": "维护和谐的人际关系", "value": "F"}
     ]},
    {"id": 14, "dimension": "TF", "question": "你对批评的看法是：", 
     "options": [
         {"text": "更关注批评是否合理准确", "value": "T"},
         {"text": "更关注批评是否会伤害感情", "value": "F"}
     ]},
    {"id": 15, "dimension": "TF", "question": "在团队合作中：", 
     "options": [
         {"text": "更看重任务的完成质量", "value": "T"},
         {"text": "更看重团队成员的感受和关系", "value": "F"}
     ]},
    {"id": 16, "dimension": "JP", "question": "你安排生活的方式是：", 
     "options": [
         {"text": "提前计划，按计划执行", "value": "J"},
         {"text": "灵活应对，随机应变", "value": "P"}
     ]},
    {"id": 17, "dimension": "JP", "question": "面对截止日期：", 
     "options": [
         {"text": "提前完成，留出缓冲时间", "value": "J"},
         {"text": "在压力下工作，往往最后时刻完成", "value": "P"}
     ]},
    {"id": 18, "dimension": "JP", "question": "你的工作/学习空间通常是：", 
     "options": [
         {"text": "整齐有序，每件东西都有固定位置", "value": "J"},
         {"text": "看似杂乱，但你知道东西在哪里", "value": "P"}
     ]},
    {"id": 19, "dimension": "JP", "question": "你更喜欢：", 
     "options": [
         {"text": "有明确的规则和预期", "value": "J"},
         {"text": "保持开放和灵活的选择", "value": "P"}
     ]},
    {"id": 20, "dimension": "JP", "question": "当计划被打乱时：", 
     "options": [
         {"text": "感到不安，试图恢复计划", "value": "J"},
         {"text": "顺其自然，适应新的情况", "value": "P"}
     ]}
]

MBTI_TYPES = {
    "INTJ": {
        "name": "建筑师",
        "nickname": "独立的战略家",
        "description": "INTJ是富有想象力和战略性的思想家，对一切都有计划。他们以其独立分析能力而闻名。",
        "traits": ["战略思维", "独立自主", "意志坚定", "追求完美", "善于规划", "理性分析"],
        "strengths": ["快速掌握复杂概念", "高度的创造力和创新能力", "强大的逻辑分析能力", "出色的长期规划能力"],
        "weaknesses": ["可能显得过于冷漠或傲慢", "对他人情感不够敏感", "过于追求完美", "可能忽视实际细节"],
        "careers": ["科学家", "工程师", "战略顾问", "投资分析师", "系统架构师", "项目经理"],
        "famous": ["艾萨克·牛顿", "尼古拉·特斯拉", "埃隆·马斯克", "马克·扎克伯格"],
        "color": "#8A2BE2"
    },
    "INTP": {
        "name": "逻辑学家",
        "nickname": "创新的思考者",
        "description": "INTP是创新的发明家，对知识有着永不满足的渴望。他们以其逻辑思维和创新能力而闻名。",
        "traits": ["逻辑分析", "创新思维", "好奇心强", "灵活适应", "独立自主", "追求真理"],
        "strengths": ["出色的逻辑分析能力", "强大的创新和创造力", "快速学习新事物的能力", "高度的适应性"],
        "weaknesses": ["可能过于内向和社交困难", "对日常事务可能不够务实", "可能忽略情感表达困难", "可能过于挑剔"],
        "careers": ["程序员", "数学家", "哲学家", "研究员", "软件工程师", "数据科学家"],
        "famous": ["阿尔伯特·爱因斯坦", "查尔斯·达尔文", "比尔·盖茨", "亚伯拉罕·林肯"],
        "color": "#9370DB"
    },
    "ENTJ": {
        "name": "指挥官",
        "nickname": "大胆的领导者",
        "description": "ENTJ是大胆、富有想象力且意志坚强的领导者，总能找到或创造解决办法。他们以其领导能力和决策能力而闻名。",
        "traits": ["领导力强", "目标导向", "意志坚定", "自信果断", "战略思维", "追求效率"],
        "strengths": ["出色的领导能力", "强大的决策能力", "高效的组织能力", "出色的战略规划"],
        "weaknesses": ["可能过于强势和霸道", "对他人情感不够敏感", "可能过于追求效率而忽略人性", "可能显得傲慢"],
        "careers": ["企业高管", "企业家", "律师", "政治家", "管理顾问", "创业创始人"],
        "famous": ["史蒂夫·乔布斯", "拿破仑·波拿巴", "戈登·拉姆齐", "史蒂夫·沃兹尼亚克"],
        "color": "#9932CC"
    },
    "ENTP": {
        "name": "辩论家",
        "nickname": "聪明的创新者",
        "description": "ENTP是聪明好奇的思想家，无法抗拒智力挑战。他们以其辩论技巧和创新思维而闻名。",
        "traits": ["思维敏捷", "创新精神", "好奇心强", "适应力强", "魅力四射", "追求刺激"],
        "strengths": ["出色的辩论和说服能力", "快速的思维和创新能力", "高度的适应性和灵活性", "强大的分析能力"],
        "weaknesses": ["可能过于喜欢争论", "可能难以专注", "可能忽略细节", "可能显得不耐烦"],
        "careers": ["企业家", "律师", "发明家", "营销专家", "创意总监", "顾问"],
        "famous": ["托马斯·爱迪生", "本杰明·富兰克林", "马克·吐温", "汤姆·汉克斯"],
        "color": "#BA55D3"
    },
    "INFJ": {
        "name": "提倡者",
        "nickname": "安静的理想主义者",
        "description": "INFJ是安静而神秘的人，但非常鼓舞人心。他们以其深刻的洞察力和理想主义而闻名。",
        "traits": ["洞察力强", "理想主义", "富有同情心", "创造力强", "意志坚定", "追求意义"],
        "strengths": ["出色的洞察力和直觉", "强大的同理心和理解能力", "高度的创造力和想象力", "坚定的信念和价值观"],
        "weaknesses": ["可能过于完美主义", "可能过于敏感", "可能容易倦怠", "可能过于理想化"],
        "careers": ["心理咨询师", "作家", "人力资源", "社会工作者", "艺术家", "教师"],
        "famous": ["马丁·路德·金", "纳尔逊·曼德拉", "特蕾莎修女", "Lady Gaga"],
        "color": "#8B008B"
    },
    "INFP": {
        "name": "调停者",
        "nickname": "诗意的梦想家",
        "description": "INFP是诗意、善良的利他主义者，总是热切地为正义事业提供帮助。他们以其深刻的价值观和创造力而闻名。",
        "traits": ["理想主义", "富有创造力", "敏感", "富有同情心", "追求和谐", "追求真实"],
        "strengths": ["出色的创造力和想象力", "强大的同理心和理解能力", "高度的价值观和道德感", "出色的写作和艺术能力"],
        "weaknesses": ["可能过于理想化", "可能过于敏感", "可能难以做出决定", "可能逃避冲突"],
        "careers": ["作家", "艺术家", "心理学家", "社会工作者", "图书馆员", "音乐家"],
        "famous": ["莎士比亚", "J.R.R.托尔金", "威廉王子", "约翰尼·德普"],
        "color": "#DB7093"
    },
    "ENFJ": {
        "name": "主人公",
        "nickname": "魅力型领袖",
        "description": "ENFJ是富有魅力和鼓舞人心的领导者，能够吸引听众。他们以其领导能力和同理心而闻名。",
        "traits": ["魅力四射", "同理心强", "理想主义", "组织能力强", "追求和谐", "鼓舞人心"],
        "strengths": ["出色的领导和激励能力", "强大的同理心和理解能力", "高度的组织和协调能力", "出色的沟通能力"],
        "weaknesses": ["可能过于照顾他人而忽略自己", "可能过于理想化", "可能难以接受批评", "可能过于控制"],
        "careers": ["教师", "人力资源", "政治家", "公关专员", "销售经理", "组织发展顾问"],
        "famous": ["奥巴马", "奥普拉·温弗瑞", "詹妮弗·劳伦斯", "威尔·史密斯"],
        "color": "#C71585"
    },
    "ENFP": {
        "name": "竞选者",
        "nickname": "热情的创新者",
        "description": "ENFP是热情、有创造力和社交能力强的自由精神者。他们以其热情和创造力而闻名。",
        "traits": ["热情洋溢", "创造力强", "社交能力强", "好奇心强", "灵活适应", "追求自由"],
        "strengths": ["出色的创造力和想象力", "强大的社交和沟通能力", "高度的热情和积极性", "出色的适应能力"],
        "weaknesses": ["可能难以专注", "可能过于敏感", "可能难以处理细节", "可能容易冲动"],
        "careers": ["记者", "演员", "咨询师", "营销专家", "创意总监", "活动策划"],
        "famous": ["罗宾·威廉姆斯", "威尔·史密斯", "罗伯特·唐尼", "艾伦·德杰尼勒斯"],
        "color": "#FF69B4"
    },
    "ISTJ": {
        "name": "物流师",
        "nickname": "务实的组织者",
        "description": "ISTJ是实际和注重事实的个人，其可靠性无可置疑。他们以其责任感和可靠性而闻名。",
        "traits": ["务实", "可靠", "负责", "有条理", "注重细节", "传统"],
        "strengths": ["出色的组织和执行能力", "高度的责任感和可靠性", "强大的逻辑和分析能力", "出色的细节处理"],
        "weaknesses": ["可能过于传统和固执", "可能对变化不够适应", "可能过于注重规则", "可能难以表达情感"],
        "careers": ["会计师", "律师", "军人", "警察", "项目经理", "系统管理员"],
        "famous": ["乔治·华盛顿", "沃伦·巴菲特", "安吉拉·默克尔", "娜塔莉·波特曼"],
        "color": "#4B0082"
    },
    "ISFJ": {
        "name": "守卫者",
        "nickname": "忠诚的守护者",
        "description": "ISFJ是非常专注和温暖的保护者，时刻准备着保护所爱之人。他们以其关怀和忠诚而闻名。",
        "traits": ["关怀", "忠诚", "负责", "务实", "传统", "注重和谐"],
        "strengths": ["出色的关怀和支持能力", "高度的责任感和可靠性", "强大的观察力和细节处理", "出色的组织能力"],
        "weaknesses": ["可能过于照顾他人而忽略自己", "可能过于传统", "可能难以接受变化", "可能过于自我牺牲"],
        "careers": ["护士", "教师", "社会工作者", "行政助理", "图书管理员", "客服代表"],
        "famous": ["碧昂斯", "凯特王妃", "安妮·海瑟薇", "凯特·布兰切特"],
        "color": "#483D8B"
    },
    "ESTJ": {
        "name": "总经理",
        "nickname": "出色的管理者",
        "description": "ESTJ是出色的管理者，在管理事物或人方面无与伦比。他们以其组织能力和领导力而闻名。",
        "traits": ["组织能力强", "领导力强", "务实", "直接", "传统", "负责"],
        "strengths": ["出色的组织和管理能力", "强大的决策和领导能力", "高度的责任感和可靠性", "出色的执行能力"],
        "weaknesses": ["可能过于传统和固执", "可能过于强势", "可能对情感不够敏感", "可能过于注重规则"],
        "careers": ["企业经理", "军官", "法官", "政府官员", "银行家", "销售经理"],
        "famous": ["法官朱迪", "约翰·D·洛克菲勒", "弗兰克·辛纳屈", "艾玛·沃特森"],
        "color": "#6A5ACD"
    },
    "ESFJ": {
        "name": "执政官",
        "nickname": "体贴的社交者",
        "description": "ESFJ是非常体贴、善于社交、受欢迎的人，总是热心帮助他人。他们以其关怀和社交能力而闻名。",
        "traits": ["社交能力强", "关怀", "负责", "传统", "追求和谐", "受欢迎"],
        "strengths": ["出色的社交和沟通能力", "高度的关怀和支持能力", "强大的组织和协调能力", "出色的团队合作"],
        "weaknesses": ["可能过于在意他人看法", "可能过于传统", "可能难以接受批评", "可能过于照顾他人而忽略自己"],
        "careers": ["护士", "教师", "社会工作者", "活动策划", "销售代表", "人力资源"],
        "famous": ["泰勒·斯威夫特", "珍妮弗·洛佩兹", "休·杰克曼", "珍妮弗·安妮斯顿"],
        "color": "#7B68EE"
    },
    "ISTP": {
        "name": "鉴赏家",
        "nickname": "大胆的实验者",
        "description": "ISTP是大胆而实际的实验者，精通各种工具。他们以其动手能力和冷静分析而闻名。",
        "traits": ["务实", "冷静", "独立", "动手能力强", "灵活", "喜欢冒险"],
        "strengths": ["出色的问题解决能力", "强大的动手和实践能力", "高度的适应能力", "出色的危机处理"],
        "weaknesses": ["可能过于冷漠和内向", "可能难以表达情感", "可能过于喜欢冒险", "可能难以长期规划"],
        "careers": ["工程师", "机械师", "飞行员", "消防员", "运动员", "程序员"],
        "famous": ["迈克尔·乔丹", "克林特·伊斯特伍德", "汤姆·克鲁斯", "布鲁斯·李"],
        "color": "#8470FF"
    },
    "ISFP": {
        "name": "探险家",
        "nickname": "灵活的艺术家",
        "description": "ISFP是灵活而有魅力的艺术家，随时准备探索和体验新事物。他们以其艺术天赋和温和性格而闻名。",
        "traits": ["艺术感强", "温和", "灵活", "敏感", "追求和谐", "热爱自由"],
        "strengths": ["出色的艺术和审美能力", "高度的同理心和理解能力", "强大的适应和灵活性", "出色的动手能力"],
        "weaknesses": ["可能过于敏感", "可能难以长期规划", "可能逃避冲突", "可能过于内向"],
        "careers": ["艺术家", "音乐家", "设计师", "摄影师", "厨师", "理疗师"],
        "famous": ["迈克尔·杰克逊", "贾斯汀·汀布莱克", "拉娜·德雷", "鲍勃·迪伦"],
        "color": "#9370DB"
    },
    "ESTP": {
        "name": "企业家",
        "nickname": "精明的行动者",
        "description": "ESTP是精明、精力充沛、善于观察的人，真正享受冒险。他们以其行动力和观察力而闻名。",
        "traits": ["行动力强", "观察力强", "精力充沛", "喜欢冒险", "务实", "直接"],
        "strengths": ["出色的问题解决能力", "高度的适应和灵活性", "强大的观察和感知能力", "出色的危机处理"],
        "weaknesses": ["可能过于冲动", "可能难以长期规划", "可能过于喜欢冒险", "可能对情感不够敏感"],
        "careers": ["企业家", "销售员", "运动员", "演员", "警察", "消防员"],
        "famous": ["唐纳德·特朗普", "麦当娜", "杰克·尼科尔森", "埃迪·墨菲"],
        "color": "#A020F0"
    },
    "ESFP": {
        "name": "表演者",
        "nickname": "自发的艺人",
        "description": "ESFP是自发的、精力充沛的艺人，生活在他们周围永不乏味。他们以其热情和表演天赋而闻名。",
        "traits": ["热情", "社交能力强", "乐观", "灵活", "喜欢娱乐", "追求自由"],
        "strengths": ["出色的社交和表演能力", "高度的热情和积极性", "强大的适应和灵活性", "出色的危机处理"],
        "weaknesses": ["可能过于冲动", "可能难以长期规划", "可能过于敏感", "可能容易分心"],
        "careers": ["演员", "音乐家", "活动策划", "销售代表", "旅游顾问", "健身教练"],
        "famous": ["玛丽莲·梦露", "埃尔维斯·普雷斯利", "威尔·法瑞尔", "亚当·桑德勒"],
        "color": "#DA70D6"
    }
}

class PurpleGradientWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
    
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        gradient = QLinearGradient(0, 0, self.width(), self.height())
        gradient.setColorAt(0, QColor("#1a0a2e"))
        gradient.setColorAt(0.5, QColor("#2d1b4e"))
        gradient.setColorAt(1, QColor("#1a0a2e"))
        
        painter.fillRect(self.rect(), gradient)
        
        for i in range(20):
            import random
            x = random.randint(0, self.width())
            y = random.randint(0, self.height())
            size = random.randint(50, 200)
            opacity = random.uniform(0.02, 0.08)
            
            color = QColor("#9d4edd")
            color.setAlphaF(opacity)
            
            painter.setBrush(QBrush(color))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawEllipse(x - size//2, y - size//2, size, size)

class AnimatedButton(QPushButton):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self._opacity = 1.0
        self.setStyleSheet("""
            QPushButton {
                background-color: #9d4edd;
                color: white;
                border: none;
                border-radius: 25px;
                font-size: 16px;
                font-weight: bold;
                padding: 15px 40px;
            }
            QPushButton:hover {
                background-color: #7b2cbf;
            }
            QPushButton:pressed {
                background-color: #5c1a9e;
            }
        """)

class OptionButton(QPushButton):
    def __init__(self, text, value, parent=None):
        super().__init__(text, parent)
        self.value = value
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self._is_selected = False
        self.setCheckable(True)
        self.setStyleSheet("""
            QPushButton {
                background-color: rgba(157, 78, 221, 0.2);
                color: #e0aaff;
                border: 2px solid #9d4edd;
                border-radius: 15px;
                font-size: 15px;
                padding: 20px 30px;
                text-align: left;
            }
            QPushButton:hover {
                background-color: rgba(157, 78, 221, 0.4);
                border-color: #c77dff;
            }
            QPushButton:checked {
                background-color: rgba(157, 78, 221, 0.6);
                border-color: #e0aaff;
                color: white;
            }
        """)

class ProgressBar(QWidget):
    def __init__(self, total, parent=None):
        super().__init__(parent)
        self.total = total
        self.current = 0
        self.setFixedHeight(8)
        
    def setValue(self, value):
        self.current = value
        self.update()
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        bg_color = QColor("#2d1b4e")
        painter.setBrush(QBrush(bg_color))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRoundedRect(0, 0, self.width(), self.height(), 4, 4)
        
        if self.total > 0:
            progress = self.current / self.total
            progress_width = int(self.width() * progress)
            
            gradient = QLinearGradient(0, 0, progress_width, 0)
            gradient.setColorAt(0, QColor("#9d4edd"))
            gradient.setColorAt(1, QColor("#c77dff"))
            
            painter.setBrush(QBrush(gradient))
            painter.drawRoundedRect(0, 0, progress_width, self.height(), 4, 4)

class MBTITestApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MBTI 性格测试")
        self.setFixedSize(900, 700)
        
        self.scores = {"E": 0, "I": 0, "S": 0, "N": 0, 
                       "T": 0, "F": 0, "J": 0, "P": 0}
        self.current_question = 0
        
        self.central_widget = PurpleGradientWidget(self)
        self.setCentralWidget(self.central_widget)
        
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(40, 40, 40, 40)
        
        self.stack_widget = QWidget()
        self.stack_widget.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.stack_layout = QVBoxLayout(self.stack_widget)
        self.stack_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.addWidget(self.stack_widget)
        
        self.show_welcome_page()
        
    def show_welcome_page(self):
        self.clear_layout(self.stack_layout)
        
        welcome_container = QWidget()
        welcome_container.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        welcome_layout = QVBoxLayout(welcome_container)
        welcome_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        welcome_layout.setSpacing(30)
        
        title_label = QLabel("✨ MBTI 性格测试 ✨")
        title_label.setStyleSheet("""
            color: #e0aaff;
            font-size: 42px;
            font-weight: bold;
            background: transparent;
        """)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        welcome_layout.addWidget(title_label)
        
        subtitle_label = QLabel("探索你的性格类型，发现真正的自己")
        subtitle_label.setStyleSheet("""
            color: #c77dff;
            font-size: 18px;
            background: transparent;
        """)
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        welcome_layout.addWidget(subtitle_label)
        
        desc_label = QLabel("通过20个精心设计的问题，\n揭示你的16种人格类型之一")
        desc_label.setStyleSheet("""
            color: #9d4edd;
            font-size: 16px;
            background: transparent;
        """)
        desc_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        desc_label.setWordWrap(True)
        welcome_layout.addWidget(desc_label)
        
        welcome_layout.addSpacing(40)
        
        start_btn = AnimatedButton("开始测试 →")
        start_btn.clicked.connect(self.start_test)
        start_btn.setFixedSize(200, 60)
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        btn_layout.addWidget(start_btn)
        btn_layout.addStretch()
        welcome_layout.addLayout(btn_layout)
        
        tips_label = QLabel("⏱ 预计用时：约5分钟")
        tips_label.setStyleSheet("""
            color: #7b2cbf;
            font-size: 14px;
            background: transparent;
        """)
        tips_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        welcome_layout.addWidget(tips_label)
        
        self.stack_layout.addWidget(welcome_container)
        
    def start_test(self):
        self.scores = {"E": 0, "I": 0, "S": 0, "N": 0, 
                       "T": 0, "F": 0, "J": 0, "P": 0}
        self.current_question = 0
        self.show_question()
        
    def show_question(self):
        self.clear_layout(self.stack_layout)
        
        question = MBTI_QUESTIONS[self.current_question]
        
        question_container = QWidget()
        question_container.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        question_layout = QVBoxLayout(question_container)
        question_layout.setSpacing(30)
        
        progress_layout = QHBoxLayout()
        progress_label = QLabel(f"问题 {self.current_question + 1} / 20")
        progress_label.setStyleSheet("""
            color: #e0aaff;
            font-size: 16px;
            font-weight: bold;
            background: transparent;
        """)
        progress_layout.addWidget(progress_label)
        progress_layout.addStretch()
        
        progress_bar = ProgressBar(20)
        progress_bar.setValue(self.current_question + 1)
        progress_layout.addWidget(progress_bar)
        
        question_layout.addLayout(progress_layout)
        
        question_layout.addSpacing(20)
        
        question_label = QLabel(question["question"])
        question_label.setStyleSheet("""
            color: white;
            font-size: 24px;
            font-weight: bold;
            background: transparent;
        """)
        question_label.setWordWrap(True)
        question_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        question_layout.addWidget(question_label)
        
        question_layout.addSpacing(40)
        
        options_group = QButtonGroup(self)
        options_group.setExclusive(True)
        
        for i, option in enumerate(question["options"]):
            option_btn = OptionButton(option["text"], option["value"])
            option_btn.clicked.connect(lambda checked, v=option["value"]: self.on_option_selected(v))
            options_group.addButton(option_btn)
            
            question_layout.addWidget(option_btn)
            question_layout.addSpacing(15)
        
        question_layout.addStretch()
        
        self.stack_layout.addWidget(question_container)
        
    def on_option_selected(self, value):
        self.scores[value] += 1
        
        if self.current_question < len(MBTI_QUESTIONS) - 1:
            self.current_question += 1
            self.show_question()
        else:
            self.show_result()
            
    def show_result(self):
        self.clear_layout(self.stack_layout)
        
        mbti_type = self.calculate_mbti()
        type_info = MBTI_TYPES.get(mbti_type, MBTI_TYPES["INTJ"])
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        scroll.setStyleSheet("""
            QScrollArea {
                background: transparent;
                border: none;
            }
            QScrollBar:vertical {
                background: rgba(157, 78, 221, 0.2);
                width: 8px;
                border-radius: 4px;
            }
            QScrollBar::handle:vertical {
                background: #9d4edd;
                border-radius: 4px;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        
        result_container = QWidget()
        result_container.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        result_layout = QVBoxLayout(result_container)
        result_layout.setSpacing(20)
        result_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        congrats_label = QLabel("🎉 测试完成！")
        congrats_label.setStyleSheet("""
            color: #e0aaff;
            font-size: 28px;
            font-weight: bold;
            background: transparent;
        """)
        congrats_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        result_layout.addWidget(congrats_label)
        
        result_layout.addSpacing(20)
        
        type_box = QFrame()
        type_box.setStyleSheet(f"""
            QFrame {{
                background-color: rgba(157, 78, 221, 0.3);
                border: 3px solid {type_info['color']};
                border-radius: 20px;
            }}
        """)
        type_layout = QVBoxLayout(type_box)
        type_layout.setSpacing(15)
        type_layout.setContentsMargins(30, 30, 30, 30)
        
        mbti_label = QLabel(mbti_type)
        mbti_label.setStyleSheet(f"""
            color: {type_info['color']};
            font-size: 56px;
            font-weight: bold;
            background: transparent;
        """)
        mbti_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        type_layout.addWidget(mbti_label)
        
        name_label = QLabel(f"{type_info['name']} - {type_info['nickname']}")
        name_label.setStyleSheet("""
            color: #e0aaff;
            font-size: 22px;
            font-weight: bold;
            background: transparent;
        """)
        name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        type_layout.addWidget(name_label)
        
        result_layout.addWidget(type_box)
        
        result_layout.addSpacing(20)
        
        desc_frame = QFrame()
        desc_frame.setStyleSheet("""
            QFrame {
                background-color: rgba(157, 78, 221, 0.15);
                border-radius: 15px;
            }
        """)
        desc_layout = QVBoxLayout(desc_frame)
        desc_layout.setContentsMargins(25, 20, 25, 20)
        
        desc_title = QLabel("📝 性格描述")
        desc_title.setStyleSheet("""
            color: #c77dff;
            font-size: 18px;
            font-weight: bold;
            background: transparent;
        """)
        desc_layout.addWidget(desc_title)
        
        desc_label = QLabel(type_info["description"])
        desc_label.setStyleSheet("""
            color: #e0aaff;
            font-size: 15px;
            background: transparent;
            line-height: 1.6;
        """)
        desc_label.setWordWrap(True)
        desc_layout.addWidget(desc_label)
        
        result_layout.addWidget(desc_frame)
        
        result_layout.addSpacing(15)
        
        traits_frame = QFrame()
        traits_frame.setStyleSheet("""
            QFrame {
                background-color: rgba(157, 78, 221, 0.15);
                border-radius: 15px;
            }
        """)
        traits_layout = QVBoxLayout(traits_frame)
        traits_layout.setContentsMargins(25, 20, 25, 20)
        
        traits_title = QLabel("⭐ 核心特质")
        traits_title.setStyleSheet("""
            color: #c77dff;
            font-size: 18px;
            font-weight: bold;
            background: transparent;
        """)
        traits_layout.addWidget(traits_title)
        
        traits_text = " • " + "  • ".join(type_info["traits"])
        traits_label = QLabel(traits_text)
        traits_label.setStyleSheet("""
            color: #e0aaff;
            font-size: 15px;
            background: transparent;
        """)
        traits_layout.addWidget(traits_label)
        
        result_layout.addWidget(traits_frame)
        
        result_layout.addSpacing(15)
        
        strengths_frame = QFrame()
        strengths_frame.setStyleSheet("""
            QFrame {
                background-color: rgba(157, 78, 221, 0.15);
                border-radius: 15px;
            }
        """)
        strengths_layout = QVBoxLayout(strengths_frame)
        strengths_layout.setContentsMargins(25, 20, 25, 20)
        
        strengths_title = QLabel("💪 优势")
        strengths_title.setStyleSheet("""
            color: #c77dff;
            font-size: 18px;
            font-weight: bold;
            background: transparent;
        """)
        strengths_layout.addWidget(strengths_title)
        
        strengths_text = "\n".join([f"• {s}" for s in type_info["strengths"]])
        strengths_label = QLabel(strengths_text)
        strengths_label.setStyleSheet("""
            color: #e0aaff;
            font-size: 15px;
            background: transparent;
        """)
        strengths_layout.addWidget(strengths_label)
        
        result_layout.addWidget(strengths_frame)
        
        result_layout.addSpacing(15)
        
        careers_frame = QFrame()
        careers_frame.setStyleSheet("""
            QFrame {
                background-color: rgba(157, 78, 221, 0.15);
                border-radius: 15px;
            }
        """)
        careers_layout = QVBoxLayout(careers_frame)
        careers_layout.setContentsMargins(25, 20, 25, 20)
        
        careers_title = QLabel("💼 适合职业")
        careers_title.setStyleSheet("""
            color: #c77dff;
            font-size: 18px;
            font-weight: bold;
            background: transparent;
        """)
        careers_layout.addWidget(careers_title)
        
        careers_text = "、".join(type_info["careers"])
        careers_label = QLabel(careers_text)
        careers_label.setStyleSheet("""
            color: #e0aaff;
            font-size: 15px;
            background: transparent;
        """)
        careers_label.setWordWrap(True)
        careers_layout.addWidget(careers_label)
        
        result_layout.addWidget(careers_frame)
        
        result_layout.addSpacing(15)
        
        famous_frame = QFrame()
        famous_frame.setStyleSheet("""
            QFrame {
                background-color: rgba(157, 78, 221, 0.15);
                border-radius: 15px;
            }
        """)
        famous_layout = QVBoxLayout(famous_frame)
        famous_layout.setContentsMargins(25, 20, 25, 20)
        
        famous_title = QLabel("🌟 同类型名人")
        famous_title.setStyleSheet("""
            color: #c77dff;
            font-size: 18px;
            font-weight: bold;
            background: transparent;
        """)
        famous_layout.addWidget(famous_title)
        
        famous_text = "、".join(type_info["famous"])
        famous_label = QLabel(famous_text)
        famous_label.setStyleSheet("""
            color: #e0aaff;
            font-size: 15px;
            background: transparent;
        """)
        famous_layout.addWidget(famous_label)
        
        result_layout.addWidget(famous_frame)
        
        result_layout.addSpacing(30)
        
        restart_btn = AnimatedButton("🔄 重新测试")
        restart_btn.clicked.connect(self.show_welcome_page)
        restart_btn.setFixedSize(200, 50)
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        btn_layout.addWidget(restart_btn)
        btn_layout.addStretch()
        result_layout.addLayout(btn_layout)
        
        result_layout.addSpacing(20)
        
        scroll.setWidget(result_container)
        self.stack_layout.addWidget(scroll)
        
    def calculate_mbti(self):
        mbti = ""
        
        mbti += "E" if self.scores["E"] >= self.scores["I"] else "I"
        mbti += "S" if self.scores["S"] >= self.scores["N"] else "N"
        mbti += "T" if self.scores["T"] >= self.scores["F"] else "F"
        mbti += "J" if self.scores["J"] >= self.scores["P"] else "P"
        
        return mbti
        
    def clear_layout(self, layout):
        while layout.count():
            child = layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
            elif child.layout():
                self.clear_layout(child.layout())
                child.layout().deleteLater()
            elif child.spacerItem():
                pass

def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Window, QColor("#1a0a2e"))
    palette.setColor(QPalette.ColorRole.WindowText, QColor("#e0aaff"))
    palette.setColor(QPalette.ColorRole.Base, QColor("#2d1b4e"))
    palette.setColor(QPalette.ColorRole.Text, QColor("#e0aaff"))
    palette.setColor(QPalette.ColorRole.Button, QColor("#9d4edd"))
    palette.setColor(QPalette.ColorRole.ButtonText, QColor("white"))
    app.setPalette(palette)
    
    window = MBTITestApp()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
