import os
import sys

from PyQt5.QtCore import QSettings


class ConfigManager:
    """配置管理器"""

    def __init__(self, config_path=os.path.join(os.path.dirname(__file__), "config.ini")):
        # 修改这行，使用资源路径
        self.exe_dir_config_path = self._get_exe_dir_config_path()

        if not os.path.exists(self.exe_dir_config_path):
            self.exe_dir_config_path = config_path

        self.settings = QSettings(self.exe_dir_config_path ,QSettings.IniFormat)

        self.settings.setIniCodec('utf-8')

    def _get_exe_dir_config_path(self):
        """获取exe同目录下的config.ini路径"""
        if getattr(sys, 'frozen', False):
            # 打包环境：exe所在目录
            exe_dir = os.path.dirname(sys.executable)
            return os.path.join(exe_dir, 'config.ini')
        else:
            # 开发环境：当前工作目录
            return os.path.join(os.getcwd(), 'config.ini')



    def get_recent_path(self):
        return self.settings.value("recent/path", "")

    def set_recent_path(self, path):
        self.settings.setValue("recent/path", path)

    def get_volume(self):
        return self.settings.value("window/volume", 80, type=int)

    def set_volume(self, volume):
        self.settings.setValue("window/volume", volume)

    def save_settings(self):
        self.settings.sync()

    def get_value(self, key, default=None, type_=None):
        return self.settings.value(key, default, type=type_)

    def set_value(self, key, value):
        self.settings.setValue(key, value)