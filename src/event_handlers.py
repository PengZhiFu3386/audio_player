import os

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QFileDialog
from .utils.helpers import log_error, get_file_directory, validate_file_path


class EventHandler:
    """事件处理器"""

    def __init__(self, main_window):
        self.main_window = main_window

    def handle_key_press(self, event):
        """键盘按下事件处理"""
        if event.key() == Qt.Key_Period:
            self.main_window.mark_current_subtitle()
            event.accept()
        elif event.key() == Qt.Key_Space:
            self.main_window.toggle_play_pause()
            event.accept()
        else:
            event.ignore()

    def handle_subtitle_click(self, item):
        """字幕项点击事件处理"""
        try:
            # 检查必要的组件是否存在
            if not hasattr(self.main_window, 'right_panel') or not hasattr(self.main_window.right_panel, 'subtitle_list'):
                log_error("跳转错误: 右侧面板或字幕列表不存在")
                return
            
            if not hasattr(self.main_window, 'subtitle_manager') or not hasattr(self.main_window.subtitle_manager, 'subtitles'):
                log_error("跳转错误: 字幕管理器或字幕列表不存在")
                return
            
            if not hasattr(self.main_window, 'audio_engine'):
                log_error("跳转错误: 音频引擎不存在")
                return
            
            # 检查字幕列表是否为空
            if not self.main_window.subtitle_manager.subtitles:
                log_error("跳转错误: 字幕列表为空")
                return
            
            # 获取点击的列表项的行索引
            index = self.main_window.right_panel.subtitle_list.row(item)
            
            # 检查索引是否有效
            if 0 <= index < len(self.main_window.subtitle_manager.subtitles):
                subtitle = self.main_window.subtitle_manager.subtitles[index]
                
                # 检查音频是否已加载
                if not self.main_window.audio_engine.audio_loaded:
                    log_error("跳转错误: 音频未加载")
                    return
                
                self.main_window.audio_engine.seek(subtitle.start_time)

            # 检查播放状态和UI组件
            if not self.main_window.audio_engine.is_playing:
                # 检查音频是否已加载
                if not self.main_window.audio_engine.audio_loaded:
                    log_error("跳转错误: 音频未加载")
                    return
                
                self.main_window.audio_engine.play()
                
                # 检查left_panel和play_pause_button是否存在
                if hasattr(self.main_window, 'left_panel') and hasattr(self.main_window.left_panel, 'play_pause_button'):
                    self.main_window.left_panel.play_pause_button.setText("暂停")

                self.main_window.setFocus()
                self.main_window.update_playback_position()

        except Exception as e:
            log_error(f"跳转错误: {e}")

    def handle_progress_slider_release(self):
        """进度条释放事件处理"""
        if self.main_window.audio_engine.total_duration > 0:
            position = self.main_window.left_panel.progress_slider.value()
            new_position = int((position / 1000) * self.main_window.audio_engine.total_duration)
            self.main_window.audio_engine.seek(new_position)

    def handle_open_file(self):
        """打开文件事件处理"""
        recent_path = self.main_window.config_manager.get_recent_path()
        if not recent_path or not validate_file_path(recent_path):
            recent_path = os.path.expanduser("~")

        file_path, _ = QFileDialog.getOpenFileName(
            self.main_window, "选择音频文件", recent_path, "音频文件 (*.mp3 *.wav)"
        )

        if file_path:
            file_dir = get_file_directory(file_path)
            self.main_window.config_manager.set_recent_path(file_dir)
            self.main_window.load_audio_file(file_path)