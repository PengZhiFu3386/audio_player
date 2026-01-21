"""位置跟踪器模块，负责音频播放位置的跟踪和更新"""

from PyQt5.QtCore import QTimer, pyqtSignal, QObject
import logging

logger = logging.getLogger(__name__)

class PositionTracker(QObject):
    """负责音频播放位置的跟踪和更新"""
    
    # 位置更新信号，发出当前播放位置（毫秒）
    position_updated = pyqtSignal(int)
    
    def __init__(self):
        """初始化位置跟踪器"""
        super().__init__()
        self._position_timer = None
        self._current_position = 0
        self._total_duration = 0
    
    def start_tracking(self, start_position: int, total_duration: int):
        """开始跟踪播放位置
        
        Args:
            start_position: 开始跟踪的位置（毫秒）
            total_duration: 总时长（毫秒）
        """
        # 停止之前的定时器
        self.stop_tracking()
        
        self._current_position = start_position
        self._total_duration = total_duration
        
        # 创建新的定时器
        self._position_timer = QTimer()
        self._position_timer.timeout.connect(self._update_position)
        self._position_timer.start(50)  # 每50毫秒更新一次，提高精度
    
    def stop_tracking(self):
        """停止跟踪播放位置"""
        try:
            if self._position_timer and hasattr(self._position_timer, 'stop'):
                # 尝试停止定时器，但要处理可能的异常
                self._position_timer.stop()
                # 只有在Qt事件循环仍然运行时才调用deleteLater
                if hasattr(self._position_timer, 'deleteLater'):
                    try:
                        self._position_timer.deleteLater()
                    except RuntimeError:
                        # 忽略Qt事件循环已停止的错误
                        pass
                self._position_timer = None
        except Exception as e:
            # 捕获所有异常，确保__del__方法能正常执行
            logger.warning(f"停止位置跟踪时发生错误: {e}")
    
    def _update_position(self):
        """更新播放位置"""
        self._current_position += 50  # 与定时器间隔一致
        
        # 发出位置更新信号
        self.position_updated.emit(self._current_position)
