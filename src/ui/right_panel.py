from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QCheckBox, QListWidget,
                             QListWidgetItem, QPushButton)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor, QBrush, QCursor
from typing import Optional, Set
import logging

from ..utils.helpers import format_time
from ..custom_tooltip import CustomTooltip
from ..models.subtitle_manager import SubtitleManager

# 设置日志
logger = logging.getLogger(__name__)

class RightPanel(QWidget):
    """右侧字幕列表面板，包含字幕列表、循环播放控制、书签管理等组件
    
    Attributes:
        parent: 父窗口对象
        subtitle_list: 字幕列表控件
        loop_mode_checkbox: 循环模式复选框
        selected_count_label: 选中计数标签
        clear_marks_button: 清空标记按钮
        save_button: 保存按钮
        load_button: 加载按钮
        tooltip: 自定义工具提示组件
        current_hover_item: 当前悬停的列表项
    """

    def __init__(self, parent: Optional[QWidget] = None):
        """初始化右侧字幕列表面板
        
        Args:
            parent: 父窗口对象
        """
        super().__init__(parent)
        self.parent = parent
        self._setup_ui()
        self._init_tooltip()
        self._connect_events()

    def _setup_ui(self) -> None:
        """设置UI布局和组件"""
        layout = QVBoxLayout(self)

        # 字幕列表标题
        title_label = QLabel("字幕列表")
        title_label.setFont(QFont("Microsoft YaHei", 12, QFont.Bold))
        layout.addWidget(title_label)

        # 循环播放控制区域
        loop_control_layout = self._create_loop_control_layout()
        layout.addLayout(loop_control_layout)

        # 字幕列表
        self.subtitle_list = self._create_subtitle_list()
        layout.addWidget(self.subtitle_list)

        # 按钮布局
        button_layout = self._create_button_layout()
        layout.addLayout(button_layout)
    
    def _create_loop_control_layout(self) -> QHBoxLayout:
        """创建循环播放控制布局
        
        Returns:
            QHBoxLayout: 包含循环模式复选框和选中计数的水平布局
        """
        layout = QHBoxLayout()
        
        self.loop_mode_checkbox = QCheckBox("启用循环播放")
        self.selected_count_label = QLabel("选中：0")
        
        layout.addWidget(self.loop_mode_checkbox)
        layout.addWidget(self.selected_count_label)
        layout.addStretch()
        
        return layout
    
    def _create_subtitle_list(self) -> QListWidget:
        """创建字幕列表控件
        
        Returns:
            QListWidget: 字幕列表控件
        """
        subtitle_list = QListWidget()
        # 设置列表项可检查
        subtitle_list.setSelectionMode(QListWidget.NoSelection)
        # 启用鼠标跟踪，以便捕获itemEntered事件
        subtitle_list.setMouseTracking(True)
        # 启用itemEntered信号
        subtitle_list.setMouseTracking(True)
        return subtitle_list
    
    def _create_button_layout(self) -> QHBoxLayout:
        """创建底部按钮布局
        
        Returns:
            QHBoxLayout: 包含清空标记、保存、加载按钮的水平布局
        """
        layout = QHBoxLayout()

        self.clear_marks_button = QPushButton("清空标记")
        self.clear_marks_button.setFixedHeight(30)
        
        self.save_button = QPushButton("存档")
        self.save_button.setFixedHeight(30)
        
        self.load_button = QPushButton("加载")
        self.load_button.setFixedHeight(30)

        layout.addWidget(self.clear_marks_button)
        layout.addWidget(self.save_button)
        layout.addWidget(self.load_button)

        return layout
    
    def _init_tooltip(self) -> None:
        """初始化自定义工具提示"""
        # 初始化自定义tooltip
        self.tooltip = CustomTooltip(self.parent)
        # 初始化当前悬停的项
        self.current_hover_item: Optional[QListWidgetItem] = None
    
    def _connect_events(self) -> None:
        """连接事件处理函数"""
        # 连接鼠标事件
        self.subtitle_list.viewport().enterEvent = self._handle_enter_event
        self.subtitle_list.viewport().leaveEvent = self._handle_leave_event
        self.subtitle_list.viewport().mouseMoveEvent = self._handle_mouse_move
        self.subtitle_list.itemEntered.connect(self._handle_item_entered)
    
    def _handle_enter_event(self, event) -> None:
        """处理鼠标进入列表区域事件
        
        Args:
            event: 事件对象
        """
        # 当鼠标进入列表区域时，确保tooltip正确显示
        self._update_tooltip_position()
        event.accept()
    
    def _handle_leave_event(self, event) -> None:
        """处理鼠标离开列表区域事件
        
        Args:
            event: 事件对象
        """
        # 当鼠标离开列表区域时，隐藏tooltip
        self.tooltip.hide_tooltip()
        self.current_hover_item = None
        event.accept()
    
    def _handle_mouse_move(self, event) -> None:
        """处理鼠标移动事件，检测鼠标是否离开当前悬停项
        
        Args:
            event: 事件对象
        """
        # 获取当前鼠标位置对应的列表项
        item = self.subtitle_list.itemAt(event.pos())
        
        # 如果鼠标移动到了不同的列表项或离开列表项
        if self.current_hover_item != item:
            # 如果之前有悬停项，隐藏tooltip
            if self.current_hover_item:
                self.tooltip.hide_tooltip()
            
            # 更新当前悬停项
            self.current_hover_item = item
            
            # 如果移动到了新的列表项，显示tooltip
            if item:
                try:
                    index = self.subtitle_list.row(item)
                    if hasattr(self.parent, 'subtitle_manager') and index < len(self.parent.subtitle_manager.subtitles):
                        subtitle = self.parent.subtitle_manager.subtitles[index]
                        # 设置tooltip文本
                        self.tooltip.set_text(subtitle.text)
                        # 更新tooltip位置
                        self._update_tooltip_position()
                except Exception as e:
                    logger.error(f"处理鼠标移动事件错误: {e}", exc_info=True)
        
        event.accept()
    
    def _handle_item_entered(self, item) -> None:
        """处理鼠标进入列表项事件
        
        Args:
            item: 列表项对象
        """
        try:
            index = self.subtitle_list.row(item)
            if hasattr(self.parent, 'subtitle_manager') and index < len(self.parent.subtitle_manager.subtitles):
                subtitle = self.parent.subtitle_manager.subtitles[index]
                # 设置tooltip文本
                self.tooltip.set_text(subtitle.text)
                # 更新当前悬停项
                self.current_hover_item = item
                # 更新tooltip位置
                self._update_tooltip_position()
        except Exception as e:
            logger.error(f"处理列表项进入事件错误: {e}", exc_info=True)
    
    def _update_tooltip_position(self) -> None:
        """更新tooltip位置，确保鼠标指针位于悬浮区域的中间"""
        if self.current_hover_item:
            try:
                # 获取当前列表项的位置
                item_rect = self.subtitle_list.visualItemRect(self.current_hover_item)
                global_pos = self.subtitle_list.viewport().mapToGlobal(item_rect.topLeft())
                
                # 获取当前鼠标位置
                cursor_pos = QCursor.pos()
                
                # 在列表项位置显示tooltip
                self.tooltip.show_at_position(global_pos, cursor_pos)
            except Exception as e:
                logger.error(f"更新tooltip位置错误: {e}", exc_info=True)
    
    def populate_subtitle_list(self, subtitle_manager: SubtitleManager) -> None:
        """填充字幕列表
        
        Args:
            subtitle_manager: 字幕管理器对象
        """
        try:
            self.subtitle_list.clear()
            
            for i, subtitle in enumerate(subtitle_manager.subtitles):
                time_text = f"{format_time(subtitle.start_time)} - {format_time(subtitle.end_time)}"
                text_preview = subtitle.text[:50] + "..." if len(subtitle.text) > 50 else subtitle.text
                item_text = f"{subtitle.index:03d} | {time_text} | {text_preview}"

                item = QListWidgetItem(item_text)
                # 设置多选框状态
                item.setFlags(item.flags() | Qt.ItemIsUserCheckable)
                item.setCheckState(Qt.Checked if subtitle in subtitle_manager.selected_subtitles else Qt.Unchecked)
                # 设置鼠标悬停时显示完整字幕文本
                item.setToolTip(subtitle.text)
                self.subtitle_list.addItem(item)
            
            # 更新选中计数
            self.update_selected_count(subtitle_manager)
            logger.info(f"成功填充字幕列表，共 {len(subtitle_manager.subtitles)} 条字幕")
            
        except Exception as e:
            logger.error(f"填充字幕列表错误: {e}", exc_info=True)
    
    def highlight_current_subtitle(self, index: int, bookmarks: Set[int]) -> None:
        """高亮当前字幕项
        
        Args:
            index: 当前字幕索引
            bookmarks: 书签索引集合
        """
        try:
            for i in range(self.subtitle_list.count()):
                item = self.subtitle_list.item(i)
                if item:
                    # 重置背景色
                    item.setBackground(QBrush(QColor(255, 255, 255)))

                    # 书签显示为红色
                    if i in bookmarks:
                        item.setBackground(QBrush(QColor(255, 200, 200)))

                    # 当前字幕显示为蓝色
                    if i == index:
                        if i in bookmarks:
                            item.setBackground(QBrush(QColor(255, 150, 150)))
                        else:
                            item.setBackground(QBrush(QColor(200, 230, 255)))
                    
        except Exception as e:
            logger.error(f"高亮当前字幕错误: {e}", exc_info=True)
    
    def update_selected_count(self, subtitle_manager: SubtitleManager) -> None:
        """更新选中计数显示
        
        Args:
            subtitle_manager: 字幕管理器对象
        """
        try:
            count = len(subtitle_manager.selected_subtitles)
            self.selected_count_label.setText(f"选中：{count}")
        except Exception as e:
            logger.error(f"更新选中计数错误: {e}", exc_info=True)