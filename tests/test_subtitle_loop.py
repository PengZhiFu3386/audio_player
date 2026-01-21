#!/usr/bin/env python3
"""
测试脚本：测试SubtitleLoopManager类的功能
"""

import os
import sys

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.controllers.subtitle_loop_manager import SubtitleLoopManager

# 模拟字幕类
class MockSubtitle:
    def __init__(self, index, start_time, end_time, text):
        self.index = index
        self.start_time = start_time
        self.end_time = end_time
        self.text = text

def run_tests():
    """运行所有测试"""
    print("=== 开始测试 SubtitleLoopManager 类 ===\n")
    
    # 测试1: 基本功能测试
    print("测试1: 基本功能测试")
    loop_manager = SubtitleLoopManager()
    subtitles = [
        MockSubtitle(1, 10000, 20000, "字幕1"),
        MockSubtitle(2, 30000, 40000, "字幕2"),
        MockSubtitle(3, 50000, 60000, "字幕3")
    ]
    loop_manager.set_selected_subtitles(subtitles)
    merged_ranges = loop_manager.get_merged_ranges()
    print(f"初始字幕: {[(s.start_time, s.end_time) for s in subtitles]}")
    print(f"合并后时间段: {merged_ranges}")
    assert len(merged_ranges) == 3, f"期望3个时间段，实际{len(merged_ranges)}"
    print("✓ 基本功能测试通过\n")
    
    # 测试2: 合并重叠时间段
    print("测试2: 合并重叠时间段")
    subtitles2 = [
        MockSubtitle(1, 10000, 25000, "字幕1"),
        MockSubtitle(2, 20000, 30000, "字幕2"),
        MockSubtitle(3, 35000, 45000, "字幕3"),
        MockSubtitle(4, 40000, 50000, "字幕4")
    ]
    loop_manager.set_selected_subtitles(subtitles2)
    merged_ranges2 = loop_manager.get_merged_ranges()
    print(f"初始字幕: {[(s.start_time, s.end_time) for s in subtitles2]}")
    print(f"合并后时间段: {merged_ranges2}")
    assert len(merged_ranges2) == 2, f"期望2个时间段，实际{len(merged_ranges2)}"
    print("✓ 合并重叠时间段测试通过\n")
    
    # 测试3: 合并相邻时间段
    print("测试3: 合并相邻时间段")
    subtitles3 = [
        MockSubtitle(1, 10000, 20000, "字幕1"),
        MockSubtitle(2, 20000, 30000, "字幕2"),
        MockSubtitle(3, 30000, 40000, "字幕3")
    ]
    loop_manager.set_selected_subtitles(subtitles3)
    merged_ranges3 = loop_manager.get_merged_ranges()
    print(f"初始字幕: {[(s.start_time, s.end_time) for s in subtitles3]}")
    print(f"合并后时间段: {merged_ranges3}")
    assert len(merged_ranges3) == 1, f"期望1个时间段，实际{len(merged_ranges3)}"
    print("✓ 合并相邻时间段测试通过\n")
    
    # 测试4: is_time_in_selected_range方法
    print("测试4: is_time_in_selected_range方法")
    subtitles4 = [
        MockSubtitle(1, 10000, 20000, "字幕1"),
        MockSubtitle(2, 30000, 40000, "字幕2")
    ]
    loop_manager.set_selected_subtitles(subtitles4)
    
    test_times = [5000, 15000, 25000, 35000, 45000]
    expected_results = [False, True, False, True, False]
    
    for i, time in enumerate(test_times):
        result = loop_manager.is_time_in_selected_range(time)
        expected = expected_results[i]
        print(f"时间 {time} 是否在选中范围内: {result} (期望: {expected})")
        assert result == expected, f"时间 {time} 测试失败，期望 {expected}，实际 {result}"
    print("✓ is_time_in_selected_range方法测试通过\n")
    
    # 测试5: get_next_jump_time方法
    print("测试5: get_next_jump_time方法")
    subtitles5 = [
        MockSubtitle(1, 10000, 20000, "字幕1"),
        MockSubtitle(2, 30000, 40000, "字幕2"),
        MockSubtitle(3, 50000, 60000, "字幕3")
    ]
    loop_manager.set_selected_subtitles(subtitles5)
    
    test_cases = [
        (5000, 10000),    # 当前时间在所有时间段之前
        (15000, 30000),   # 当前时间在第一个时间段内
        (25000, 30000),   # 当前时间在两个时间段之间
        (35000, 50000),   # 当前时间在第二个时间段内
        (45000, 50000),   # 当前时间在第二个和第三个时间段之间
        (55000, 10000),   # 当前时间在第三个时间段内（环形循环）
        (65000, 10000)    # 当前时间在所有时间段之后（环形循环）
    ]
    
    for current_time, expected_jump_time in test_cases:
        next_jump_time = loop_manager.get_next_jump_time(current_time)
        print(f"当前时间 {current_time}，下一个跳转时间: {next_jump_time} (期望: {expected_jump_time})")
        assert next_jump_time == expected_jump_time, f"当前时间 {current_time} 测试失败，期望 {expected_jump_time}，实际 {next_jump_time}"
    print("✓ get_next_jump_time方法测试通过\n")
    
    # 测试6: 环形循环功能
    print("测试6: 环形循环功能")
    subtitles6 = [
        MockSubtitle(1, 10000, 20000, "字幕1"),
        MockSubtitle(2, 30000, 40000, "字幕2")
    ]
    loop_manager.set_selected_subtitles(subtitles6)
    
    current_time = 50000  # 当前时间在所有时间段之后
    next_jump_time = loop_manager.get_next_jump_time(current_time)
    print(f"当前时间 {current_time}（在所有时间段之后），下一个跳转时间: {next_jump_time}（应跳转到第一个时间段）")
    assert next_jump_time == 10000, f"环形循环测试失败，期望 10000，实际 {next_jump_time}"
    print("✓ 环形循环功能测试通过\n")
    
    # 测试7: 空列表处理
    print("测试7: 空列表处理")
    loop_manager.set_selected_subtitles([])
    assert loop_manager.get_merged_ranges() == [], "空列表处理失败"
    assert loop_manager.is_time_in_selected_range(10000) == False, "空列表is_time_in_selected_range测试失败"
    assert loop_manager.get_next_jump_time(10000) == 0, "空列表get_next_jump_time测试失败"
    print("✓ 空列表处理测试通过\n")
    
    # 测试8: 添加单个时间段
    print("测试8: 添加单个时间段")
    loop_manager.clear_ranges()
    loop_manager.add_range(10000, 20000)
    loop_manager.add_range(30000, 40000)
    merged_ranges8 = loop_manager.get_merged_ranges()
    print(f"添加两个时间段后: {merged_ranges8}")
    assert len(merged_ranges8) == 2, f"添加单个时间段测试失败，期望2个时间段，实际{len(merged_ranges8)}"
    print("✓ 添加单个时间段测试通过\n")
    
    # 测试9: 清空所有时间段
    print("测试9: 清空所有时间段")
    loop_manager.clear_ranges()
    assert loop_manager.get_merged_ranges() == [], "清空所有时间段测试失败"
    print("✓ 清空所有时间段测试通过\n")
    
    print("=== 所有测试通过！===\n")

if __name__ == "__main__":
    run_tests()
