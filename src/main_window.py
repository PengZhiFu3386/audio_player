# 标准库导入
import os

# 第三方库导入
from PyQt5.QtCore import QTimer
from PyQt5.QtWidgets import QMainWindow, QMessageBox

# 本地模块导入
from .utils.helpers import get_file_basename, log_error

# 项目核心模块导入
from .service_registry import ServiceRegistry


class LanguageLearningPlayer(QMainWindow):
    """语言学习播放器主窗口"""

    def __init__(self):
        """初始化主窗口
        
        初始化播放器的所有组件，包括：
        - 管理器（配置、字幕、音频引擎、事件处理）
        - UI组件
        - 控制器
        - 定时器和信号连接
        - 应用设置
        """
        try:
            super().__init__()
            print("开始初始化播放器...")

            # 初始化状态变量
            self.marking_start_time = None  # 标记开始时间
            self.is_marking = False  # 是否正在标记

            # 初始化服务注册器
            self.service_registry = ServiceRegistry()
            self.service_registry.set_main_window(self)
            
            # 先初始化核心服务（无需UI依赖）
            self.config_manager = self.service_registry.get_service('config_manager')
            self.subtitle_manager = self.service_registry.get_service('subtitle_manager')
            self.audio_engine = self.service_registry.get_service('audio_engine')
            
            # 初始化UI（创建左右面板）
            self.ui_initializer = self.service_registry.get_service('ui_initializer')
            self.init_ui()
            
            # 初始化所有控制器（需要访问UI面板）
            self.bookmark_manager = self.service_registry.get_service('bookmark_manager')
            self.loop_manager = self.service_registry.get_service('loop_manager')
            self.playback_controller = self.service_registry.get_service('playback_controller')
            self.event_handler = self.service_registry.get_service('event_handler')
            self.subtitle_loop_manager = self.service_registry.get_service('subtitle_loop_manager')
            self.position_updater = self.service_registry.get_service('position_updater')
            
            # 初始化信号和事件相关组件
            self.signal_manager = self.service_registry.get_service('signal_manager')
            self.event_coordinator = self.service_registry.get_service('event_coordinator')
            
            # 设置定时器和信号连接
            self.setup_timers()
            self.setup_connections()

            # 加载应用设置
            self.load_settings()

            print("播放器初始化完成")

        except Exception as e:
            log_error(f"初始化错误: {e}")
    
    # ------------------------------
    # UI 初始化和设置
    # ------------------------------
    
    def init_ui(self):
        """初始化用户界面
        
        调用UI初始化器完成UI组件的初始化
        """
        self.ui_initializer.init_ui()

    def setup_timers(self):
        """设置定时器
        
        创建并配置播放位置更新定时器，用于定期更新播放进度条和当前字幕
        - 定时器间隔：30毫秒
        - 连接到位置更新控制器的update_playback_position方法
        """
        self.playback_timer = QTimer()
        self.playback_timer.timeout.connect(self.position_updater.update_playback_position)
        self.playback_timer.start(50)

    def setup_connections(self):
        """设置信号连接
        
        调用信号管理器完成所有UI组件的信号连接
        """
        self.signal_manager.setup_connections()

    # ------------------------------
    # 事件处理
    # ------------------------------
    
    def eventFilter(self, obj, event):
        """事件过滤器
        
        处理UI组件的事件，特别是键盘事件
        - 委托给事件协调器处理
        
        Args:
            obj: 事件对象
            event: 事件类型
            
        Returns:
            bool: 如果事件被处理，返回True，否则返回False
        """
        return self.event_coordinator.eventFilter(obj, event)

    def keyPressEvent(self, event):
        """键盘按下事件
        
        处理主窗口的键盘事件，委托给事件协调器处理
        
        Args:
            event: 键盘事件对象
        """
        self.event_coordinator.keyPressEvent(event)

    # ------------------------------
    # 音频文件操作
    # ------------------------------
    
    def open_audio_file(self):
        """打开音频文件
        
        打开文件对话框，选择音频文件，然后委托给事件处理器处理
        """
        self.event_handler.handle_open_file()

    def load_audio_file(self, file_path):
        """加载音频文件
        
        加载指定路径的音频文件，并尝试加载对应的字幕文件
        
        Args:
            file_path: 音频文件路径
        """
        if self.audio_engine.load_audio(file_path):
            # 更新UI显示
            self.left_panel.file_title_label.setText(
                f"已加载: {get_file_basename(file_path)}"
            )

            # 尝试加载对应的字幕文件
            srt_path = file_path.rsplit('.', 1)[0] + '.srt'
            if os.path.exists(srt_path):
                self.load_subtitle_file(srt_path)
            else:
                self.left_panel.current_subtitle_label.setText(
                    "音频加载完成，点击播放开始学习"
                )

            # 重置播放按钮状态
            self.left_panel.play_pause_button.setText("播放")
        else:
            # 显示错误提示
            QMessageBox.warning(self, "错误", "音频文件加载失败")

    def load_subtitle_file(self, srt_path):
        """加载字幕文件
        
        加载指定路径的字幕文件，并更新UI显示
        
        Args:
            srt_path: 字幕文件路径
        """
        if self.subtitle_manager.parse_srt(srt_path):
            # 更新字幕列表
            self.right_panel.populate_subtitle_list(self.subtitle_manager)
            # 更新状态提示
            self.left_panel.current_subtitle_label.setText(
                "字幕加载完成，点击播放开始学习"
            )
        else:
            # 显示错误提示
            self.left_panel.current_subtitle_label.setText("字幕加载失败")

    # ------------------------------
    # 关闭事件处理
    # ------------------------------
    
    def save_settings(self):
        """保存应用程序设置
        
        保存当前音量设置到配置文件
        """
        volume = self.left_panel.volume_slider.value()
        self.config_manager.set_volume(volume)
        self.config_manager.save_settings()
    
    # ------------------------------
    # 应用设置
    # ------------------------------
    
    def load_settings(self):
        """加载应用程序设置
        
        从配置文件中加载应用设置，主要是音量设置
        - 加载保存的音量值
        - 更新音量滑块位置
        - 设置音频引擎的音量
        """
        volume = self.config_manager.get_volume()
        self.left_panel.volume_slider.setValue(volume)
        self.audio_engine.set_volume(volume)

    def toggle_play_pause(self):
        """切换播放/暂停状态
        
        委托给播放控制器处理播放/暂停操作
        """
        self.playback_controller.toggle_play_pause()
    
    def update_playback_position(self):
        """更新播放位置
        
        委托给位置更新控制器处理播放位置更新
        """
        self.position_updater.update_playback_position()
    
    def mark_current_subtitle(self):
        """标记当前字幕
        
        将当前播放位置的字幕添加到书签
        """
        # 委托给书签控制器处理标记操作
        self.bookmark_manager.mark_current_subtitle()
    
    def closeEvent(self, event):
        """关闭事件
        
        处理窗口关闭事件，保存应用设置
        - 保存当前音量设置到配置文件
        - 调用父类的closeEvent方法
        
        Args:
            event: 关闭事件对象
        """
        # 保存当前音量设置
        self.save_settings()
        # 调用父类方法处理关闭事件
        super().closeEvent(event)