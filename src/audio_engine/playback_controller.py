"""播放控制器模块，负责音频的播放、暂停、停止、跳转和音量控制"""

import pygame
import logging

logger = logging.getLogger(__name__)

class PlaybackController:
    """负责音频的播放、暂停、停止、跳转和音量控制"""
    
    def play(self, is_paused: bool) -> bool:
        """播放音频
        
        Args:
            is_paused: 是否从暂停状态恢复播放
            
        Returns:
            bool: 播放成功返回True，失败返回False
        """
        try:
            # 检查 pygame.mixer 是否已初始化
            if pygame.mixer.get_init() is None:
                logger.error("pygame.mixer 未初始化，无法播放音频")
                return False
                
            if is_paused:
                pygame.mixer.music.unpause()
                logger.info("从暂停位置继续播放")
            else:
                pygame.mixer.music.play()
                logger.info("从头开始播放")
            
            return True
        except pygame.error as e:
            logger.error(f"播放错误: {e}")
            return False
        except Exception as e:
            logger.error(f"播放异常: {e}", exc_info=True)
            return False
    
    def pause(self) -> None:
        """暂停播放"""
        try:
            # 检查 pygame.mixer 是否已初始化
            if pygame.mixer.get_init() is not None:
                pygame.mixer.music.pause()
            
            logger.info("音频已暂停")
        except pygame.error as e:
            logger.error(f"暂停错误: {e}")
        except Exception as e:
            logger.error(f"暂停异常: {e}", exc_info=True)
    
    def stop(self) -> None:
        """停止播放"""
        try:
            # 检查 pygame.mixer 是否已初始化
            if pygame.mixer.get_init() is not None:
                pygame.mixer.music.stop()
            
            logger.info("音频已停止")
        except pygame.error as e:
            logger.error(f"停止错误: {e}")
        except Exception as e:
            logger.error(f"停止异常: {e}", exc_info=True)
    
    def seek(self, position: int) -> None:
        """跳转到指定位置
        
        Args:
            position: 目标位置(毫秒)
        """
        try:
            # 检查 pygame.mixer 是否已初始化
            if pygame.mixer.get_init() is not None:
                # 停止当前播放
                pygame.mixer.music.stop()
                
                # 播放从指定位置开始
                pygame.mixer.music.play(start=(position / 1000))
            
            logger.info(f"跳转到位置: {position}ms")
        except pygame.error as e:
            logger.error(f"跳转错误: {e}")
        except Exception as e:
            logger.error(f"跳转异常: {e}", exc_info=True)
    
    def set_volume(self, volume: int) -> None:
        """设置音量
        
        Args:
            volume: 音量值(0-100)
        """
        try:
            # 确保音量在有效范围内
            volume = max(0, min(volume, 100))
            
            # 检查 pygame.mixer 是否已初始化
            if pygame.mixer.get_init() is not None:
                pygame.mixer.music.set_volume(volume / 100.0)
                logger.info(f"设置音量: {volume}%")
        except pygame.error as e:
            logger.error(f"设置音量错误: {e}")
        except Exception as e:
            logger.error(f"设置音量异常: {e}", exc_info=True)
