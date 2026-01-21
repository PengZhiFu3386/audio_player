class LoopManager:
    """循环管理器，处理字幕循环播放相关功能"""
    
    def __init__(self, main_window):
        self.main_window = main_window
        self.subtitle_manager = main_window.subtitle_manager
        self.right_panel = main_window.right_panel
    
    def get_next_selected_subtitle(self, current_subtitle):
        """从选中的字幕中获取下一个要跳转的字幕"""
        # 对选中字幕按索引排序（仅排序一次）
        sorted_selected = sorted(self.subtitle_manager.selected_subtitles, key=lambda s: s.index)

        index = 0
        # 缓存当前字幕的索引，避免重复属性访问 [4](@ref)
        current_index = current_subtitle.index
        # 遍历查找当前字幕在排序列表中的位置
        for i, subtitle in enumerate(sorted_selected):
            if subtitle.index == current_index:
                # 计算下一个字幕的索引：如果是最后一项则循环到第一项
                index =  (i + 1) % len(sorted_selected)
        return  sorted_selected[index]
    
    def handle_subtitle_selection_change(self, item):
        """处理字幕项选择状态变化（多选框点击）"""
        try:
            index = self.right_panel.subtitle_list.row(item)
            subtitle = self.subtitle_manager.subtitles[index]
            from PyQt5.QtCore import Qt
            if item.checkState() == Qt.Checked:
                self.subtitle_manager.selected_subtitles.add(subtitle)
            else:
                self.subtitle_manager.selected_subtitles.discard(subtitle)
            
            # 更新选中计数
            self.right_panel.update_selected_count(self.subtitle_manager)
            
            # 如果取消所有选择，禁用循环模式
            if not self.subtitle_manager.selected_subtitles and self.subtitle_manager.is_loop_mode:
                self.subtitle_manager.is_loop_mode = False
                self.right_panel.loop_mode_checkbox.setChecked(False)
        except Exception as e:
            from ..utils.helpers import log_error
            log_error(f"处理字幕项变化错误: {e}")
    
    def handle_loop_mode_toggle(self, state):
        """处理循环模式状态变化"""
        from PyQt5.QtCore import Qt
        self.subtitle_manager.is_loop_mode = (state == Qt.Checked)
        
        # 仅在禁用循环模式时清空选中字幕列表
        if not self.subtitle_manager.is_loop_mode:
            # 清除选中状态
            for i in range(self.right_panel.subtitle_list.count()):
                item = self.right_panel.subtitle_list.item(i)
                if item.checkState() == Qt.Checked:
                    item.setCheckState(Qt.Unchecked)
                    subtitle = self.subtitle_manager.subtitles[i]
                    self.subtitle_manager.selected_subtitles.discard(subtitle)
            
            # 清空选中字幕列表
            self.subtitle_manager.selected_subtitles.clear()
            # 重置下一个跳转字幕
            self.subtitle_manager.next_subtitle = None
        
        # 更新选中计数
        self.right_panel.update_selected_count(self.subtitle_manager)
