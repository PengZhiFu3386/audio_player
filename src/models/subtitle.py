from collections import namedtuple

# 字幕数据模型
SubtitleItem = namedtuple('SubtitleItem', ['index', 'start_time', 'end_time', 'text'])
