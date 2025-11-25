'''
游戏初始化
'''
import os
import sys
import pygame

def initialize_game(screenZize,title="just a game",mixInit=True):
    pygame.init()
    if mixInit:
        pygame.mixer.init()
    screen = pygame.display.set_mode(screenZize)
    pygame.display.set_caption(title)
    print("游戏初始化完成")
    return screen

def quit_game(usePygame = True):
    if usePygame:
        pygame.quit()
    sys.exit()
    

