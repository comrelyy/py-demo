import pygame
import sys
import time

# 初始化pygame
pygame.init()

# 配置
SCALE = 10  # 缩放倍数
FRAME_SIZE = 32  # 单帧尺寸
ANIMATION_SPEED = 0.1  # 动画帧间隔时间(秒)

# 屏幕设置
screen_width = FRAME_SIZE * SCALE * 4  # 4个动作并排显示
screen_height = FRAME_SIZE * SCALE
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("多动作像素人物")

# 颜色定义
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
SKIN = (255, 204, 153)
HAIR = (102, 51, 0)
BLUE_ARMOR = (51, 102, 255)
DARK_BLUE = (0, 51, 153)
LIGHT_BLUE = (102, 153, 255)
BOW_BROWN = (153, 76, 0)
RED = (200, 0, 0)

class PixelCharacter:
    def __init__(self):
        # 存储不同动作的帧
        self.animations = {
            "idle": [],    # 站立
            "walk": [],    # 行走
            "attack": [],  # 攻击
            "hurt": []     # 受伤
        }
        
        # 初始化所有动画帧
        self._create_idle_frames()
        self._create_walk_frames()
        self._create_attack_frames()
        self._create_hurt_frames()
        
        # 动画状态
        self.current_action = "idle"
        self.current_frame = 0
        self.last_update = time.time()
        
    def _draw_base(self, frame, is_mirror=False):
        """绘制基础人物（可镜像翻转）"""
        # 头发
        for x in range(10, 23):
            frame[x, 5] = HAIR
        for x in range(8, 25):
            frame[x, 6] = HAIR
        for y in range(7, 12):
            frame[8, y] = HAIR
            frame[25, y] = HAIR
        for x in range(9, 24):
            frame[x, 11] = HAIR
            
        # 脸部
        for y in range(7, 14):
            for x in range(10, 23):
                frame[x, y] = SKIN
        # 眼睛（根据是否镜像调整位置）
        if is_mirror:
            frame[19, 10] = BLACK  # 左眼
            frame[14, 10] = BLACK  # 右眼
        else:
            frame[14, 10] = BLACK  # 左眼
            frame[19, 10] = BLACK  # 右眼
        # 嘴
        frame[16, 12] = BLACK
        frame[17, 12] = BLACK
        
        return frame
    
    def _create_idle_frames(self):
        """创建站立动画帧"""
        # 站立动画有2帧轻微变化
        for i in range(2):
            frame = {(x, y): WHITE for x in range(32) for y in range(32)}
            frame = self._draw_base(frame)
            
            # 躯干
            for y in range(14, 20):
                for x in range(12, 21):
                    frame[x, y] = BLUE_ARMOR
            frame[15, 15] = LIGHT_BLUE
            frame[16, 15] = LIGHT_BLUE
            frame[17, 15] = LIGHT_BLUE
            
            # 手臂（轻微变化）
            for y in range(15, 18):
                for x in range(8, 12):
                    frame[x, y] = BLUE_ARMOR
                for x in range(21, 25):
                    frame[x, y] = BLUE_ARMOR
            
            # 腿部（轻微变化）
            leg_offset = i * 1  # 帧之间的微小偏移
            for x in range(12, 16):
                for y in range(20, 26):
                    frame[x, y + leg_offset] = BLUE_ARMOR
            for x in range(17, 21):
                for y in range(20, 26):
                    frame[x, y - leg_offset] = BLUE_ARMOR
            
            self.animations["idle"].append(frame)
    
    def _create_walk_frames(self):
        """创建行走动画帧（4帧循环）"""
        for i in range(4):
            frame = {(x, y): WHITE for x in range(32) for y in range(32)}
            frame = self._draw_base(frame)
            
            # 躯干
            for y in range(14, 20):
                for x in range(12, 21):
                    frame[x, y] = BLUE_ARMOR
            frame[15, 15] = LIGHT_BLUE
            frame[16, 15] = LIGHT_BLUE
            frame[17, 15] = LIGHT_BLUE
            
            # 手臂随行走摆动
            arm_offset = [0, 1, 0, -1][i]
            for y in range(15, 18):
                for x in range(8, 12):
                    frame[x, y + arm_offset] = BLUE_ARMOR
                for x in range(21, 25):
                    frame[x, y - arm_offset] = BLUE_ARMOR
            
            # 腿部行走动作
            leg_pos = [
                # 帧0: 左腿前，右腿后
                (1, -1),
                # 帧1: 中间位置
                (0, 0),
                # 帧2: 右腿前，左腿后
                (-1, 1),
                # 帧3: 中间位置
                (0, 0)
            ][i]
            
            for x in range(12, 16):
                for y in range(20, 26):
                    frame[x, y + leg_pos[0]] = BLUE_ARMOR
            for x in range(17, 21):
                for y in range(20, 26):
                    frame[x, y + leg_pos[1]] = BLUE_ARMOR
            
            self.animations["walk"].append(frame)
    
    def _create_attack_frames(self):
        """创建攻击动画帧（3帧）"""
        for i in range(3):
            frame = {(x, y): WHITE for x in range(32) for y in range(32)}
            frame = self._draw_base(frame)
            
            # 躯干
            for y in range(14, 20):
                for x in range(12, 21):
                    frame[x, y] = BLUE_ARMOR
            frame[15, 15] = LIGHT_BLUE
            
            # 攻击动作 - 手臂变化
            if i == 0:  # 准备
                for y in range(15, 18):
                    for x in range(8, 12):
                        frame[x, y] = BLUE_ARMOR
                    for x in range(21, 25):
                        frame[x, y] = BLUE_ARMOR
                # 弓初始位置
                for x in range(4, 11):
                    frame[x, 17] = BOW_BROWN
                    
            elif i == 1:  # 攻击中
                # 左臂前伸
                for y in range(15, 18):
                    for x in range(5, 12):
                        frame[x, y] = BLUE_ARMOR
                # 右臂后拉
                for x in range(21, 26):
                    frame[x, 16] = BLUE_ARMOR
                    frame[x, 17] = BLUE_ARMOR
                # 弓的位置
                for x in range(3, 10):
                    frame[x, 16] = BOW_BROWN
                for y in range(15, 19):
                    frame[10, y] = BLACK  # 弓弦
                    
            else:  # 回收
                for y in range(15, 18):
                    for x in range(7, 12):
                        frame[x, y] = BLUE_ARMOR
                    for x in range(21, 24):
                        frame[x, y] = BLUE_ARMOR
                # 弓回收位置
                for x in range(4, 11):
                    frame[x, 18] = BOW_BROWN
            
            # 腿部攻击姿势
            for x in range(12, 16):
                for y in range(20, 26):
                    frame[x, y] = BLUE_ARMOR
            for x in range(17, 21):
                for y in range(20, 26):
                    frame[x, y] = BLUE_ARMOR
            
            self.animations["attack"].append(frame)
    
    def _create_hurt_frames(self):
        """创建受伤动画帧（2帧）"""
        for i in range(2):
            frame = {(x, y): WHITE for x in range(32) for y in range(32)}
            frame = self._draw_base(frame)
            
            # 躯干
            for y in range(14, 20):
                for x in range(12, 21):
                    frame[x, y] = BLUE_ARMOR
            # 受伤时闪烁红色
            if i == 0:
                for y in range(15, 19):
                    for x in range(13, 20):
                        frame[x, y] = RED
            
            # 手臂受伤后缩
            for y in range(15, 18):
                for x in range(9, 12):
                    frame[x, y] = BLUE_ARMOR
                for x in range(22, 25):
                    frame[x, y] = BLUE_ARMOR
            
            # 腿部后缩
            for x in range(13, 16):
                for y in range(20, 26):
                    frame[x, y] = BLUE_ARMOR
            for x in range(18, 21):
                for y in range(20, 26):
                    frame[x, y] = BLUE_ARMOR
            
            self.animations["hurt"].append(frame)
    
    def update(self):
        """更新动画帧"""
        now = time.time()
        if now - self.last_update > ANIMATION_SPEED:
            self.current_frame = (self.current_frame + 1) % len(self.animations[self.current_action])
            self.last_update = now
    
    def draw(self, surface, x, y, action=None):
        """绘制当前帧"""
        # 如果指定了动作则切换
        if action:
            self.current_action = action
            # 确保帧索引在有效范围内
            if self.current_frame >= len(self.animations[self.current_action]):
                self.current_frame = 0
        
        # 获取当前帧
        frame = self.animations[self.current_action][self.current_frame]
        
        # 绘制每个像素
        for (px, py), color in frame.items():
            scaled_x = x + px * SCALE
            scaled_y = y + py * SCALE
            rect = pygame.Rect(scaled_x, scaled_y, SCALE, SCALE)
            pygame.draw.rect(surface, color, rect)

def main():
    character = PixelCharacter()
    clock = pygame.time.Clock()
    running = True
    
    # 跟踪当前显示的动作
    actions = ["idle", "walk", "attack", "hurt"]
    action_labels = ["站立", "行走", "攻击", "受伤"]
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        # 清空屏幕
        screen.fill(WHITE)
        
        # 更新动画
        character.update()
        
        # 绘制所有动作（并排显示）
        for i, action in enumerate(actions):
            x_pos = i * FRAME_SIZE * SCALE
            character.draw(screen, x_pos, 0, action)
            
            # 绘制动作标签
            font = pygame.font.SysFont("SimHei", 16)
            text = font.render(action_labels[i], True, BLACK)
            screen.blit(text, (x_pos + 10, FRAME_SIZE * SCALE + 5))
        
        # 更新显示
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
