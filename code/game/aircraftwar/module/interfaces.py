'''
定义游戏的开始与结束
'''
import pygame
from game.base.gameinitialize import quit_game

'''
定义按钮
'''
def Button(screen,position,text,cfg,resourceLoader):
    bwidth = 310
    bheight = 65
    left,top = position
    pygame.draw.line(screen,(150,150,150),(left,top),(left+bwidth,top),5)
    pygame.draw.line(screen,(150,150,150),(left,top),(left,top+bheight),5)
    pygame.draw.line(screen,(50,50,50),(left,top+bheight),(left+bwidth,top+bheight),5)
    pygame.draw.line(screen,(50,50,50),(left+bwidth,top),(left+bwidth,top+bheight),5)
    pygame.draw.rect(screen,(100,100,100),(left,top,bwidth,bheight))
    font = resourceLoader.fonts['default_s']
    text_render = font.render(text,True,(255,0,0))
    return screen.blit(text_render,(left+50,top+10))

'''
定义游戏开始界面
'''
def game_start_screen(screen,cfg,resourceLoader):
    clock = pygame.time.Clock()
    # title_font = resourceLoader.fonts['default_l']
    # title_text = title_font.render("飞机大战",True,(255,0,0))
    # title_pos = (cfg.SCREENZIZE[0]//2 - title_text.get_width()//2,80)
    # start_button_pos = (cfg.SCREENZIZE[0]//2 - 155,250)
    # quit_button_pos = (cfg.SCREENZIZE[0]//2 - 155,350)
    while True:
        button_1 = Button(screen,(330,190),"单人模式",cfg,resourceLoader)
        button_2 = Button(screen,(330,305),"双人模式",cfg,resourceLoader)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit_game()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_1.collidepoint(pygame.mouse.get_pos()):
                    print("单人模式")
                    return 1
                if button_2.collidepoint(pygame.mouse.get_pos()):
                    print("双人模式")
                    return 2
        clock.tick(cfg.FPS)
        pygame.display.update()
    
'''
定义游戏结束界面
'''
def game_over_screen(screen,cfg,resourceLoader,score):
    clock = pygame.time.Clock()
    font = resourceLoader.fonts['default_l']
    text_render = font.render("游戏结束! 得分: {}".format(score),True,(255,0,0))
    text_pos = (cfg.SCREENZIZE[0]//2 - text_render.get_width()//2,80)
    while True:
        button_1 = Button(screen,(330,250),"重新开始",cfg,resourceLoader)
        button_2 = Button(screen,(330,365),"退出游戏",cfg,resourceLoader)
        # screen.fill((0,0,0))
        #screen.blit(text_render,text_pos)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit_game()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_1.collidepoint(pygame.mouse.get_pos()):
                    print("重新开始")
                    return
                if button_2.collidepoint(pygame.mouse.get_pos()):
                    print("退出游戏")
                    quit_game()
        clock.tick(cfg.FPS)
        pygame.display.update()
