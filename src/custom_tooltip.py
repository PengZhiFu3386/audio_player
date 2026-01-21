from PyQt5.QtWidgets import QLabel, QWidget
from PyQt5.QtCore import Qt, QPoint
from PyQt5.QtGui import QFont, QColor, QPalette

class CustomTooltip(QWidget):
    """自定义悬浮提示框"""
    
    def __init__(self, parent=None):
        super().__init__(parent, Qt.ToolTip | Qt.FramelessWindowHint | Qt.NoDropShadowWindowHint)
        self.setAutoFillBackground(True)
        
        # 设置背景和文字颜色
        palette = self.palette()
        palette.setColor(QPalette.Background, QColor(255, 255, 255))
        palette.setColor(QPalette.WindowText, QColor(0, 0, 0))
        self.setPalette(palette)
        
        # 设置边框
        self.setStyleSheet("border: 1px solid #CCCCCC; border-radius: 4px;")
        
        # 创建标签用于显示文本
        self.label = QLabel(self)
        self.label.setWordWrap(True)  # 自动换行
        self.label.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        
        # 设置字体
        font = QFont("Microsoft YaHei", 12, QFont.Bold)  # 增大字体并加粗
        self.label.setFont(font)
        
        # 设置最大宽度，防止tooltip过宽
        self.max_width = 400
        
        # 隐藏窗口
        self.hide()
    
    def set_text(self, text):
        """设置提示文本"""
        self.label.setText(text)
        self.label.adjustSize()
        
        # 限制最大宽度
        width = min(self.label.width(), self.max_width)
        self.label.setFixedWidth(width)
        self.label.adjustSize()
        
        # 获取边距
        margins = self.label.contentsMargins()
        
        # 调整窗口大小，加上边距
        self.resize(self.label.width() + margins.left() + margins.right(), 
                    self.label.height() + margins.top() + margins.bottom())
    
    def show_at_position(self, pos, cursor_pos):
        """在指定位置显示tooltip，确保鼠标指针位于悬浮区域的中间"""
        # 计算tooltip的中心位置
        tooltip_center = pos + QPoint(self.width() // 2, self.height() // 2)
        
        # 计算鼠标指针到tooltip中心的偏移量
        offset_x = cursor_pos.x() - tooltip_center.x()
        offset_y = cursor_pos.y() - tooltip_center.y()
        
        # 调整tooltip位置，使鼠标指针位于中间
        new_pos = pos - QPoint(offset_x, offset_y)
        
        # 确保tooltip不会超出屏幕
        screen = self.screen().geometry()
        if new_pos.x() < 0:
            new_pos.setX(0)
        if new_pos.y() < 0:
            new_pos.setY(0)
        if new_pos.x() + self.width() > screen.width():
            new_pos.setX(screen.width() - self.width())
        if new_pos.y() + self.height() > screen.height():
            new_pos.setY(screen.height() - self.height())
        
        self.move(new_pos)
        self.show()
    
    def hide_tooltip(self):
        """隐藏tooltip"""
        self.hide()