from typing import List, Optional, Tuple, Set
import logging

from .subtitle import SubtitleItem
from .subtitle_parser import SubtitleParser
from .subtitle_optimizer import SubtitleOptimizer
from .bookmark_manager import BookmarkManager

logger = logging.getLogger(__name__)

class SubtitleManager:
    """字幕管理器，负责字幕的核心管理功能"""

    def __init__(self):
        self.subtitles: List[SubtitleItem] = []
        self.next_subtitle: Optional[SubtitleItem] = None  # 下一个要跳转的字幕
        self.selected_subtitles: Set[SubtitleItem] = set()  # 存储选中的SubtitleItem对象
        self.is_loop_mode: bool = False  # 循环模式状态
        
        # 初始化组件
        self.parser = SubtitleParser()
        self.optimizer = SubtitleOptimizer()
        self.bookmark_manager = BookmarkManager()

    def parse_srt(self, srt_path: str) -> bool:
        """解析SRT文件并加载字幕
        
        Args:
            srt_path: SRT文件路径
            
        Returns:
            bool: 解析成功返回True，失败返回False
        """
        subtitles = self.parser.parse_srt(srt_path)
        if subtitles:
            self.subtitles = subtitles
            # 自动优化字幕，合并所有空白时间段
            self.optimize_subtitles()
            return True
        return False

    def get_current_subtitle(self, current_time: int) -> Tuple[Optional[SubtitleItem], int]:
        """根据当前时间获取字幕
        
        Args:
            current_time: 当前时间(毫秒)
            
        Returns:
            Tuple[Optional[SubtitleItem], int]: (当前字幕对象, 字幕索引)，未找到返回(None, -1)
        """
        # 使用二分查找优化性能
        left, right = 0, len(self.subtitles) - 1
        while left <= right:
            mid = (left + right) // 2
            subtitle = self.subtitles[mid]
            if subtitle.start_time <= current_time < subtitle.end_time:
                return subtitle, mid
            elif current_time < subtitle.start_time:
                right = mid - 1
            else:
                left = mid + 1

        # 没有找到匹配的字幕，返回None和-1
        return None, -1

    def optimize_subtitles(self) -> None:
        """优化字幕，合并所有相邻字幕之间的空白时间段"""
        if self.subtitles:
            self.subtitles = self.optimizer.optimize_subtitles(self.subtitles)

    def add_bookmark(self, timestamp: Optional[int] = None, subtitle_index: Optional[int] = None) -> None:
        """添加书签
        
        Args:
            timestamp: 时间戳(毫秒)
            subtitle_index: 字幕索引
        """
        self.bookmark_manager.add_bookmark(timestamp, subtitle_index, self.subtitles)

    def clear_bookmarks(self) -> None:
        """清空书签"""
        self.bookmark_manager.clear_bookmarks()

    def save_bookmarks(self, file_path: str) -> bool:
        """保存书签到文件
        
        Args:
            file_path: 书签文件路径
            
        Returns:
            bool: 保存成功返回True，失败返回False
        """
        return self.bookmark_manager.save_bookmarks(file_path, self.subtitles)

    def load_bookmarks(self, file_path: str) -> bool:
        """从文件加载书签
        
        Args:
            file_path: 书签文件路径
            
        Returns:
            bool: 加载成功返回True，失败返回False
        """
        return self.bookmark_manager.load_bookmarks(file_path, self.subtitles)

    @property
    def bookmarks(self):
        """获取书签集合"""
        return self.bookmark_manager.bookmarks

    def save_optimized_srt(self, file_path: str) -> bool:
        """保存优化后的字幕到SRT文件
        
        Args:
            file_path: SRT文件路径
            
        Returns:
            bool: 保存成功返回True，失败返回False
        """
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                for i, subtitle in enumerate(self.subtitles):
                    # 写入字幕块
                    f.write(f"{i+1}\n")
                    start_time_str = self.parser.format_ms_to_srt_time(subtitle.start_time)
                    end_time_str = self.parser.format_ms_to_srt_time(subtitle.end_time)
                    f.write(f"{start_time_str} --> {end_time_str}\n")
                    f.write(f"{subtitle.text}\n\n")
            logger.info(f"成功保存优化后的字幕到 {file_path}")
            return True
        except FileNotFoundError:
            logger.error(f"SRT文件路径不存在: {file_path}")
            return False
        except PermissionError:
            logger.error(f"没有权限写入SRT文件: {file_path}")
            return False
        except Exception as e:
            logger.error(f"保存优化后字幕错误: {e}", exc_info=True)
            return False
