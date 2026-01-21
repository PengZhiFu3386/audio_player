from typing import Set, Optional, List
from datetime import datetime
import json
import logging

from .subtitle import SubtitleItem

logger = logging.getLogger(__name__)

class BookmarkManager:
    """书签管理器，负责数据层面的书签管理"""

    def __init__(self):
        self.bookmarks: Set[int] = set()  # 存储字幕索引

    def add_bookmark(self, timestamp: Optional[int] = None, subtitle_index: Optional[int] = None, subtitle_list: Optional[List[SubtitleItem]] = None) -> None:
        """添加书签
        
        Args:
            timestamp: 时间戳(毫秒)
            subtitle_index: 字幕索引
            subtitle_list: 字幕列表，用于根据时间戳查找字幕索引
        """
        if subtitle_index is not None:
            if subtitle_list is None or 0 <= subtitle_index < len(subtitle_list):
                self.bookmarks.add(subtitle_index)
                logger.info(f"添加书签: 字幕索引 {subtitle_index}")
        elif timestamp is not None and subtitle_list is not None:
            # 根据时间戳查找字幕索引
            from .subtitle_manager import SubtitleManager
            subtitle_manager = SubtitleManager()
            # 临时设置字幕列表
            original_subtitles = subtitle_manager.subtitles
            subtitle_manager.subtitles = subtitle_list
            _, index = subtitle_manager.get_current_subtitle(timestamp)
            # 恢复原始字幕列表
            subtitle_manager.subtitles = original_subtitles
            
            if index != -1:
                self.bookmarks.add(index)
                logger.info(f"添加书签: 时间戳 {timestamp}，字幕索引 {index}")

    def remove_bookmark(self, subtitle_index: int) -> None:
        """移除书签
        
        Args:
            subtitle_index: 字幕索引
        """
        if subtitle_index in self.bookmarks:
            self.bookmarks.remove(subtitle_index)
            logger.info(f"移除书签: 字幕索引 {subtitle_index}")

    def clear_bookmarks(self) -> None:
        """清空书签"""
        self.bookmarks.clear()
        logger.info("清空所有书签")

    def save_bookmarks(self, file_path: str, subtitle_list: List[SubtitleItem]) -> bool:
        """保存书签到文件
        
        Args:
            file_path: 书签文件路径
            subtitle_list: 字幕列表，用于获取书签对应的时间戳
            
        Returns:
            bool: 保存成功返回True，失败返回False
        """
        try:
            data = {
                'timestamps': [subtitle_list[i].start_time for i in sorted(self.bookmarks)],
                'metadata': {
                    'created': datetime.now().isoformat(),
                    'total_subtitles': len(subtitle_list),
                    'bookmark_count': len(self.bookmarks)
                }
            }
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            logger.info(f"成功保存 {len(self.bookmarks)} 个书签到 {file_path}")
            return True
        except FileNotFoundError:
            logger.error(f"书签文件路径不存在: {file_path}")
            return False
        except PermissionError:
            logger.error(f"没有权限写入书签文件: {file_path}")
            return False
        except Exception as e:
            logger.error(f"保存书签错误: {e}", exc_info=True)
            return False

    def load_bookmarks(self, file_path: str, subtitle_list: List[SubtitleItem]) -> bool:
        """从文件加载书签
        
        Args:
            file_path: 书签文件路径
            subtitle_list: 字幕列表，用于根据时间戳查找字幕索引
            
        Returns:
            bool: 加载成功返回True，失败返回False
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            self.bookmarks.clear()
            bookmark_count = 0

            # 根据时间戳查找字幕索引
            from .subtitle_manager import SubtitleManager
            subtitle_manager = SubtitleManager()
            # 临时设置字幕列表
            original_subtitles = subtitle_manager.subtitles
            subtitle_manager.subtitles = subtitle_list
            
            for timestamp in data.get('timestamps', []):
                _, index = subtitle_manager.get_current_subtitle(timestamp)
                if index != -1:
                    self.bookmarks.add(index)
                    bookmark_count += 1
            
            # 恢复原始字幕列表
            subtitle_manager.subtitles = original_subtitles

            logger.info(f"成功从 {file_path} 加载 {bookmark_count} 个书签")
            return True
        except FileNotFoundError:
            logger.error(f"书签文件不存在: {file_path}")
            return False
        except json.JSONDecodeError:
            logger.error(f"书签文件格式错误: {file_path}")
            return False
        except Exception as e:
            logger.error(f"加载书签错误: {e}", exc_info=True)
            return False
