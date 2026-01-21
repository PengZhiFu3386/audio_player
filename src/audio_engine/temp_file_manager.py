"""临时文件管理器模块，负责临时文件的创建、管理和清理"""

import os
import logging

logger = logging.getLogger(__name__)

class TempFileManager:
    """管理临时文件，确保资源正确清理"""
    
    def __init__(self):
        """初始化临时文件管理器"""
        self._temp_files = []  # 用于存储临时文件路径
    
    def add_temp_file(self, file_path: str):
        """添加临时文件到管理列表
        
        Args:
            file_path: 临时文件路径
        """
        self._temp_files.append(file_path)
    
    def cleanup_temp_files(self):
        """清理所有临时文件"""
        for temp_file in self._temp_files:
            try:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
                    logger.info(f"清理临时文件: {temp_file}")
            except Exception as e:
                logger.error(f"清理临时文件失败: {e}")
        self._temp_files.clear()
