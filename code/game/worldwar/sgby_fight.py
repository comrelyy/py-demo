import pygame
import sys
import os
import random

rootdir = os.path.split(os.path.abspath(__file__))[0]

# 初始化pygame
pygame.init()

# 屏幕设置 - 采用类似掌机的分辨率比例
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("三国霸业 - 战斗画面")

# 颜色定义 - 采用游戏风格的鲜明色调
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 0, 0)
GREEN = (0, 180, 0)
BLUE = (0, 0, 180)
YELLOW = (200, 200, 0)
BROWN = (120, 60, 0)
GRAY = (100, 100, 100)
LIGHT_GRAY = (180, 180, 180)

# 加载中文字体 - 适配步步高风格的简洁字体
def get_game_font(size):
    """获取符合游戏风格的中文字体"""
    # 优先使用像素风格字体或系统中文字体
    font_paths = [
        os.path.join(rootdir.replace('worldwar', 'base'), 'resources/fonts/simkai.ttf'),
    ]
    
    for path in font_paths:
        if os.path.exists(path):
            try:
                return pygame.font.Font(path, size)
            except:
                continue
    
    # 尝试系统字体
    font_names = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC", "Microsoft YaHei"]
    for name in font_names:
        try:
            font = pygame.font.SysFont(name, size)
            if font.render("测试", True, WHITE).get_width() > 10:
                return font
        except:
            continue
            
    return pygame.font.Font(None, size)

# 创建字体
font_large = get_game_font(20)
font_medium = get_game_font(16)
font_small = get_game_font(14)

class PixelHero:
    """像素风格的武将类"""
    def __init__(self, name, force, intel, troops, side, x, y):
        self.name = name
        self.force = force
        self.intel = intel
        self.max_troops = troops
        self.current_troops = troops
        self.side = side  # "player" 或 "enemy"
        self.x = x
        self.y = y
        self.status = "normal"  # normal, wounded, poisoned, confused
        self.skills = []
        self.selected = False
        self.acted = False
        
        # 生成像素化武将形象
        self.sprite = self.create_pixel_sprite()
        
    def create_pixel_sprite(self):
        """创建像素风格的武将形象"""
        # 创建一个32x32的像素精灵
        sprite = pygame.Surface((32, 32), pygame.SRCALPHA)
        
        # 根据阵营设置基础颜色
        if self.side == "player":
            color = BLUE
        else:
            color = RED
            
        # 绘制像素风格的武将形象（简化的Q版人物）
        # 头部
        pygame.draw.rect(sprite, (255, 200, 150), (8, 4, 16, 16))  # 肤色
        pygame.draw.rect(sprite, BLACK, (8, 4, 16, 16), 1)  # 轮廓
        
        # 身体
        pygame.draw.rect(sprite, color, (10, 20, 12, 10))  # 身体
        pygame.draw.rect(sprite, BLACK, (10, 20, 12, 10), 1)  # 轮廓
        
        # 眼睛
        eye_x = 12 if self.side == "player" else 20
        pygame.draw.rect(sprite, BLACK, (eye_x, 10, 3, 3))
        pygame.draw.rect(sprite, BLACK, (20 if self.side == "player" else 12, 10, 3, 3))
        
        return sprite
        
    def take_damage(self, damage):
        """承受伤害"""
        self.current_troops = max(0, self.current_troops - damage)
        if self.current_troops < self.max_troops * 0.3:
            self.status = "wounded"
        return self.current_troops <= 0
        
    def heal(self, amount):
        """恢复兵力"""
        self.current_troops = min(self.max_troops, self.current_troops + amount)
        if self.current_troops > self.max_troops * 0.5:
            self.status = "normal"

class BattleField:
    """战斗场景类"""
    def __init__(self):
        self.grid_size = 48  # 网格大小，适合像素风格
        self.terrain = self.generate_terrain()
        self.heroes = self.create_heroes()
        self.selected_hero = None
        self.turn = "player"
        self.message_log = []
        
    def generate_terrain(self):
        """生成像素风格的地形"""
        terrain = []
        width = SCREEN_WIDTH // self.grid_size
        height = SCREEN_HEIGHT // self.grid_size
        
        for y in range(height):
            row = []
            for x in range(width):
                # 简单的地形分布
                r = random.random()
                if r < 0.1:
                    row.append("mountain")  # 山地
                elif r < 0.25:
                    row.append("forest")    # 森林
                elif r < 0.3:
                    row.append("river")     # 河流
                else:
                    row.append("plain")     # 平原
            terrain.append(row)
        return terrain
        
    def create_heroes(self):
        """创建双方武将"""
        heroes = [
            # 玩家方
            PixelHero("刘备", 75, 80, 5000, "player", 150, 300),
            PixelHero("关羽", 97, 70, 6000, "player", 200, 350),
            PixelHero("张飞", 98, 60, 6500, "player", 100, 350),
            
            # 敌方
            PixelHero("曹操", 80, 95, 5500, "enemy", 600, 250),
            PixelHero("夏侯惇", 92, 65, 5000, "enemy", 550, 300),
            PixelHero("夏侯渊", 90, 70, 4500, "enemy", 650, 300)
        ]
        
        # 为武将添加技能
        heroes[0].skills = ["仁义", "鼓舞"]
        heroes[1].skills = ["偃月斩", "忠义"]
        heroes[2].skills = ["咆哮", "破胆"]
        heroes[3].skills = ["奸雄", "号令"]
        heroes[4].skills = ["刚烈", "奋迅"]
        heroes[5].skills = ["急射", "突袭"]
        
        return heroes
        
    def draw_terrain(self):
        """绘制像素风格的地形"""
        for y, row in enumerate(self.terrain):
            for x, terrain_type in enumerate(row):
                rect = pygame.Rect(
                    x * self.grid_size, 
                    y * self.grid_size,
                    self.grid_size,
                    self.grid_size
                )
                
                # 绘制地形底色
                if terrain_type == "plain":
                    pygame.draw.rect(screen, (100, 180, 100), rect)  # 平原-绿色
                elif terrain_type == "forest":
                    pygame.draw.rect(screen, (0, 120, 0), rect)      # 森林-深绿
                elif terrain_type == "mountain":
                    pygame.draw.rect(screen, GRAY, rect)             # 山地-灰色
                elif terrain_type == "river":
                    pygame.draw.rect(screen, (0, 100, 200), rect)    # 河流-蓝色
                    
                # 绘制网格线（像素风格的明显网格）
                pygame.draw.rect(screen, BLACK, rect, 1)
                
                # 地形细节（简单的像素装饰）
                if terrain_type == "forest" and (x + y) % 3 == 0:
                    pygame.draw.rect(screen, (0, 80, 0), 
                                    (x*self.grid_size + 10, y*self.grid_size + 10, 5, 15))
                elif terrain_type == "mountain" and (x + y) % 2 == 0:
                    pygame.draw.rect(screen, (80, 80, 80), 
                                    (x*self.grid_size + 5, y*self.grid_size + 5, 8, 8))
                elif terrain_type == "river" and (x + y) % 4 == 0:
                    pygame.draw.rect(screen, (0, 150, 255), 
                                    (x*self.grid_size + 8, y*self.grid_size + 8, 4, 4))
        
    def draw_heroes(self):
        """绘制所有武将"""
        for hero in self.heroes:
            self.draw_hero(hero)
            
    def draw_hero(self, hero):
        """绘制单个武将"""
        # 绘制武将位置
        screen.blit(hero.sprite, (hero.x - 16, hero.y - 16))
        
        # 选中效果（像素风格的高亮框）
        if hero.selected:
            pygame.draw.rect(screen, YELLOW, 
                           (hero.x - 20, hero.y - 20, 40, 40), 2)
        
        # 已行动状态（半透明覆盖）
        if hero.acted:
            s = pygame.Surface((32, 32), pygame.SRCALPHA)
            s.fill((100, 100, 100, 100))
            screen.blit(s, (hero.x - 16, hero.y - 16))
        
        # 绘制姓名
        name_surf = font_medium.render(hero.name, True, WHITE)
        screen.blit(name_surf, (hero.x - name_surf.get_width()//2, hero.y - 25))
        
        # 绘制兵力条（像素风格的简单条形）
        self.draw_troop_bar(hero)
        
        # 绘制状态图标
        self.draw_status(hero)
            
    def draw_troop_bar(self, hero):
        """绘制兵力条"""
        # 兵力条背景
        pygame.draw.rect(screen, GRAY, (hero.x - 30, hero.y + 18, 60, 8))
        # 兵力条前景
        ratio = hero.current_troops / hero.max_troops
        color = GREEN if ratio > 0.5 else YELLOW if ratio > 0.2 else RED
        pygame.draw.rect(screen, color, (hero.x - 30, hero.y + 18, int(60 * ratio), 8))
        # 兵力数值
        troop_text = font_small.render(f"{hero.current_troops}", True, WHITE)
        screen.blit(troop_text, (hero.x - troop_text.get_width()//2, hero.y + 30))
    
    def draw_status(self, hero):
        """绘制状态图标（像素风格）"""
        if hero.status == "normal":
            return
            
        # 状态图标位置（武将头顶右侧）
        x, y = hero.x + 15, hero.y - 20
        
        if hero.status == "wounded":
            # 受伤图标（红色十字）
            pygame.draw.rect(screen, RED, (x, y, 10, 10))
            pygame.draw.line(screen, WHITE, (x+2, y+5), (x+8, y+5), 2)
            pygame.draw.line(screen, WHITE, (x+5, y+2), (x+5, y+8), 2)
        elif hero.status == "poisoned":
            # 中毒图标（绿色骷髅）
            pygame.draw.rect(screen, GREEN, (x, y, 10, 10))
            pygame.draw.line(screen, BLACK, (x+2, y+3), (x+8, y+3), 1)
            pygame.draw.line(screen, BLACK, (x+3, y+6), (x+7, y+6), 1)
    
    def draw_interface(self):
        """绘制游戏界面元素"""
        # 绘制底部信息栏
        pygame.draw.rect(screen, (40, 40, 40), (0, SCREEN_HEIGHT - 100, SCREEN_WIDTH, 100))
        pygame.draw.line(screen, WHITE, (0, SCREEN_HEIGHT - 100), (SCREEN_WIDTH, SCREEN_HEIGHT - 100), 2)
        
        # 绘制回合信息
        turn_text = f"{'我方回合' if self.turn == 'player' else '敌方回合'}"
        turn_surf = font_large.render(turn_text, True, BLUE if self.turn == 'player' else RED)
        screen.blit(turn_surf, (20, SCREEN_HEIGHT - 90))
        
        # 绘制操作提示
        help_text = "选择武将: 鼠标左键  结束回合: 空格"
        help_surf = font_small.render(help_text, True, LIGHT_GRAY)
        screen.blit(help_surf, (20, SCREEN_HEIGHT - 60))
        
        # 绘制消息日志
        self.draw_log()
        
        # 绘制选中武将的信息
        if self.selected_hero:
            self.draw_hero_info()
    
    def draw_log(self):
        """绘制消息日志"""
        log_y = SCREEN_HEIGHT - 90
        log_x = SCREEN_WIDTH - 300
        
        # 日志标题
        log_title = font_medium.render("战报", True, WHITE)
        screen.blit(log_title, (log_x, log_y))
        log_y += 20
        
        # 显示最近3条消息
        for msg in self.message_log[-3:]:
            msg_surf = font_small.render(msg, True, LIGHT_GRAY)
            screen.blit(msg_surf, (log_x, log_y))
            log_y += 20
    
    def draw_hero_info(self):
        """绘制选中武将的详细信息"""
        hero = self.selected_hero
        x, y = 200, SCREEN_HEIGHT - 90
        
        # 绘制属性标签
        attr_text = f"武力: {hero.force}  智力: {hero.intel}"
        attr_surf = font_medium.render(attr_text, True, WHITE)
        screen.blit(attr_surf, (x, y))
        
        # 绘制技能
        y += 25
        skill_text = f"技能: {', '.join(hero.skills[:2])}"
        skill_surf = font_medium.render(skill_text, True, YELLOW)
        screen.blit(skill_surf, (x, y))
        
        # 绘制行动菜单（仅玩家方）
        if hero.side == "player" and self.turn == "player":
            self.draw_action_menu(hero.x, hero.y)
    
    def draw_action_menu(self, x, y):
        """绘制行动菜单"""
        # 菜单位置调整
        menu_x = x + 40 if x + 200 < SCREEN_WIDTH else x - 160
        menu_y = y - 60 if y > 100 else y + 40
        
        # 菜单背景
        pygame.draw.rect(screen, (60, 60, 60), (menu_x, menu_y, 120, 80))
        pygame.draw.rect(screen, WHITE, (menu_x, menu_y, 120, 80), 2)
        
        # 菜单项
        actions = ["攻击", "技能", "移动", "待命"]
        for i, action in enumerate(actions):
            action_surf = font_medium.render(action, True, WHITE)
            screen.blit(action_surf, (menu_x + 10, menu_y + 10 + i * 20))
            
            # 分隔线
            if i < 3:
                pygame.draw.line(screen, GRAY, 
                                (menu_x + 5, menu_y + 25 + i * 20),
                                (menu_x + 115, menu_y + 25 + i * 20), 1)
    
    def handle_click(self, pos):
        """处理鼠标点击"""
        if self.turn != "player":
            return
            
        x, y = pos
        # 检查是否点击了武将
        for hero in self.heroes:
            if hero.side == "player" and not hero.acted:
                # 简单的碰撞检测
                if (hero.x - 16 < x < hero.x + 16 and 
                    hero.y - 16 < y < hero.y + 16):
                    
                    # 取消之前选中的武将
                    if self.selected_hero:
                        self.selected_hero.selected = False
                    # 选中当前武将
                    hero.selected = True
                    self.selected_hero = hero
                    return
        
        # 点击空白处取消选中
        if self.selected_hero:
            self.selected_hero.selected = False
            self.selected_hero = None
    
    def end_turn(self):
        """结束当前回合"""
        if self.turn == "player":
            # 标记所有玩家武将为已行动
            for hero in self.heroes:
                if hero.side == "player":
                    hero.acted = True
            self.turn = "enemy"
            self.message_log.append("我方回合结束")
            # 敌方行动
            self.enemy_turn()
        else:
            # 重置敌方行动状态
            for hero in self.heroes:
                if hero.side == "enemy":
                    hero.acted = True
            self.turn = "player"
            self.message_log.append("敌方回合结束")
            # 重置玩家行动状态
            for hero in self.heroes:
                if hero.side == "player":
                    hero.acted = False
                    hero.selected = False
            self.selected_hero = None
    
    def enemy_turn(self):
        """敌方AI行动"""
        # 简单的敌方攻击逻辑
        player_heroes = [h for h in self.heroes if h.side == "player" and h.current_troops > 0]
        enemy_heroes = [h for h in self.heroes if h.side == "enemy" and h.current_troops > 0]
        
        if not player_heroes or not enemy_heroes:
            self.end_turn()
            return
            
        # 每个敌方武将行动
        for enemy in enemy_heroes:
            # 找到最近的玩家武将
            target = min(player_heroes, key=lambda h: 
                        ((enemy.x - h.x)** 2 + (enemy.y - h.y) **2))
            
            # 计算伤害
            damage = int(enemy.force * 8 + random.randint(-50, 50))
            defeated = target.take_damage(damage)
            
            # 添加到日志
            if defeated:
                self.message_log.append(f"{enemy.name}击败了{target.name}")
                player_heroes.remove(target)
            else:
                self.message_log.append(f"{enemy.name}对{target.name}造成{damage}点伤害")
        
        # 结束敌方回合
        pygame.time.delay(1000)  # 延迟一下，让玩家看清
        self.end_turn()
    
    def update(self):
        """更新游戏状态"""
        # 检查游戏结束条件
        player_alive = any(h.side == "player" and h.current_troops > 0 for h in self.heroes)
        enemy_alive = any(h.side == "enemy" and h.current_troops > 0 for h in self.heroes)
        
        if not player_alive:
            self.message_log.append("战斗失败！")
        elif not enemy_alive:
            self.message_log.append("战斗胜利！")
    
    def draw(self):
        """绘制整个场景"""
        # 绘制地形
        self.draw_terrain()
        
        # 绘制武将
        self.draw_heroes()
        
        # 绘制界面元素
        self.draw_interface()

def main():
    battlefield = BattleField()
    clock = pygame.time.Clock()
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # 左键点击
                    battlefield.handle_click(event.pos)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:  # 空格键结束回合
                    battlefield.end_turn()
        
        # 更新游戏状态
        battlefield.update()
        
        # 绘制
        battlefield.draw()
        
        # 刷新屏幕
        pygame.display.flip()
        clock.tick(30)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
