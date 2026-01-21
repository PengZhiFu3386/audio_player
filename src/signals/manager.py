#!/usr/bin/env python3
"""
信号管理器：负责管理所有UI组件的信号连接，实现模块化的信号管理
"""

from PyQt5.QtCore import Qt


class SignalManager:
    """
    信号管理器类，负责管理所有UI组件的信号连接
    
    采用配置驱动的信号连接方式，便于维护和扩展
    """
    
    def __init__(self, main_window):
        """
        初始化信号管理器
        
        Args:
            main_window: 主窗口对象
        """
        self.main_window = main_window
        self._signal_connections = {
            'left_panel': [
                ('open_button', 'clicked', self.main_window.open_audio_file),
                ('play_pause_button', 'clicked', self.main_window.playback_controller.toggle_play_pause),
                ('stop_button', 'clicked', self.main_window.playback_controller.stop_audio),
                ('progress_slider', 'sliderReleased', self.main_window.event_handler.handle_progress_slider_release),
                ('volume_slider', 'valueChanged', self.main_window.audio_engine.set_volume)
            ],
            'right_panel': [
                ('subtitle_list', 'itemClicked', self.main_window.event_handler.handle_subtitle_click),
                ('subtitle_list', 'itemDoubleClicked', self.main_window.event_handler.handle_subtitle_click),
                ('subtitle_list', 'itemChanged', self.main_window.loop_manager.handle_subtitle_selection_change),
                ('loop_mode_checkbox', 'stateChanged', self.main_window.loop_manager.handle_loop_mode_toggle),
                ('clear_marks_button', 'clicked', self.main_window.bookmark_manager.clear_bookmarks),
                ('save_button', 'clicked', self.main_window.bookmark_manager.save_bookmarks),
                ('load_button', 'clicked', self.main_window.bookmark_manager.load_bookmarks)
            ],
            'event_filters': [
                ('subtitle_list', self.main_window)
            ]
        }
    
    def setup_connections(self):
        """
        设置所有信号连接
        
        基于配置字典连接UI组件的信号到相应的处理方法
        """
        self._setup_panel_connections('left_panel')
        self._setup_panel_connections('right_panel')
        self._setup_event_filters()
    
    def _setup_panel_connections(self, panel_name):
        """
        设置指定面板的信号连接
        
        Args:
            panel_name: 面板名称，如'left_panel'或'right_panel'
        """
        panel = getattr(self.main_window, panel_name)
        connections = self._signal_connections.get(panel_name, [])
        
        for widget_name, signal_name, handler in connections:
            widget = getattr(panel, widget_name)
            signal = getattr(widget, signal_name)
            signal.connect(handler)
    
    def _setup_event_filters(self):
        """
        设置事件过滤器
        
        安装事件过滤器，处理键盘事件：
        - 为字幕列表安装事件过滤器
        - 设置窗口焦点策略
        """
        event_filters = self._signal_connections.get('event_filters', [])
        
        for widget_name, filter_obj in event_filters:
            widget = getattr(self.main_window.right_panel, widget_name)
            widget.installEventFilter(filter_obj)
        
        self.main_window.setFocusPolicy(Qt.StrongFocus)
    
    def add_connection(self, panel_name, widget_name, signal_name, handler):
        """
        添加信号连接
        
        Args:
            panel_name: 面板名称
            widget_name: 组件名称
            signal_name: 信号名称
            handler: 处理函数
        """
        if panel_name not in self._signal_connections:
            self._signal_connections[panel_name] = []
        self._signal_connections[panel_name].append((widget_name, signal_name, handler))
    
    def remove_connection(self, panel_name, widget_name, signal_name):
        """
        移除信号连接
        
        Args:
            panel_name: 面板名称
            widget_name: 组件名称
            signal_name: 信号名称
        """
        if panel_name in self._signal_connections:
            connections = self._signal_connections[panel_name]
            self._signal_connections[panel_name] = [
                conn for conn in connections 
                if not (conn[0] == widget_name and conn[1] == signal_name)
            ]