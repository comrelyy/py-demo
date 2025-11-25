
import pygame
import random


'''
定义游戏界面元素
'''

'''定义子弹'''
class Bullet(pygame.sprite.Sprite):
    def __init__(self,idx,position,cfg,resourceLoader):
        pygame.sprite.Sprite.__init__(self)
        self.image = resourceLoader.images["bullet"].convert_alpha()
        self.image = pygame.transform.scale(self.image,(10,10))

        # 位置
        self.rect = self.image.get_rect()
        self.rect.left, self.rect.top = position
        self.position = position

        self.speed = 8

        self.player_idx = idx  # 子弹属于哪个玩家

    def move(self):
        self.position = self.position[0],self.position[1]-self.speed
        self.rect.left, self.rect.top = self.position
    
    def draw(self,screen):
    
        screen.blit(self.image,self.rect)

'''定义陨石'''
class Asteroid(pygame.sprite.Sprite):
    def __init__(self,cfg,resourceLoader):
        pygame.sprite.Sprite.__init__(self)
        self.image = resourceLoader.images["asteroid"].convert_alpha()
       # self.image = pygame.transform.scale(self.image,(50,50))

        # 位置
        self.rect = self.image.get_rect()

        self.position = (random.randrange(20,cfg.SCREENZIZE[0]-20),-64)
        self.rect.left, self.rect.top = self.position
        self.speed = random.randrange(3,9)
        self.angle = 0
        self.angular_velocity = random.randrange(1,5)
        self.rotate_ticks = 3

    def move(self):
        self.position = self.position[0],self.position[1]+self.speed
        self.rect.left, self.rect.top = self.position
    def rotate(self):
        self.rotate_ticks -= 1
        if self.rotate_ticks == 0:
            self.angle = (self.angle + self.angular_velocity) % 360
            orig_rect = self.image.get_rect()
            rotate_image = pygame.transform.rotate(self.image, self.angle)
            rotate_rect = orig_rect.copy()
            rotate_rect.center = rotate_image.get_rect().center
            rotate_image = rotate_image.subsurface(rotate_rect).copy()
            self.image = rotate_image
            self.rotate_ticks = 3
       
    def draw(self,screen):
        screen.blit(self.image,self.rect)

'''定义玩家飞机'''
class PlayerShip(pygame.sprite.Sprite):
    def __init__(self,idx,cfg,resourceLoader):
        pygame.sprite.Sprite.__init__(self)
        self.cfg = cfg
        self.resourceLoader = resourceLoader
        self.image = resourceLoader.images["ship"].convert_alpha()
        self.exploded_image = resourceLoader.images["ship_exploded"].convert_alpha()
        #self.image = pygame.transform.scale(self.image,(50,50))
        ## self.exploded_image = pygame.transform.scale(self.exploded_image,(50,50))

        # 位置
        self.position = {'x': random.randrange(-10,918),'y': random.randrange(-10, 520)}
        self.rect = self.image.get_rect()
        self.rect.left, self.rect.top = self.position['x'],self.position['y']
        

        self.speed = {"x": 5,"y": 5}
        #self.bullets = []  # 子弹列表
        self.cooling_time = 0  # 射击冷却时间
        #self.cooldown_time = 15  # 射击冷却时间间隔

        self.player_idx = idx  # 玩家编号

        self.is_exploded = False  # 飞机是否爆炸
        self.explode_ticks = 0  # 爆炸计时器
        # self.explode_duration = 30  # 爆炸持续时间

    def explode(self,screen):
        image = self.exploded_image.subsurface((48 * (self.explode_ticks-1), 0), (48, 48))
        screen.blit(image, (self.position['x'], self.position['y']))
        self.explode_ticks += 1

    def move(self,direction):
        if direction == "left":
            self.position['x'] = max(-self.speed['x']+self.position['x'],-10)
        if direction == "right":
            self.position['x'] = min(self.speed['x']+self.position['x'],918)
        if direction == "up" :
            self.position['y'] = max(-self.speed['y']+self.position['y'],-10)
        if direction == "down" :
            self.position['y'] = min(self.speed['y']+self.position['y'],520)
        self.rect.left, self.rect.top = self.position['x'],self.position['y']

    def draw(self,screen):
        screen.blit(self.image,self.rect)
    
    def shoot(self):
        return Bullet(self.player_idx,(self.rect.center[0] - 5,self.position['y'] - 5),self.cfg,self.resourceLoader)



