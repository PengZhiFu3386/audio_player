from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QSlider, QPushButton)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from typing import Optional
import logging



# 设置日志
logger = logging.getLogger(__name__)

class LeftPanel(QWidget):
    """左侧控制面板，包含音频播放控制、进度条、音量控制等组件
    
    Attributes:
        parent: 父窗口对象
        open_button: 打开文件按钮
        play_pause_button: 播放/暂停按钮
        stop_button: 停止按钮
        file_title_label: 文件标题显示标签
        current_subtitle_label: 当前字幕显示标签
        progress_slider: 进度条
        current_time_label: 当前时间显示标签
        total_time_label: 总时长显示标签
        volume_slider: 音量滑块
    """

    def __init__(self, parent: Optional[QWidget] = None):
        """初始化左侧控制面板
        
        Args:
            parent: 父窗口对象
        """
        super().__init__(parent)
        self.parent = parent
        self.setup_ui()

    def setup_ui(self) -> None:
        """设置UI布局和组件"""
        layout = QVBoxLayout(self)

        # 顶部按钮布局
        button_layout = self._create_button_layout()
        layout.addLayout(button_layout)

        # 文件标题显示
        self.file_title_label = self._create_file_title_label()
        layout.addWidget(self.file_title_label)

        # 当前字幕显示
        self.current_subtitle_label = self._create_subtitle_label()
        layout.addWidget(self.current_subtitle_label)

        # 进度条
        self.progress_slider = self._create_progress_slider()
        layout.addWidget(self.progress_slider)

        # 时间显示
        time_layout = self._create_time_layout()
        layout.addLayout(time_layout)

        # 音量控制
        volume_layout = self._create_volume_layout()
        layout.addLayout(volume_layout)

    def _create_button_layout(self) -> QHBoxLayout:
        """创建顶部按钮布局
        
        Returns:
            QHBoxLayout: 包含打开、播放/暂停、停止按钮的水平布局
        """
        layout = QHBoxLayout()

        self.open_button = QPushButton("打开文件")
        self.open_button.setFixedHeight(30)
        
        self.play_pause_button = QPushButton("播放")
        self.play_pause_button.setFixedHeight(30)
        
        self.stop_button = QPushButton("停止")
        self.stop_button.setFixedHeight(30)

        layout.addWidget(self.open_button)
        layout.addWidget(self.play_pause_button)
        layout.addWidget(self.stop_button)
        layout.addStretch()

        return layout

    def _create_file_title_label(self) -> QLabel:
        """创建文件标题显示标签
        
        Returns:
            QLabel: 文件标题显示标签
        """
        label = QLabel("未加载文件")
        label.setAlignment(Qt.AlignCenter)
        label.setFixedHeight(25)
        return label

    def _create_subtitle_label(self) -> QLabel:
        """创建当前字幕显示标签
        
        Returns:
            QLabel: 当前字幕显示标签
        """
        label = QLabel("字幕将在这里显示")
        label.setFont(QFont("Microsoft YaHei", 16))
        label.setWordWrap(True)
        label.setAlignment(Qt.AlignCenter)
        label.setMinimumHeight(80)
        return label

    def _create_progress_slider(self) -> QSlider:
        """创建进度条
        
        Returns:
            QSlider: 进度条组件
        """
        slider = QSlider(Qt.Horizontal)
        slider.setMinimum(0)
        slider.setMaximum(1000)
        slider.setFixedHeight(30)
        return slider

    def _create_time_layout(self) -> QHBoxLayout:
        """创建时间显示布局
        
        Returns:
            QHBoxLayout: 包含当前时间和总时长的水平布局
        """
        layout = QHBoxLayout()
        
        self.current_time_label = QLabel("00:00:00")
        self.current_time_label.setFixedWidth(80)
        
        self.total_time_label = QLabel("00:00:00")
        self.total_time_label.setFixedWidth(80)

        layout.addWidget(self.current_time_label)
        layout.addStretch()
        layout.addWidget(self.total_time_label)

        return layout

    def _create_volume_layout(self) -> QHBoxLayout:
        """创建音量控制布局
        
        Returns:
            QHBoxLayout: 包含音量滑块的水平布局
        """
        layout = QHBoxLayout()
        layout.addStretch()
        
        volume_label = QLabel("音量:")
        volume_label.setFixedWidth(40)
        layout.addWidget(volume_label)

        self.volume_slider = QSlider(Qt.Horizontal)
        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(80)
        self.volume_slider.setFixedWidth(100)
        self.volume_slider.setFixedHeight(30)
        layout.addWidget(self.volume_slider)

        return layout