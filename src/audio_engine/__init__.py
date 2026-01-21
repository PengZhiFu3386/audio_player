"""音频引擎模块，提供音频播放、控制和管理功能"""

from .initializer import Initializer
from .audio_loader import AudioLoader
from .playback_controller import PlaybackController
from .position_tracker import PositionTracker
from .temp_file_manager import TempFileManager

import logging
from typing import Optional

# 设置日志
logger = logging.getLogger(__name__)

class AudioEngine:
    """音频播放引擎，负责音频的加载、播放、暂停、停止、音量控制等功能"""

    def __init__(self):
        """初始化音频引擎"""
        # 初始化各个子模块
        self._initializer = Initializer()
        self._temp_file_manager = TempFileManager()
        self._audio_loader = AudioLoader(self._temp_file_manager)
        self._playback_controller = PlaybackController()
        self._position_tracker = PositionTracker()
        
        # 连接位置更新信号
        self._position_tracker.position_updated.connect(self._on_position_updated)
        
        # 初始化状态
        self._reset_state()
        
    def _reset_state(self):
        """重置音频引擎状态"""
        self.current_audio: Optional[str] = None
        self.is_playing: bool = False
        self.is_paused: bool = False
        self.current_position: int = 0
        self.total_duration: int = 0
        self.audio_loaded: bool = False
    
    def _on_position_updated(self, position: int):
        """处理位置更新事件"""
        self.current_position = position
        
        # 检查是否播放结束
        if self.current_position >= self.total_duration:
            self.current_position = self.total_duration
            self.stop()
            logger.info("播放完成")
    
    def load_audio(self, file_path: str) -> bool:
        """加载音频文件
        
        Args:
            file_path: 音频文件路径
            
        Returns:
            bool: 加载成功返回True，失败返回False
        """
        self.stop()
        self._temp_file_manager.cleanup_temp_files()
        self._reset_state()
        
        result, duration = self._audio_loader.load_audio(file_path)
        if result:
            self.current_audio = file_path
            self.total_duration = duration
            self.audio_loaded = True
            logger.info(f"音频加载成功，文件: {file_path}，时长: {self.total_duration}ms")
            return True
        else:
            logger.error(f"音频加载失败: {file_path}")
            return False
    
    def play(self) -> bool:
        """播放音频
        
        Returns:
            bool: 播放成功返回True，失败返回False
        """
        if not self.audio_loaded:
            logger.warning("尝试播放未加载的音频")
            return False
        
        result = self._playback_controller.play(self.is_paused)
        if result:
            self.is_playing = True
            self.is_paused = False
            self._position_tracker.start_tracking(self.current_position, self.total_duration)
            return True
        return False
    
    def pause(self) -> None:
        """暂停播放"""
        if not self.audio_loaded or not self.is_playing:
            return
        
        self._playback_controller.pause()
        self.is_playing = False
        self.is_paused = True
        self._position_tracker.stop_tracking()
    
    def stop(self) -> None:
        """停止播放"""
        # 无论音频是否加载，都执行停止操作和状态重置
        if self.audio_loaded:
            self._playback_controller.stop()
            
        self.is_playing = False
        self.is_paused = False
        self.current_position = 0
        self._position_tracker.stop_tracking()
    
    def seek(self, position: int) -> None:
        """跳转到指定位置
        
        Args:
            position: 目标位置(毫秒)
        """
        if not self.audio_loaded:
            logger.warning("尝试跳转到未加载音频的位置")
            return
        
        # 确保位置在有效范围内
        position = max(0, min(position, self.total_duration))
        
        # 保存当前播放状态
        was_playing = self.is_playing
        was_paused = self.is_paused
        
        self._playback_controller.seek(position)
        self.current_position = position
        
        # 恢复播放状态
        if was_playing:
            self.is_playing = True
            self.is_paused = False
            self._position_tracker.start_tracking(position, self.total_duration)
        elif was_paused:
            self.is_playing = False
            self.is_paused = True
        else:
            self.is_playing = False
            self.is_paused = True
    
    def get_position(self) -> int:
        """获取当前播放位置
        
        Returns:
            int: 当前播放位置(毫秒)
        """
        return self.current_position
    
    def set_volume(self, volume: int) -> None:
        """设置音量
        
        Args:
            volume: 音量值(0-100)
        """
        self._playback_controller.set_volume(volume)
    
    def __del__(self):
        """销毁音频引擎，清理资源"""
        try:
            # 安全停止音频播放
            try:
                self.stop()
            except Exception as e:
                logger.warning(f"停止音频时发生错误: {e}")
            
            # 清理临时文件
            try:
                self._temp_file_manager.cleanup_temp_files()
            except Exception as e:
                logger.warning(f"清理临时文件时发生错误: {e}")
            
            # 退出初始化器
            try:
                self._initializer.quit()
            except Exception as e:
                logger.warning(f"退出初始化器时发生错误: {e}")
            
            logger.info("音频引擎已销毁")
        except Exception as e:
            # 捕获所有异常，确保__del__方法能正常执行
            logger.warning(f"销毁音频引擎时发生错误: {e}")
