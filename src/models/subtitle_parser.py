import re
from typing import List, Optional, Tuple
import logging

from .subtitle import SubtitleItem

logger = logging.getLogger(__name__)

class SubtitleParser:
    """字幕解析器，负责SRT文件的解析和时间格式转换"""

    def parse_srt(self, srt_path: str) -> List[SubtitleItem]:
        """解析SRT文件并返回字幕列表
        
        Args:
            srt_path: SRT文件路径
            
        Returns:
            List[SubtitleItem]: 解析后的字幕列表，解析失败返回空列表
        """
        subtitles = []
        try:
            with open(srt_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # SRT格式解析
            blocks = content.strip().split('\n\n')
            for block in blocks:
                lines = block.strip().split('\n')
                if len(lines) >= 3:
                    index = int(lines[0])
                    time_range = lines[1]
                    text = '\n'.join(lines[2:])

                    # 解析时间格式 (00:00:01,234 --> 00:00:04,567)
                    start_time, end_time = self._parse_time_range(time_range)
                    if start_time is not None and end_time is not None:
                        subtitle = SubtitleItem(index, start_time, end_time, text)
                        subtitles.append(subtitle)

            subtitles.sort(key=lambda x: x.start_time)
            logger.info(f"成功解析SRT文件，加载了 {len(subtitles)} 条字幕")
            return subtitles
        except FileNotFoundError:
            logger.error(f"SRT文件不存在: {srt_path}")
            return []
        except PermissionError:
            logger.error(f"没有权限访问SRT文件: {srt_path}")
            return []
        except Exception as e:
            logger.error(f"SRT解析错误: {e}", exc_info=True)
            return []

    def _parse_time_range(self, time_range: str) -> Tuple[Optional[int], Optional[int]]:
        """解析SRT时间范围字符串
        
        Args:
            time_range: 时间范围字符串，格式如 "00:00:01,234 --> 00:00:04,567"
            
        Returns:
            Tuple[Optional[int], Optional[int]]: (开始时间(毫秒), 结束时间(毫秒))，解析失败返回(None, None)
        """
        time_match = re.match(r'^(\d+):(\d+):(\d+),(\d+)\s*-->\s*(\d+):(\d+):(\d+),(\d+)$', time_range)
        if time_match:
            start_h, start_m, start_s, start_ms = map(int, time_match.groups()[:4])
            end_h, end_m, end_s, end_ms = map(int, time_match.groups()[4:])

            start_time = start_h * 3600000 + start_m * 60000 + start_s * 1000 + start_ms
            end_time = end_h * 3600000 + end_m * 60000 + end_s * 1000 + end_ms
            return start_time, end_time
        return None, None

    def format_ms_to_srt_time(self, ms: int) -> str:
        """将毫秒转换为SRT时间格式
        
        Args:
            ms: 毫秒数
            
        Returns:
            str: SRT时间格式字符串，如 "00:00:01,234"
        """
        hours = ms // 3600000
        ms %= 3600000
        minutes = ms // 60000
        ms %= 60000
        seconds = ms // 1000
        ms %= 1000
        return f"{hours:02d}:{minutes:02d}:{seconds:02d},{ms:03d}"
