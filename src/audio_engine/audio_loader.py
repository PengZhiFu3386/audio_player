"""音频加载器模块，负责音频文件的加载和格式处理"""

import os
import tempfile
import logging
from pydub import AudioSegment
import pygame

logger = logging.getLogger(__name__)

class AudioLoader:
    """负责音频文件的加载和格式处理"""
    
    def __init__(self, temp_file_manager):
        """初始化音频加载器
        
        Args:
            temp_file_manager: 临时文件管理器实例
        """
        self._temp_file_manager = temp_file_manager
    
    def load_audio(self, file_path: str) -> tuple[bool, int]:
        """加载音频文件
        
        Args:
            file_path: 音频文件路径
            
        Returns:
            tuple[bool, int]: (加载成功标志, 音频时长毫秒)
        """
        try:
            if not os.path.exists(file_path):
                logger.error(f"音频文件不存在: {file_path}")
                return False, 0
            
            if not os.access(file_path, os.R_OK):
                logger.error(f"没有权限访问音频文件: {file_path}")
                return False, 0

            loaded_successfully = False
            duration = 0
            
            # 根据文件类型选择加载方式
            if file_path.lower().endswith('.mp3'):
                loaded_successfully, duration = self._load_mp3(file_path)
            else:
                loaded_successfully, duration = self._load_wav(file_path)
            
            return loaded_successfully, duration
                
        except FileNotFoundError:
            logger.error(f"音频文件不存在: {file_path}")
            return False, 0
        except PermissionError:
            logger.error(f"没有权限访问音频文件: {file_path}")
            return False, 0
        except Exception as e:
            logger.error(f"加载音频错误: {e}", exc_info=True)
            return False, 0
    
    def _load_mp3(self, file_path: str) -> tuple[bool, int]:
        """加载MP3格式音频文件
        
        Args:
            file_path: MP3文件路径
            
        Returns:
            tuple[bool, int]: (加载成功标志, 音频时长毫秒)
        """
        try:
            # 使用pydub处理MP3，获取准确时长
            audio = AudioSegment.from_mp3(file_path)
            duration = len(audio)
            
            # 直接加载MP3文件（pygame 2.5.0已原生支持MP3）
            pygame.mixer.music.load(file_path)
            return True, duration
            
        except Exception as e:
            logger.error(f"加载MP3失败: {e}")
            return False, 0
    
    def _load_wav(self, file_path: str) -> tuple[bool, int]:
        """加载WAV格式音频文件
        
        Args:
            file_path: WAV文件路径
            
        Returns:
            tuple[bool, int]: (加载成功标志, 音频时长毫秒)
        """
        try:
            pygame.mixer.music.load(file_path)
            # 尝试获取WAV文件时长
            try:
                audio = AudioSegment.from_wav(file_path)
                duration = len(audio)
            except Exception:
                # 无法获取准确时长，使用默认值
                duration = 1800000  # 默认30分钟
            return True, duration
        except Exception as e:
            logger.error(f"加载WAV失败: {e}")
            return False, 0
