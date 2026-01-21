#!/usr/bin/env python3
"""
UI初始化器：负责主窗口的UI组件初始化
"""

from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import QHBoxLayout, QWidget

from src.ui import LeftPanel, RightPanel


class UIInitializer:
    """
    UI初始化器类，负责主窗口的UI组件初始化
    """
    
    def __init__(self, main_window):
        """
        初始化UI初始化器
        
        Args:
            main_window: 主窗口对象
        """
        self.main_window = main_window
    
    def init_ui(self):
        """
        初始化用户界面
        
        设置窗口标题、大小、字体，并创建UI布局和面板：
        - 左侧面板：包含播放控制按钮、进度条、音量控制等
        - 右侧面板：包含字幕列表、循环控制、书签管理等
        """
        # 设置窗口基本属性
        self.main_window.setWindowTitle("语言学习音频播放器")
        self.main_window.setGeometry(100, 100, 1200, 700)

        # 设置全局字体
        font = QFont("Microsoft YaHei", 10)
        self.main_window.setFont(font)

        # 创建主布局
        central_widget = QWidget()
        self.main_window.setCentralWidget(central_widget)
        
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 创建并添加面板
        self._create_panels(main_layout)
    
    def _create_panels(self, main_layout):
        """
        创建并添加面板到主布局
        
        Args:
            main_layout: 主布局对象，用于添加面板
        """
        # 创建左右面板
        self.main_window.left_panel = LeftPanel(self.main_window)
        self.main_window.right_panel = RightPanel(self.main_window)
        
        # 将面板添加到主布局
        main_layout.addWidget(self.main_window.left_panel)
        main_layout.addWidget(self.main_window.right_panel)