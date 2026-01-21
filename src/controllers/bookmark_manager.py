import os
from ..utils.helpers import log_error, generate_timestamp_filename, get_file_basename

class BookmarkManager:
    """书签管理器，处理书签相关功能"""
    
    def __init__(self, main_window):
        self.main_window = main_window
        self.subtitle_manager = main_window.subtitle_manager
        self.right_panel = main_window.right_panel
        self.audio_engine = main_window.audio_engine
    
    def mark_current_subtitle(self):
        """标记当前字幕"""
        try:
            current_pos = self.audio_engine.get_position()
            current_subtitle, current_index = self.subtitle_manager.get_current_subtitle(current_pos)

            if current_index != -1:
                self.subtitle_manager.bookmarks.add(current_index)

            self.right_panel.populate_subtitle_list(self.subtitle_manager)
            self.main_window.position_updater.update_playback_position()

        except Exception as e:
            log_error(f"标记错误: {e}")
    
    def clear_bookmarks(self):
        """清空书签"""
        self.subtitle_manager.clear_bookmarks()
        self.right_panel.populate_subtitle_list(self.subtitle_manager)
    
    def save_bookmarks(self):
        """保存书签"""
        if not hasattr(self.audio_engine, 'current_audio') or not self.audio_engine.current_audio:
            from PyQt5.QtWidgets import QMessageBox
            QMessageBox.warning(self.main_window, "警告", "请先加载音频文件")
            return

        audio_dir = os.path.dirname(self.audio_engine.current_audio)
        base_name = get_file_basename(self.audio_engine.current_audio).rsplit('.', 1)[0]
        file_name = generate_timestamp_filename(base_name)

        from PyQt5.QtWidgets import QFileDialog
        file_path, _ = QFileDialog.getSaveFileName(
            self.main_window, "保存书签", os.path.join(audio_dir, file_name), "书签文件 (*.save)"
        )

        if file_path:
            if self.subtitle_manager.save_bookmarks(file_path):
                from PyQt5.QtWidgets import QMessageBox
                QMessageBox.information(self.main_window, "成功", "书签保存成功")
            else:
                from PyQt5.QtWidgets import QMessageBox
                QMessageBox.warning(self.main_window, "错误", "书签保存失败")
    
    def load_bookmarks(self):
        """加载书签"""
        from PyQt5.QtWidgets import QFileDialog
        file_path, _ = QFileDialog.getOpenFileName(
            self.main_window, "加载书签", "", "书签文件 (*.save)"
        )

        if file_path and self.subtitle_manager.load_bookmarks(file_path):
            self.right_panel.populate_subtitle_list(self.subtitle_manager)
            from PyQt5.QtWidgets import QMessageBox
            QMessageBox.information(self.main_window, "成功", "书签加载成功")
