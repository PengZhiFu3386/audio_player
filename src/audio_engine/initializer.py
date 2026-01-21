"""初始化器模块，负责音频引擎的初始化和清理"""

import pygame
import logging

logger = logging.getLogger(__name__)

class Initializer:
    """负责pygame混音器的初始化和清理"""
    
    def __init__(self):
        """初始化pygame混音器"""
        self._init_pygame_mixer()
    
    def _init_pygame_mixer(self):
        """初始化pygame混音器"""
        try:
            pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=1024)
            logger.info("Pygame音频引擎初始化成功")
        except pygame.error as e:
            logger.error(f"音频引擎初始化失败: {e}")
        except Exception as e:
            logger.error(f"音频引擎初始化异常: {e}", exc_info=True)
    
    def quit(self):
        """退出pygame混音器，清理资源"""
        pygame.mixer.quit()
