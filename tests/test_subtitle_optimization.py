#!/usr/bin/env python3
"""
测试脚本：验证字幕优化功能
"""

import os
import sys

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.models.subtitle_manager import SubtitleManager

# 创建测试SRT文件内容
test_srt_content = """
1
00:00:00,000 --> 00:00:05,000
Hello, world!

2
00:00:05,000 --> 00:00:10,000
This is a test.

3
00:00:10,000 --> 00:00:15,000
Testing subtitle optimization.

4
00:00:15,000 --> 00:00:20,000
Adding some more subtitles.

5
00:00:20,000 --> 00:00:25,000
Almost there.

6
00:00:25,000 --> 00:00:30,000
Another subtitle.

7
00:00:30,000 --> 00:00:35,000
More text here.

8
00:00:35,000 --> 00:00:40,000
Getting closer to the target.

9
00:00:40,000 --> 00:00:45,000
Almost at 45 seconds.

10
00:00:45,000 --> 00:00:46,000
Let's get started.

11
00:00:53,000 --> 00:00:58,000
I let me tell you a little about myself.

12
00:00:58,000 --> 00:01:03,000
This is the final subtitle.
"""

def run_test():
    """运行字幕优化测试"""
    print("=== 开始测试字幕优化功能 ===\n")
    
    # 创建测试SRT文件
    test_srt_path = "test_input.srt"
    optimized_srt_path = "test_optimized.srt"
    
    print(f"创建测试SRT文件: {test_srt_path}")
    with open(test_srt_path, "w", encoding="utf-8") as f:
        f.write(test_srt_content)
    
    # 初始化SubtitleManager
    subtitle_manager = SubtitleManager()
    
    # 解析测试SRT文件
    print(f"\n解析SRT文件: {test_srt_path}")
    if subtitle_manager.parse_srt(test_srt_path):
        print(f"成功解析 {len(subtitle_manager.subtitles)} 条字幕")
        
        # 显示原始字幕
        print("\n=== 原始字幕 ===")
        for i, subtitle in enumerate(subtitle_manager.subtitles):
            print(f"{i+1}. {subtitle.start_time} --> {subtitle.end_time}: {subtitle.text}")
        
        # 优化字幕
        print("\n=== 执行字幕优化 ===")
        subtitle_manager.optimize_subtitles()
        print(f"优化后字幕数量: {len(subtitle_manager.subtitles)}")
        
        # 显示优化后的字幕
        print("\n=== 优化后字幕 ===")
        for i, subtitle in enumerate(subtitle_manager.subtitles):
            print(f"{i+1}. {subtitle.start_time} --> {subtitle.end_time}: {subtitle.text}")
        
        # 保存优化后的字幕
        print(f"\n保存优化后字幕到: {optimized_srt_path}")
        if subtitle_manager.save_optimized_srt(optimized_srt_path):
            print("保存成功")
            
            # 验证第10条字幕是否被优化
            print("\n=== 验证优化结果 ===")
            # 查找包含"Let's get started."的字幕
            target_subtitle = None
            for subtitle in subtitle_manager.subtitles:
                if "Let's get started." in subtitle.text:
                    target_subtitle = subtitle
                    break
            
            if target_subtitle:
                print(f"找到目标字幕: {target_subtitle.start_time} --> {target_subtitle.end_time}")
                print(f"原始结束时间: 46000 毫秒")
                print(f"优化后结束时间: {target_subtitle.end_time} 毫秒")
                print(f"期望结束时间: 53000 毫秒")
                
                if target_subtitle.end_time >= 53000:
                    print("✓ 优化成功：46秒至53秒的空白时间段已合并到前一条字幕")
                else:
                    print("✗ 优化失败：空白时间段未正确合并")
            else:
                print("✗ 未找到目标字幕")
        else:
            print("✗ 保存优化后字幕失败")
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
