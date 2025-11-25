import pygame
import sys
import os

rootdir = os.path.split(os.path.abspath(__file__))[0]

# 初始化pygame
pygame.init()

# 屏幕设置
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("三国霸业 - 武将显示系统")

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GRAY = (200, 200, 200)

def get_mac_chinese_font(size):
    """获取macOS系统中的中文字体，优先使用苹方字体"""
    # # macOS系统特有的中文字体列表
    # font_names = [
    #     "PingFang SC",    # 苹方简体
    #     "Heiti TC",       # 黑体
    #     "Microsoft YaHei",# 微软雅黑
    #     "SimHei",         # 黑体
    #     "STHeiti"         # 华文黑体
    # ]
    
    # # 尝试通过字体名称加载
    # for font_name in font_names:
    #     try:
    #         font = pygame.font.SysFont(font_name, size)
    #         # 测试中文字符显示
    #         test_surface = font.render("测试中文", True, BLACK)
    #         if test_surface.get_width() > 10:  # 确保渲染成功
    #             return font
    #     except:
    #         continue
    
    # 尝试直接加载苹方字体文件（macOS特有的路径）
   
         # 字体路径
    pingfang_paths = [
       os.path.join(rootdir.replace('worldwar', 'base'), 'resources/fonts/simkai.ttf')
    ]
    
    
    for path in pingfang_paths:
        expanded_path = os.path.expanduser(path)  # 处理~符号
        if os.path.exists(expanded_path):
            try:
                return pygame.font.Font(expanded_path, size)
            except:
                continue
    
    # 如果所有尝试都失败，使用默认字体并警告
    print("警告：未能找到合适的中文字体，可能无法正常显示中文")
    return pygame.font.Font(None, size)

class Hero:
    """武将类，存储武将属性和状态"""
    def __init__(self, name, force, intelligence, politics, charm, troops, loyalty, title):
        self.name = name  # 姓名
        self.force = force  # 武力
        self.intelligence = intelligence  # 智力
        self.politics = politics  # 政治
        self.charm = charm  # 魅力
        self.troops = troops  # 兵力
        self.loyalty = loyalty  # 忠诚度
        self.title = title  # 官职
        self.status = "normal"  # 状态：normal, wounded, poisoned, confused
        self.weapon = None  # 武器
        self.armor = None  # 防具
        self.skill = []  # 技能列表
    
    def add_skill(self, skill_name):
        """添加技能"""
        self.skill.append(skill_name)
        
    def change_status(self, status):
        """改变状态"""
        self.status = status

class HeroDisplay:
    """武将显示类，负责绘制武将信息界面"""
    def __init__(self):
        self.box_width = 300
        self.box_height = 450
        self.box_x = (SCREEN_WIDTH - self.box_width) // 2
        self.box_y = (SCREEN_HEIGHT - self.box_height) // 2
        
    def draw_attribute_bar(self, x, y, width, height, value, max_value, color, label, font):
        """绘制属性条"""
        # 绘制背景
        pygame.draw.rect(screen, GRAY, (x, y, width, height))
        # 绘制属性值
        bar_width = int(width * (value / max_value))
        pygame.draw.rect(screen, color, (x, y, bar_width, height))
        # 绘制标签和数值
        text = font.render(f"{label}: {value}", True, BLACK)
        screen.blit(text, (x + width + 10, y))
        
    def draw_hero_info(self, hero, font_large, font_medium, font_small):
        """绘制武将信息"""
        # 绘制背景框
        pygame.draw.rect(screen, WHITE, 
                         (self.box_x, self.box_y, self.box_width, self.box_height), 
                         border_radius=10)
        pygame.draw.rect(screen, BLACK, 
                         (self.box_x, self.box_y, self.box_width, self.box_height), 
                         2, border_radius=10)
        
        # 绘制姓名和官职
        name_text = font_large.render(hero.name, True, BLACK)
        title_text = font_medium.render(hero.title, True, BLUE)
        screen.blit(name_text, (self.box_x + 30, self.box_y + 20))
        screen.blit(title_text, (self.box_x + 30, self.box_y + 60))
        
        # 绘制属性
        y_offset = 100
        attr_height = 25
        
        # 武力
        self.draw_attribute_bar(self.box_x + 30, self.box_y + y_offset, 
                               200, attr_height, hero.force, 100, RED, "武力", font_medium)
        y_offset += 35
        
        # 智力
        self.draw_attribute_bar(self.box_x + 30, self.box_y + y_offset, 
                               200, attr_height, hero.intelligence, 100, BLUE, "智力", font_medium)
        y_offset += 35
        
        # 政治
        self.draw_attribute_bar(self.box_x + 30, self.box_y + y_offset, 
                               200, attr_height, hero.politics, 100, GREEN, "政治", font_medium)
        y_offset += 35
        
        # 魅力
        self.draw_attribute_bar(self.box_x + 30, self.box_y + y_offset, 
                               200, attr_height, hero.charm, 100, YELLOW, "魅力", font_medium)
        y_offset += 35
        
        # 兵力
        self.draw_attribute_bar(self.box_x + 30, self.box_y + y_offset, 
                               200, attr_height, hero.troops, 10000, BLACK, "兵力", font_medium)
        y_offset += 35
        
        # 忠诚度
        self.draw_attribute_bar(self.box_x + 30, self.box_y + y_offset, 
                               200, attr_height, hero.loyalty, 100, GREEN, "忠诚", font_medium)
        y_offset += 45
        
        # 绘制状态
        status_text = font_medium.render(f"状态: {self.get_status_text(hero.status)}", True, BLACK)
        screen.blit(status_text, (self.box_x + 30, self.box_y + y_offset))
        y_offset += 30
        
        # 绘制技能
        skill_title = font_medium.render("技能:", True, BLACK)
        screen.blit(skill_title, (self.box_x + 30, self.box_y + y_offset))
        y_offset += 25
        
        for skill in hero.skill[:3]:  # 只显示前3个技能
            skill_text = font_small.render(f"- {skill}", True, BLACK)
            screen.blit(skill_text, (self.box_x + 50, self.box_y + y_offset))
            y_offset += 20
    
    def get_status_text(self, status):
        """将状态转换为中文显示"""
        status_map = {
            "normal": "正常",
            "wounded": "受伤",
            "poisoned": "中毒",
            "confused": "混乱"
        }
        return status_map.get(status, "未知")

def main():
    # 创建字体（使用macOS专用的中文字体加载函数）
    font_large = get_mac_chinese_font(30)
    font_medium = get_mac_chinese_font(20)
    font_small = get_mac_chinese_font(16)
    
    # 创建一个武将实例
    zhuge_liang = Hero(
        name="诸葛亮",
        force=53,
        intelligence=100,
        politics=95,
        charm=92,
        troops=5000,
        loyalty=100,
        title="丞相"
    )
    
    # 添加技能
    zhuge_liang.add_skill("火计")
    zhuge_liang.add_skill("空城计")
    zhuge_liang.add_skill("锦囊妙计")
    zhuge_liang.add_skill("八卦阵")
    
    # 创建显示类
    hero_display = HeroDisplay()
    
    # 游戏主循环
    clock = pygame.time.Clock()
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # 鼠标点击切换状态
            elif event.type == pygame.MOUSEBUTTONDOWN:
                status_list = ["normal", "wounded", "poisoned", "confused"]
                current_idx = status_list.index(zhuge_liang.status)
                new_idx = (current_idx + 1) % len(status_list)
                zhuge_liang.change_status(status_list[new_idx])
        
        # 填充背景
        screen.fill((240, 240, 240))
        
        # 绘制武将信息
        hero_display.draw_hero_info(zhuge_liang, font_large, font_medium, font_small)
        
        # 绘制操作提示
        hint = font_small.render("点击窗口切换武将状态", True, BLACK)
        screen.blit(hint, (SCREEN_WIDTH - 200, SCREEN_HEIGHT - 30))
        
        # 更新屏幕
        pygame.display.flip()
        clock.tick(30)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
