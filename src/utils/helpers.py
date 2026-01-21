import os
import traceback
from datetime import datetime
import sys

def format_time(milliseconds):
    """格式化时间显示"""
    seconds = milliseconds // 1000
    minutes = seconds // 60
    hours = minutes // 60
    return f"{hours:02d}:{minutes % 60:02d}:{seconds % 60:02d}"

def validate_file_path(file_path):
    """验证文件路径有效性"""
    return os.path.exists(file_path) if file_path else False

def get_file_basename(file_path):
    """获取文件基础名称"""
    return os.path.basename(file_path)

def get_file_directory(file_path):
    """获取文件目录"""
    return os.path.dirname(file_path)

def generate_timestamp_filename(base_name, extension=".save"):
    """生成带时间戳的文件名"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{base_name}_{timestamp}{extension}"

def log_error(error_message, show_traceback=True):
    """错误日志记录"""
    print(f"错误: {error_message}")
    if show_traceback:
        traceback.print_exc()

def safe_execute(func, error_message="操作失败"):
    """安全执行函数"""
    try:
        return func()
    except Exception as e:
        log_error(f"{error_message}: {e}")
        return None

def resource_path(relative_path):
    """获取打包后资源的绝对路径"""
    try:
        # PyInstaller创建的临时文件夹路径
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)
