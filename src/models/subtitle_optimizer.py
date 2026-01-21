from typing import List
import logging

from .subtitle import SubtitleItem

logger = logging.getLogger(__name__)

class SubtitleOptimizer:
    """字幕优化器，负责字幕的优化处理"""

    def optimize_subtitles(self, subtitles: List[SubtitleItem]) -> List[SubtitleItem]:
        """优化字幕，合并所有相邻字幕之间的空白时间段
        
        该方法会：
        1. 遍历整个字幕列表，识别所有空白时间段
        2. 合并所有相邻字幕之间的空白，确保播放过程中无间隙
        3. 生成连续流畅的字幕时间轴
        
        Args:
            subtitles: 原始字幕列表
            
        Returns:
            List[SubtitleItem]: 优化后的字幕列表
        """
        if len(subtitles) < 2:
            return subtitles
        
        # 创建优化后的字幕列表
        optimized: List[SubtitleItem] = [subtitles[0]]
        
        # 遍历所有字幕，合并空白时间段
        for current_subtitle in subtitles[1:]:
            # 获取前一个优化后的字幕
            prev_subtitle = optimized[-1]
            
            # 计算当前字幕与前一个字幕之间的时间差
            gap = current_subtitle.start_time - prev_subtitle.end_time
            
            # 如果存在空白时间段，合并到前一个字幕
            if gap > 0:
                # 将当前字幕的开始时间作为前一个字幕的结束时间
                merged_subtitle = SubtitleItem(
                    prev_subtitle.index, 
                    prev_subtitle.start_time, 
                    current_subtitle.start_time, 
                    prev_subtitle.text
                )
                # 更新优化列表中的前一个字幕
                optimized[-1] = merged_subtitle
            
            # 添加当前字幕到优化列表
            optimized.append(current_subtitle)
        
        logger.info(f"优化字幕完成，优化前 {len(subtitles)} 条，优化后 {len(optimized)} 条")
        return optimized
