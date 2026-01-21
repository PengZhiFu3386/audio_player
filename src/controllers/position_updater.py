from ..utils.helpers import log_error, format_time

class PositionUpdater:
    """播放位置更新器，处理播放位置相关功能"""
    
    def __init__(self, main_window):
        self.main_window = main_window
        self.audio_engine = main_window.audio_engine
        self.subtitle_manager = main_window.subtitle_manager
        self.subtitle_loop_manager = main_window.subtitle_loop_manager
        self.left_panel = main_window.left_panel
        self.right_panel = main_window.right_panel
    
    def update_playback_position(self):
        """更新播放位置"""
        try:
            current_pos = self.audio_engine.get_position()
            total_duration = self.audio_engine.total_duration

            self._update_progress_display(current_pos, total_duration)
            self._update_subtitle_display(current_pos)
            self._handle_selected_subtitles_loop(current_pos)

        except Exception as e:
            log_error(f"更新播放位置错误: {e}")
    
    def _update_progress_display(self, current_pos, total_duration):
        """更新进度条和时间显示"""
        # 更新进度条
        if total_duration > 0 and not self.left_panel.progress_slider.isSliderDown():
            progress = int((current_pos / total_duration) * 1000)
            self.left_panel.progress_slider.setValue(progress)

        # 更新时间显示
        self.left_panel.current_time_label.setText(format_time(current_pos))
        self.left_panel.total_time_label.setText(format_time(total_duration))
    
    def _update_subtitle_display(self, current_pos):
        """更新当前字幕显示和列表高亮"""
        # 使用subtitle_manager的get_current_subtitle方法获取当前字幕
        current_subtitle, current_index = self.subtitle_manager.get_current_subtitle(current_pos)

        if current_subtitle:
            self.left_panel.current_subtitle_label.setText(current_subtitle.text)
        else:
            self.left_panel.current_subtitle_label.setText("")

        # 更新列表高亮
        self.right_panel.highlight_current_subtitle(current_index, self.subtitle_manager.bookmarks)
    
    def _handle_selected_subtitles_loop(self, current_pos):
        """处理多选字幕循环播放逻辑"""
        # 多选字幕循环播放逻辑
        if self.subtitle_manager.is_loop_mode and self.subtitle_manager.selected_subtitles:
            # 更新选中字幕的时间段信息
            self.subtitle_loop_manager.set_selected_subtitles(self.subtitle_manager.selected_subtitles)
            
            # 判断当前时间是否在选中的时间段内
            if not self.subtitle_loop_manager.is_time_in_selected_range(current_pos):
                # 计算下一个需要跳转的时间
                next_jump_time = self.subtitle_loop_manager.get_next_jump_time(current_pos)
                self.main_window.playback_controller.handle_smart_jump_to_time(next_jump_time)
