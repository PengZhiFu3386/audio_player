#!/usr/bin/env python3
"""
测试脚本：验证优化后的字幕处理功能，确保能合并所有空白时间段
"""

import os
import sys

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.models.subtitle_manager import SubtitleManager

# 创建测试SRT文件内容，包含多个不同长度的空白时间段
test_srt_content = """
1
00:00:00,000 --> 00:00:05,000
第一条字幕

2
00:00:07,000 --> 00:00:10,000
第二条字幕（与前一条有2秒空白）

3
00:00:15,000 --> 00:00:20,000
第三条字幕（与前一条有5秒空白）

4
00:00:21,000 --> 00:00:25,000
第四条字幕（与前一条有1秒空白）

5
00:00:30,000 --> 00:00:35,000
第五条字幕（与前一条有5秒空白）

6
00:00:46,000 --> 00:00:50,000
第六条字幕（与前一条有11秒空白，包含原46-53秒区域）

7
00:00:53,000 --> 00:00:58,000
第七条字幕（与前一条有3秒空白）

8
00:01:00,000 --> 00:01:05,000
第八条字幕（与前一条有2秒空白）
"""

def run_test():
    """运行字幕优化测试"""
    print("=== 开始测试全面字幕优化功能 ===\n")
    
    # 创建测试SRT文件
    test_srt_path = "test_all_gaps_input.srt"
    optimized_srt_path = "test_all_gaps_optimized.srt"
    
    print(f"创建测试SRT文件: {test_srt_path}")
    with open(test_srt_path, "w", encoding="utf-8") as f:
        f.write(test_srt_content)
    
    # 初始化SubtitleManager
    subtitle_manager = SubtitleManager()
    
    # 解析测试SRT文件（会自动调用optimize_subtitles）
    print(f"\n解析SRT文件: {test_srt_path}")
    if subtitle_manager.parse_srt(test_srt_path):
        print(f"成功解析 {len(subtitle_manager.subtitles)} 条字幕")
        print("自动执行了全面字幕优化")
        
        # 显示优化后的字幕
        print("\n=== 优化后字幕 ===")
        for i, subtitle in enumerate(subtitle_manager.subtitles):
            # 计算与前一条字幕的时间差
            if i > 0:
                prev_subtitle = subtitle_manager.subtitles[i-1]
                gap = subtitle.start_time - prev_subtitle.end_time
                gap_str = f"（与前一条间隙: {gap}ms）"
            else:
                gap_str = ""
            
            print(f"{i+1}. {subtitle.start_time} --> {subtitle.end_time}: {subtitle.text} {gap_str}")
        
        # 验证是否消除了所有空白间隙
        print("\n=== 验证结果 ===")
        all_gaps_eliminated = True
        for i in range(1, len(subtitle_manager.subtitles)):
            prev_subtitle = subtitle_manager.subtitles[i-1]
            current_subtitle = subtitle_manager.subtitles[i]
            gap = current_subtitle.start_time - prev_subtitle.end_time
            
            if gap > 0:
                print(f"✗ 发现间隙: 第{i}条字幕与前一条之间有 {gap}ms 的空白")
                all_gaps_eliminated = False
        
        if all_gaps_eliminated:
            print("✓ 成功消除了所有空白间隙")
        else:
            print("✗ 未能消除所有空白间隙")
        
        # 保存优化后的字幕
        print(f"\n保存优化后字幕到: {optimized_srt_path}")
        if subtitle_manager.save_optimized_srt(optimized_srt_path):
            print("保存成功")
        else:
            print("保存失败")
    else:
        print("✗ 解析SRT文件失败")
    
    # 清理测试文件
    print("\n=== 清理测试文件 ===")
    for file_path in [test_srt_path, optimized_srt_path]:
        if os.path.exists(file_path):
            os.remove(file_path)
            print(f"删除文件: {file_path}")
    
    print("\n=== 测试完成 ===")

if __name__ == "__main__":
    run_test()
