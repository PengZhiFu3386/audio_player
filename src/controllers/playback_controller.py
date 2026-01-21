import time
from ..utils.helpers import log_error, safe_execute

class PlaybackController:
    """播放控制器，处理音频播放相关功能"""
    
    def __init__(self, main_window):
        self.main_window = main_window
        self.audio_engine = main_window.audio_engine
        self.subtitle_manager = main_window.subtitle_manager
        self.loop_manager = main_window.loop_manager
        self.left_panel = main_window.left_panel
        self.last_jump_time = 0
        # position_updater将在需要使用时从main_window获取，解决初始化顺序问题
    
    def toggle_play_pause(self):
        """播放/暂停功能"""
        
        def _toggle():
            if not self.audio_engine.audio_loaded:
                from PyQt5.QtWidgets import QMessageBox
                QMessageBox.information(self.main_window, "提示", "请先加载音频文件")
                return

            if self.audio_engine.is_playing:
                self.audio_engine.pause()
                self.left_panel.play_pause_button.setText("播放")
            else:
                if self.audio_engine.play():
                    self.left_panel.play_pause_button.setText("暂停")
                else:
                    from PyQt5.QtWidgets import QMessageBox
                    QMessageBox.warning(self.main_window, "错误", "播放失败")

        safe_execute(_toggle, "播放控制错误")
    
    def stop_audio(self):
        """停止音频播放"""
        self.audio_engine.stop()
        self.left_panel.play_pause_button.setText("播放")
        self.left_panel.current_subtitle_label.setText("播放已停止")
    
    def _can_jump(self):
        """检查是否可以执行跳转操作（防重复跳转）"""
        current_machine_time = time.time()
        if current_machine_time - self.last_jump_time < 1:
            return False
        self.last_jump_time = current_machine_time
        return True
    
    def handle_smart_jump(self, next_subtitle):
        """处理智能跳转逻辑 - 根据字幕对象"""
        try:
            if not self._can_jump():
                return
            
            # 执行跳转操作
            self.audio_engine.seek(next_subtitle.start_time)
            
            # 更新字幕管理器的下一个跳转字幕
            self.subtitle_manager.next_subtitle = self.loop_manager.get_next_selected_subtitle(next_subtitle)
            
            # 手动更新播放位置和界面，确保同步
            self.main_window.position_updater.update_playback_position()

        except Exception as e:
            log_error(f"智能跳转错误: {e}")
    
    def handle_smart_jump_to_time(self, jump_time):
        """处理智能跳转逻辑 - 根据时间点"""
        try:
            if not self._can_jump():
                return
            
            # 执行跳转操作
            self.audio_engine.seek(jump_time)
            
            # 手动更新播放位置和界面，确保同步
            self.main_window.position_updater.update_playback_position()
            
        except Exception as e:
            log_error(f"智能跳转到时间错误: {e}")
