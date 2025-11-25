'''
python 练习--飞机大战
'''

import os
import sys
import pygame
from .module.interfaces import game_start_screen,game_over_screen
from .module.sprites import PlayerShip,Bullet,Asteroid
from ..base.basegame import BaseGame
from ..base.gameinitialize import quit_game


class Config():

    # print("加载配置文件...",os.path.abspath(__file__))

    # 根目录
    rootdir = os.path.split(os.path.abspath(__file__))[0]

    # print("根目录:",rootdir)

    # FPS
    FPS = 90

    # 屏幕大小
    SCREENZIZE = (956,560)
    # 标题
    TITLE = "飞机大战"
    # 帧率
    FPS = 90
    # # 背景图片路径
    # BG_IMAGE_PATH = os.path.join("resources","images","background.png")
    # # 英雄飞机图片路径
    # HERO_IMAGE_PATH = os.path.join("resources","images","hero1.png")
    # # 敌机图片路径
    # ENEMY_IMAGE_PATH = os.path.join("resources","images","enemy1.png")
    # # 子弹图片路径
    # BULLET_IMAGE_PATH = os.path.join("resources","images","bullet1.png")
    # # 字体路径
    # FONT_PATHS_DICT = {
    #     "default": {
    #         "name": None,
    #         "size": 36,
    #         "system_font": True,
    #     },
    #     "score": {
    #         "name": None,
    #         "size": 24,
    #         "system_font": True,
    #     }
    # }

    # 图片路径
    IMAGE_PATHS_DICT = {
         'asteroid': os.path.join(rootdir, 'resources/images/asteroid.png'),
        'bg_big': os.path.join(rootdir, 'resources/images/bg_big.png'),
        'bullet': os.path.join(rootdir, 'resources/images/bullet.png'),
        'seamless_space': os.path.join(rootdir, 'resources/images/seamless_space.png'),
        'ship': os.path.join(rootdir, 'resources/images/ship.png'),
        'ship_exploded': os.path.join(rootdir, 'resources/images/ship_exploded.png'),
        'space3': os.path.join(rootdir, 'resources/images/space3.jpg'),
    }

    # 字体路径
    FONT_PATHS_DICT = {
       'default_s': {'name': os.path.join(rootdir.replace('aircraftwar', 'base'), 'resources/fonts/simkai.ttf'), 'size': 20},
        'default_l': {'name': os.path.join(rootdir.replace('aircraftwar', 'base'), 'resources/fonts/simkai.ttf'), 'size': 50},
    }

    # 音效路径
    SOUND_PATHS_DICT = {
        "boom": os.path.join(rootdir,"resources","audios","boom.wav"),
        "shot": os.path.join(rootdir,"resources","audios","shot.ogg"),
    }
    # 背景音乐路径
    BGM_PATH = os.path.join(rootdir,"resources","audios","Cool Space Music.mp3")


class Aircraftwar(BaseGame):
    game_type = "Aircraftwar"

    def __init__(self,**kwargs):
        self.cfg = Config
        super(Aircraftwar,self).__init__(config=self.cfg,**kwargs)

    '''
    运行游戏
    '''
    def run(self):
        screen, resourceLoader, cfg = self.screen, self.resourceLoader, self.config
        num_players = game_start_screen(screen, cfg, resourceLoader)
        if num_players == 1:
            while True:
                print("选择了单人模式")
                score = 100
                self.gameInterface(1,screen)
                game_over_screen(screen, cfg, resourceLoader, score)
        elif num_players == 2:
            while True:
                print("选择了双人模式")
                score = 200
                self.gameInterface(2,screen)
                game_over_screen(screen, cfg, resourceLoader, score)

    def gameInterface(self,gameres,screen):
        self.resourceLoader.playBgm()
        explosion_sound = self.resourceLoader.sounds["boom"]
        fire_sound = self.resourceLoader.sounds["shot"]
        font = self.resourceLoader.fonts["default_s"]
         # 游戏背景图
        bg_move_dis = 0
        bg_1 = self.resourceLoader.images['bg_big'].convert()
        bg_2 = self.resourceLoader.images['seamless_space'].convert()
        bg_3 = self.resourceLoader.images['space3'].convert()
        
        player_group = pygame.sprite.Group()
        bullet_group = pygame.sprite.Group()
        asteroid_group = pygame.sprite.Group()

        asteroid_tricks = 90

        for i in range(gameres):
            player_group.add(PlayerShip(i+1,self.cfg,self.resourceLoader))
        clock = pygame.time.Clock()

        score_1,score_2 = 0,0
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    quit_game()
            pressed_keys = pygame.key.get_pressed()
            for idx,player in enumerate(player_group):
                direction = None
                if idx == 0:
                    if pressed_keys[pygame.K_UP]:
                        direction = "up"
                    if pressed_keys[pygame.K_DOWN]:
                        direction = "down"
                    if pressed_keys[pygame.K_LEFT]:
                        direction = "left"
                    if pressed_keys[pygame.K_RIGHT]:
                        direction = "right"
                    if direction:
                        player.move(direction)
                    if pressed_keys[pygame.K_j]:
                        if player.cooling_time == 0:
                            fire_sound.play()
                            bullet_group.add(player.shoot())
                            player.cooling_time = 20
                elif idx == 1:
                    if pressed_keys[pygame.K_w]:
                        direction = "up"
                    if pressed_keys[pygame.K_s]:
                        direction = "down"
                    if pressed_keys[pygame.K_a]:
                        direction = "left"
                    if pressed_keys[pygame.K_d]:
                        direction = "right"
                    if direction:
                        player.move(direction)
                    if pressed_keys[pygame.K_SPACE]:
                        if player.cooling_time == 0:
                            fire_sound.play()
                            bullet_group.add(player.shoot())
                            player.cooling_time = 20
                if player.cooling_time > 0:
                    player.cooling_time -= 1
            if (score_1 + score_2) < 5:
                background = bg_1
            elif (score_1 + score_2) < 10:
                background = bg_2
            else:
                background = bg_3

            # 绘制背景
            
            screen.blit(background, (0, -background.get_rect().height + bg_move_dis))
            screen.blit(background, (0, bg_move_dis))
            bg_move_dis = (bg_move_dis + 2) % background.get_rect().height

            if asteroid_tricks == 0:
                asteroid_tricks = 90
                asteroid_group.add(Asteroid(self.cfg,self.resourceLoader))
            else:
                asteroid_tricks -= 1


            # 绘制飞机
            for player in player_group:
                ## 检测飞船与陨石的碰撞
                if pygame.sprite.spritecollide(player, asteroid_group, True, None):
                    player.explode_ticks = 1
                    explosion_sound.play()
                elif player.explode_ticks > 0:
                    if player.explode_ticks > 3:
                        player_group.remove(player)
                        if len(player_group) == 0:
                            return
                    else:
                        player.explode(screen)
                else:
                    player.draw(screen)

            # 绘制子弹
            for bullet in bullet_group:
                bullet.move()
                # 检测子弹与陨石的碰撞
                if pygame.sprite.spritecollide(bullet, asteroid_group, True, None):
                    bullet_group.remove(bullet)
                    if bullet.player_idx == 1:
                        score_1 += 1
                    else:
                        score_2 += 1
                else:
                    bullet.draw(screen)

            # 绘制陨石
            for asteroid in asteroid_group: 
                asteroid.move()
                asteroid.rotate()
                asteroid.draw(screen)
        
            score_1_text = 'player1: %s' % score_1
            score_2_text = 'player2: %s' % score_2
            text_1 = font.render(score_1_text,True,(0,0,255))
            text_2 = font.render(score_2_text,True,(255,0,0))
            screen.blit(text_1,(2,5))
            screen.blit(text_2,(2,35))

            pygame.display.update()
            clock.tick(self.cfg.FPS)