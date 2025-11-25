'''
游戏基类
'''

import pygame
from .gameinitialize import initialize_game,quit_game
from .gameresource import PygameResourceLoader

class BaseGame():
    def __init__(self,config,**kwargs):
        self.config = config
        self.initialize()

        # 可以覆盖默认参数
        for key,value in kwargs.items():
            if hasattr(self,key):
                setattr(self,key,value)
    
    def run(self):
        raise NotImplementedError("请在子类中实现run方法")
    
    def initialize(self):
        self.screen = initialize_game(screenZize = self.config.SCREENZIZE,title = self.config.TITLE)
        bgm_path = self.config.BGM_PATH if hasattr(self.config,"BGM_PATH") else None
        font_paths_dict = self.config.FONT_PATHS_DICT if hasattr(self.config,"FONT_PATHS_DICT") else None
        image_paths_dict = self.config.IMAGE_PATHS_DICT if hasattr(self.config,"IMAGE_PATHS_DICT") else None
        sound_paths_dict = self.config.SOUND_PATHS_DICT if hasattr(self.config,"SOUND_PATHS_DICT") else None
        self.resourceLoader = PygameResourceLoader(bgm_path=bgm_path,
                                                   font_paths_dict=font_paths_dict,
                                                  image_paths_dict=image_paths_dict,
                                                  sound_paths_dict=sound_paths_dict,
                                                  )
    
