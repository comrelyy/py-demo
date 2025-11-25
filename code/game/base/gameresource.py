'''
游戏素材导出工具类
'''

import pygame

class PygameResourceLoader():
    def __init__(self,image_paths_dict=None,sound_paths_dict=None,font_paths_dict=None,bgm_path=None,**kwargs):
        self.bgm_path = bgm_path
        self.image_paths_dict = image_paths_dict
        self.sound_paths_dict = sound_paths_dict
        self.font_paths_dict = font_paths_dict

        self.images = self.defaultload(self.image_paths_dict,pygame.image.load)
        self.sounds = self.defaultload(self.sound_paths_dict,pygame.mixer.Sound)
        self.fonts = self.fontload(self.font_paths_dict)
       
    '''加载资源默认函数'''
    def defaultload(self,resource_dict,loader_func):
        if resource_dict is None:
            return dict()
        assert isinstance(resource_dict,dict)
        resources = dict()
        for key,value in resource_dict.items():
            if isinstance(value,dict):
                resources[key] = self.defaultload(value,loader_func)
            if isinstance(value,list):
                resources[key] = list()
                for v in value:
                    resources[key].append(loader_func(v))
            else:
                resources[key] = loader_func(value)
        return resources
    '''加载字体'''
    def fontload(self,font_paths_dict):
        if font_paths_dict is None:
            return dict()
        assert isinstance(font_paths_dict,dict)
        fonts = dict()
        for key,value in font_paths_dict.items():
            if not value.get("system_font",False):
                fonts[key] = pygame.font.Font(value["name"],value["size"])
            else:
                fonts[key] = pygame.font.SysFont(value["name"],value["size"])
        return fonts
    
    '''播放背景音乐'''
    def playBgm(self,loops=-1):
        if self.bgm_path is not None:
            pygame.mixer.music.load(self.bgm_path)
            pygame.mixer.music.play(loops,0.0)