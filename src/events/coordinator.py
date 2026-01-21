#!/usr/bin/env python3
"""
事件协调器：负责协调所有事件处理逻辑，实现模块化的事件管理
"""

from PyQt5.QtCore import QEvent


class EventCoordinator:
    """
    事件协调器类，负责协调所有事件处理逻辑
    
    采用配置驱动的事件处理方式，便于维护和扩展
    """
    
    def __init__(self, main_window):
        """
        初始化事件协调器
        
        Args:
            main_window: 主窗口对象
        """
        self.main_window = main_window
        self._event_handlers = {
            QEvent.KeyPress: {
                'subtitle_list': self.main_window.event_handler.handle_key_press
            }
        }
    
    def eventFilter(self, obj, event):
        """
        事件过滤器
        
        处理UI组件的事件，基于配置字典调用相应的事件处理器
        - 当事件类型和对象匹配配置时，调用对应的处理方法
        - 否则调用主窗口的父类eventFilter方法
        
        Args:
            obj: 事件对象
            event: 事件类型
            
        Returns:
            bool: 如果事件被处理，返回True，否则返回False
        """
        event_type = event.type()
        event_handlers = self._event_handlers.get(event_type, {})
        
        # 检查事件对象是否匹配配置
        for widget_name, handler in event_handlers.items():
            if obj == getattr(self.main_window.right_panel, widget_name, None):
                handler(event)
                return True
        
        # 如果没有匹配的事件处理器，调用父类方法
        return super(type(self.main_window), self.main_window).eventFilter(obj, event)
    
    def keyPressEvent(self, event):
        """
        键盘按下事件
        
        处理主窗口的键盘事件，委托给事件处理器
        
        Args:
            event: 键盘事件对象
        """
        self.main_window.event_handler.handle_key_press(event)
    
    def add_event_handler(self, event_type, widget_name, handler):
        """
        添加事件处理器
        
        Args:
            event_type: 事件类型，如QEvent.KeyPress
            widget_name: 组件名称
            handler: 事件处理函数
        """
        if event_type not in self._event_handlers:
            self._event_handlers[event_type] = {}
        self._event_handlers[event_type][widget_name] = handler
    
    def remove_event_handler(self, event_type, widget_name):
        """
        移除事件处理器
        
        Args:
            event_type: 事件类型
            widget_name: 组件名称
        """
        if event_type in self._event_handlers:
            if widget_name in self._event_handlers[event_type]:
                del self._event_handlers[event_type][widget_name]