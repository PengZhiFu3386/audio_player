from injector import inject

class SubtitleLoopManager:
    """字幕循环管理器 - 处理多选字幕的循环播放逻辑"""
    
    @inject
    def __init__(self):
        """初始化字幕循环管理器"""
        # 内部存储合并后的时间段列表，每个元素为(start_time, end_time)元组
        self.merged_ranges = []
    
    def set_selected_subtitles(self, selected_subtitles):
        """设置选中的字幕并合并时间段
        
        Args:
            selected_subtitles: 选中的字幕列表，每个字幕应包含start_time和end_time属性
        """
        # 提取所有时间段并按开始时间排序
        ranges = [(subtitle.start_time, subtitle.end_time) for subtitle in selected_subtitles]
        sorted_ranges = sorted(ranges, key=lambda x: x[0])
        
        # 执行合并操作
        self.merged_ranges = self._merge_overlapping_ranges(sorted_ranges)
    
    def _merge_overlapping_ranges(self, ranges):
        """合并重叠或相邻的时间段
        
        Args:
            ranges: 已排序的时间段列表，每个元素为(start_time, end_time)元组
            
        Returns:
            合并后的时间段列表，保持非重叠、有序状态
        """
        if not ranges:
            return []
        
        merged = [ranges[0]]
        
        for current in ranges[1:]:
            last = merged[-1]
            
            # 检查是否重叠或相邻
            if current[0] <= last[1]:
                # 合并时间段，取最大的结束时间
                new_start = last[0]
                new_end = max(last[1], current[1])
                merged[-1] = (new_start, new_end)
            else:
                # 不重叠，添加到结果
                merged.append(current)
        
        return merged
    
    def is_time_in_selected_range(self, current_time):
        """判断当前播放时刻是否处于任何选中的时间段内
        
        Args:
            current_time: 当前播放时间（毫秒）
            
        Returns:
            bool: 当前时间是否在选中时间段内
        """
        for start_time, end_time in self.merged_ranges:
            if start_time <= current_time <= end_time:
                return True
        return False
    
    def get_next_jump_time(self, current_time):
        """计算并返回下一个需要跳转的时间段的开始时间
        
        Args:
            current_time: 当前播放时间（毫秒）
            
        Returns:
            float: 下一个需要跳转的时间段的开始时间
            环形循环逻辑：如果当前时间在所有时间段之后，返回第一个时间段的开始时间
        """
        if not self.merged_ranges:
            return 0
        
        # 查找第一个开始时间大于当前时间的时间段
        for start_time, _ in self.merged_ranges:
            if start_time > current_time:
                return start_time
        
        # 如果当前时间在所有时间段之后，循环跳转到第一个时间段
        return self.merged_ranges[0][0]
    
    def get_merged_ranges(self):
        """获取合并后的时间段列表（只读）
        
        Returns:
            list: 合并后的时间段列表，每个元素为(start_time, end_time)元组
        """
        return self.merged_ranges.copy()
    
    def add_range(self, start_time, end_time):
        """添加单个时间段并自动合并
        
        Args:
            start_time: 时间段开始时间（毫秒）
            end_time: 时间段结束时间（毫秒）
        """
        # 创建一个临时的字幕对象模拟
        class TempSubtitle:
            def __init__(self, start, end):
                self.start_time = start
                self.end_time = end
        
        # 将现有的合并时间段转换为TempSubtitle对象
        existing_subtitles = [TempSubtitle(range[0], range[1]) for range in self.merged_ranges]
        # 添加新的时间段
        new_subtitle = TempSubtitle(start_time, end_time)
        # 调用set_selected_subtitles方法
        self.set_selected_subtitles(existing_subtitles + [new_subtitle])
    
    def clear_ranges(self):
        """清空所有选中的时间段"""
        self.merged_ranges = []
