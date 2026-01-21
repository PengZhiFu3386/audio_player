#!/usr/bin/env python3
"""
性能测试脚本：测量update_playback_position方法的执行时间
"""

import time
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.controllers.subtitle_loop_manager import SubtitleLoopManager

# 模拟相关类
class MockAudioEngine:
    def __init__(self):
        self.current_position = 10000  # 10秒位置
        self.total_duration = 60000  # 60秒
    
    def get_position(self):
        return self.current_position
    
    def seek(self, position):
        self.current_position = position

class MockSubtitle:
    def __init__(self, index, start_time, end_time, text):
        self.index = index
        self.start_time = start_time
        self.end_time = end_time
        self.text = text

class MockSubtitleManager:
    def __init__(self):
        self.subtitles = [
            MockSubtitle(1, 10000, 20000, "字幕1"),
            MockSubtitle(2, 30000, 40000, "字幕2"),
            MockSubtitle(3, 50000, 60000, "字幕3")
        ]
        self.selected_subtitles = self.subtitles
        self.is_loop_mode = True
        self.bookmarks = set()
    
    def get_current_subtitle(self, current_time):
        for i, subtitle in enumerate(self.subtitles):
            if subtitle.start_time <= current_time < subtitle.end_time:
                return subtitle, i
        return None, -1

class MockLeftPanel:
    def __init__(self):
        self.progress_slider = MockSlider()
        self.current_time_label = MockLabel()
        self.total_time_label = MockLabel()
        self.current_subtitle_label = MockLabel()

class MockSlider:
    def __init__(self):
        self.slider_down = False
    
    def isSliderDown(self):
        return self.slider_down
    
    def setValue(self, value):
        pass

class MockLabel:
    def __init__(self):
        self.text = ""
    
    def setText(self, text):
        self.text = text

class MockRightPanel:
    def __init__(self):
        pass
    
    def highlight_current_subtitle(self, index, bookmarks):
        pass

# 模拟format_time函数
def format_time(milliseconds):
    seconds = milliseconds // 1000
    ms = milliseconds % 1000
    minutes = seconds // 60
    seconds = seconds % 60
    return f"{minutes:02d}:{seconds:02d}.{ms:03d}"

# 模拟log_error函数
def log_error(message):
    print(f"ERROR: {message}")

# 测试update_playback_position方法的执行时间
class PerformanceTester:
    def __init__(self):
        self.audio_engine = MockAudioEngine()
        self.subtitle_manager = MockSubtitleManager()
        self.subtitle_loop_manager = SubtitleLoopManager()
        self.left_panel = MockLeftPanel()
        self.right_panel = MockRightPanel()
        self.last_jump_time = 0
    
    def update_playback_position(self):
        """模拟update_playback_position方法"""
        try:
            current_pos = self.audio_engine.get_position()
            total_duration = self.audio_engine.total_duration

            # 更新进度条
            if total_duration > 0 and not self.left_panel.progress_slider.isSliderDown():
                progress = int((current_pos / total_duration) * 1000)
                self.left_panel.progress_slider.setValue(progress)

            # 更新时间显示
            self.left_panel.current_time_label.setText(format_time(current_pos))
            self.left_panel.total_time_label.setText(format_time(total_duration))

            # 使用subtitle_manager的get_current_subtitle方法获取当前字幕
            current_subtitle, current_index = self.subtitle_manager.get_current_subtitle(current_pos)

            if current_subtitle:
                self.left_panel.current_subtitle_label.setText(current_subtitle.text)
            else:
                self.left_panel.current_subtitle_label.setText("")

            # 更新列表高亮
            self.right_panel.highlight_current_subtitle(current_index, self.subtitle_manager.bookmarks)
            
            # 多选字幕循环播放逻辑
            if self.subtitle_manager.is_loop_mode and self.subtitle_manager.selected_subtitles:
                # 更新选中字幕的时间段信息
                self.subtitle_loop_manager.set_selected_subtitles(self.subtitle_manager.selected_subtitles)
                
                # 判断当前时间是否在选中的时间段内
                if not self.subtitle_loop_manager.is_time_in_selected_range(current_pos):
                    # 计算下一个需要跳转的时间
                    next_jump_time = self.subtitle_loop_manager.get_next_jump_time(current_pos)
                    self.handle_smart_jump_to_time(next_jump_time)

        except Exception as e:
            log_error(f"更新播放位置错误: {e}")
    
    def handle_smart_jump_to_time(self, jump_time):
        """模拟智能跳转方法"""
        current_machine_time = time.time()
        if current_machine_time - self.last_jump_time < 1:
            return
        
        self.last_jump_time = current_machine_time
        self.audio_engine.seek(jump_time)

# 运行性能测试
def run_performance_test():
    print("=== 开始测试 update_playback_position 方法性能 ===\n")
    
    tester = PerformanceTester()
    
    # 预热
    print("正在预热...")
    for _ in range(100):
        tester.update_playback_position()
    
    # 测试1000次执行时间
    iterations = 1000
    print(f"\n正在执行 {iterations} 次测试...")
    
    start_time = time.perf_counter()
    for _ in range(iterations):
        tester.update_playback_position()
    end_time = time.perf_counter()
    
    total_time = end_time - start_time
    avg_time = total_time / iterations * 1000  # 转换为毫秒
    
    print(f"\n测试结果：")
    print(f"总执行时间: {total_time:.4f} 秒")
    print(f"平均执行时间: {avg_time:.4f} 毫秒")
    print(f"每秒可执行次数: {iterations / total_time:.2f}")
    
    # 评估不同定时器间隔的可行性
    print("\n=== 定时器间隔可行性评估 ===")
    
    intervals = [100, 50, 30, 20, 10]
    for interval in intervals:
        # 计算CPU使用率（假设每个周期只执行这一个方法）
        cpu_usage = (avg_time / interval) * 100
        
        # 评估可行性
        if cpu_usage < 30:
            feasibility = "优秀 - CPU占用率低"
        elif cpu_usage < 50:
            feasibility = "良好 - CPU占用率适中"
        elif cpu_usage < 70:
            feasibility = "一般 - CPU占用率较高"
        else:
            feasibility = "较差 - CPU占用率过高"
        
        print(f"定时器间隔: {interval}ms")
        print(f"  平均执行时间: {avg_time:.4f}ms")
        print(f"  理论CPU占用率: {cpu_usage:.1f}%")
        print(f"  可行性评估: {feasibility}")
    
    print("\n=== 不同设备性能影响分析 ===")
    print("1. 高性能设备（现代PC/Mac）:")
    print("   - 可支持10-20ms间隔，提供更流畅的体验")
    print("   - CPU占用率仍在可接受范围内")
    
    print("2. 中性能设备（普通PC/平板）:")
    print("   - 建议使用30-50ms间隔")
    print("   - 平衡响应速度和CPU占用")
    
    print("3. 低性能设备（老旧PC/嵌入式设备）:")
    print("   - 建议使用50-100ms间隔")
    print("   - 优先保证播放流畅度")
    
    print("\n=== 综合建议 ===")
    print("1. 推荐默认使用30ms定时器间隔")
    print("2. 可考虑根据设备性能动态调整间隔")
    print("3. 对于音频播放控制，30ms间隔可提供良好的响应速度")
    print("4. 同时需考虑音频缓冲区大小，避免频繁跳转导致的播放异常")

if __name__ == "__main__":
    run_performance_test()
