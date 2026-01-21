#!/usr/bin/env python3
"""
服务注册器：负责管理和创建各个组件，实现依赖注入

该模块提供了一个基于injector库的服务注册器，用于管理和创建应用程序中的各个组件，
实现了依赖注入模式，减少了模块间的直接依赖，提高了代码的可测试性和可维护性。
"""

from injector import Injector, singleton, inject

# 配置模块导入
from .config.config_manager import ConfigManager

# 项目核心模块导入
from .audio_engine import AudioEngine
from .event_handlers import EventHandler
from .models.subtitle_manager import SubtitleManager
from .ui.initializer import UIInitializer
from .signals.manager import SignalManager
from .events.coordinator import EventCoordinator

# 控制器模块导入
from .controllers.bookmark_manager import BookmarkManager
from .controllers.loop_manager import LoopManager
from .controllers.playback_controller import PlaybackController
from .controllers.position_updater import PositionUpdater
from .controllers.subtitle_loop_manager import SubtitleLoopManager


class ServiceRegistry:
    """
    服务注册器类，基于injector库实现依赖注入
    """
    
    def __init__(self):
        """初始化服务注册器，创建injector实例并配置服务"""
        self._injector = Injector()
        self._main_window = None
        self._configure_services()
    
    def _configure_services(self):
        """配置所有服务，使用singleton模式确保每个服务只有一个实例"""
        # 注册不需要main_window的服务
        self._injector.binder.bind(ConfigManager, to=ConfigManager, scope=singleton)
        self._injector.binder.bind(SubtitleManager, to=SubtitleManager, scope=singleton)
        self._injector.binder.bind(AudioEngine, to=AudioEngine, scope=singleton)
        self._injector.binder.bind(SubtitleLoopManager, to=SubtitleLoopManager, scope=singleton)
        
        # 注意：需要main_window的服务将在get_service中显式创建，而不是在这里注册
        # 这是因为main_window是在运行时设置的，无法在初始化时绑定
    
    def set_main_window(self, main_window):
        """设置主窗口对象，并将其绑定到injector中
        
        Args:
            main_window: 主窗口对象
        """
        self._main_window = main_window
        # 将主窗口绑定到injector，供其他服务注入
        # 使用字符串名称绑定，避免循环导入
        self._injector.binder.bind(main_window.__class__, to=main_window, scope=singleton)
    
    def get_service(self, service_cls):
        """获取服务实例
        
        Args:
            service_cls: 服务类或服务名称
            
        Returns:
            服务实例
        """
        # 支持通过类或字符串名称获取服务
        if isinstance(service_cls, str):
            # 映射服务名称到类
            service_map = {
                'config_manager': ConfigManager,
                'subtitle_manager': SubtitleManager,
                'audio_engine': AudioEngine,
                'event_handler': EventHandler,
                'subtitle_loop_manager': SubtitleLoopManager,
                'ui_initializer': UIInitializer,
                'signal_manager': SignalManager,
                'event_coordinator': EventCoordinator,
                'bookmark_manager': BookmarkManager,
                'loop_manager': LoopManager,
                'playback_controller': PlaybackController,
                'position_updater': PositionUpdater
            }
            service_cls = service_map.get(service_cls)
            if not service_cls:
                raise ValueError(f"未知服务名称: {service_cls}")
        
        # 对于需要main_window的服务，显式创建实例
        services_need_main_window = [
            EventHandler, UIInitializer, SignalManager, EventCoordinator,
            BookmarkManager, LoopManager, PlaybackController, PositionUpdater
        ]
        
        if service_cls in services_need_main_window:
            # 检查main_window是否已设置
            if not self._main_window:
                raise ValueError(f"获取服务 {service_cls.__name__} 失败: main_window尚未设置")
            
            # 检查服务是否已存在
            service_name = service_cls.__name__.lower()
            if not hasattr(self, '_services'):
                self._services = {}
            
            if service_name not in self._services:
                # 创建服务实例并传递main_window
                self._services[service_name] = service_cls(self._main_window)
            
            return self._services[service_name]
        else:
            # 对于不需要main_window的服务，使用injector获取
            return self._injector.get(service_cls)
    
    def init_all_services(self):
        """初始化所有服务"""
        # 服务初始化顺序：先初始化核心服务，再初始化控制器
        services = [
            ConfigManager,
            SubtitleManager,
            AudioEngine,
            UIInitializer,
            EventHandler,
            SignalManager,
            EventCoordinator,
            BookmarkManager,
            LoopManager,
            PlaybackController,
            PositionUpdater,
            SubtitleLoopManager
        ]
        
        for service_cls in services:
            self.get_service(service_cls)
    
    def clear_services(self):
        """清除所有服务实例
        
        注意：由于injector的单例作用域是在injector实例生命周期内的，
        这里实际上是创建一个新的injector实例来重置所有服务
        """
        self._injector = Injector()
        self._configure_services()
        if self._main_window:
            self.set_main_window(self._main_window)



