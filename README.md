# 语言学习音频播放器 (Language Learning Audio Player)

一个基于PyQt5开发的专为语言学习设计的音频播放器，支持字幕同步显示和时间点标记功能。

## 🌟 核心功能

- 🎵 支持多种音频格式（MP3、WAV、FLAC、M4A、OGG）
- 📖 自动加载和同步SRT字幕文件
- ⏱️ 精确的时间点标记和书签功能
- 🔄 循环播放功能，支持单个字幕循环
- ⌨️ 丰富的快捷键支持
- 💾 书签的保存、加载和导出功能
- 🎛️ 直观的用户界面和进度控制
- 📊 实时显示当前播放进度和字幕

## 🛠️ 技术栈

| 类别 | 技术/库 | 版本 |
|------|---------|------|
| 开发框架 | Python | 3.8+ |
| GUI框架 | PyQt5 | 5.15.0+ |
| 音频处理 | Pygame | 2.5.0 |
| 音频处理 | Pydub | 0.25.1 |
| 音频处理 | Simpleaudio | 1.0.4 |
| 音频格式支持 | FFmpeg-python | 0.2.0 |
| 数据处理 | NumPy | 1.21.0+ |
| 依赖注入 | Injector | 0.24.0 |
| 配置管理 | Pydantic | 1.10.0+ |
| 测试框架 | Pytest | 7.4.0 |
| 代码质量 | Black | 23.7.0 |
| 代码质量 | Flake8 | 6.0.0 |

## 📦 安装步骤

### 1. 克隆项目

```bash
git clone https://github.com/your-username/language-learning-audio-player.git
cd language-learning-audio-player
```

### 2. 创建虚拟环境（推荐）

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

## 🚀 使用方法

### 启动应用

```bash
python main.py
```

### 基本操作

1. **打开音频文件**：点击"文件"菜单或工具栏中的"打开"按钮，选择音频文件
2. **自动加载字幕**：如果音频文件同目录下存在同名的`.srt`字幕文件，会自动加载
3. **播放/暂停**：点击"播放"按钮或按空格键
4. **添加书签**：在播放过程中，点击"标记"按钮或按`.`键
5. **循环播放**：选择要循环的字幕，点击"循环"按钮
6. **调整进度**：拖动进度条或点击进度条任意位置
7. **调整音量**：拖动音量滑块

### 快捷键

| 快捷键 | 功能 |
|--------|------|
| 空格键 | 播放/暂停 |
| . | 添加书签 |
| ← | 后退5秒 |
| → | 前进5秒 |
| ↑ | 音量增加 |
| ↓ | 音量减少 |
| Ctrl+O | 打开文件 |
| Ctrl+S | 保存书签 |
| Ctrl+L | 加载书签 |
| Ctrl+E | 导出书签 |

## 📁 项目结构

```
language-learning-audio-player/
├── src/                      # 源代码目录
│   ├── audio_engine/         # 音频引擎模块
│   ├── config/               # 配置管理模块
│   ├── controllers/          # 控制器模块
│   ├── events/               # 事件处理模块
│   ├── models/               # 数据模型模块
│   ├── signals/              # 信号管理模块
│   ├── ui/                   # UI组件模块
│   ├── utils/                # 工具函数模块
│   ├── custom_tooltip.py     # 自定义提示框组件
│   ├── event_handlers.py     # 事件处理器
│   ├── main.py               # 应用入口
│   ├── main_window.py        # 主窗口类
│   └── service_registry.py   # 服务注册器
├── tests/                    # 测试代码目录
├── .gitignore                # Git忽略文件
├── main.py                   # 项目主入口
├── requirements.txt          # 依赖列表
└── README.md                 # 项目说明文档
```

## 🎯 设计理念

本项目采用了模块化的设计架构，遵循了以下设计原则：

1. **依赖注入**：通过ServiceRegistry实现了依赖注入，提高了代码的可测试性和可维护性
2. **模块化设计**：将不同功能模块分离，便于独立开发和测试
3. **事件驱动**：采用事件驱动的方式处理用户交互，提高了代码的响应性
4. **UI与逻辑分离**：将UI组件与业务逻辑分离，便于UI的修改和扩展
5. **配置化设计**：支持通过配置文件定制应用行为

## 🤝 贡献指南

欢迎对本项目进行贡献！如果您有任何想法或建议， please feel free to submit a Pull Request 或 Issue。

### 贡献步骤

1. Fork 本项目
2. 创建您的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开一个 Pull Request

### 开发规范

- 代码风格遵循PEP 8
- 使用Black进行代码格式化
- 使用Flake8进行代码检查
- 为新功能添加测试用例
- 提交前确保所有测试通过

## 📄 许可证

本项目采用MIT许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 🙏 致谢

- 感谢所有为项目做出贡献的开发者
- 感谢PyQt5、Pygame等开源库的开发者

---

# Language Learning Audio Player

An audio player designed specifically for language learning, developed with PyQt5, supporting subtitle synchronization and time point marking.

## 🌟 Core Features

- 🎵 Support for multiple audio formats (MP3, WAV, FLAC, M4A, OGG)
- 📖 Automatic loading and synchronization of SRT subtitle files
- ⏱️ Precise time point marking and bookmarking
- 🔄 Loop playback functionality, supporting single subtitle looping
- ⌨️ Rich keyboard shortcut support
- 💾 Bookmark saving, loading, and exporting
- 🎛️ Intuitive user interface and progress control
- 📊 Real-time display of current playback progress and subtitles

## 🛠️ Technology Stack

| Category | Technology/Library | Version |
|----------|--------------------|---------|
| Development Framework | Python | 3.8+ |
| GUI Framework | PyQt5 | 5.15.0+ |
| Audio Processing | Pygame | 2.5.0 |
| Audio Processing | Pydub | 0.25.1 |
| Audio Processing | Simpleaudio | 1.0.4 |
| Audio Format Support | FFmpeg-python | 0.2.0 |
| Data Processing | NumPy | 1.21.0+ |
| Dependency Injection | Injector | 0.24.0 |
| Configuration Management | Pydantic | 1.10.0+ |
| Testing Framework | Pytest | 7.4.0 |
| Code Quality | Black | 23.7.0 |
| Code Quality | Flake8 | 6.0.0 |

## 📦 Installation Steps

### 1. Clone the Project

```bash
git clone https://github.com/your-username/language-learning-audio-player.git
cd language-learning-audio-player
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Start the Application

```bash
python main.py
```

### Basic Operations

1. **Open Audio File**: Click the "File" menu or the "Open" button in the toolbar, select an audio file
2. **Auto-load Subtitles**: If there's a `.srt` subtitle file with the same name in the same directory, it will be loaded automatically
3. **Play/Pause**: Click the "Play" button or press the spacebar
4. **Add Bookmark**: During playback, click the "Mark" button or press `.`
5. **Loop Playback**: Select the subtitle to loop, click the "Loop" button
6. **Adjust Progress**: Drag the progress bar or click any position on the progress bar
7. **Adjust Volume**: Drag the volume slider

### Keyboard Shortcuts

| Shortcut | Function |
|----------|----------|
| Space | Play/Pause |
| . | Add Bookmark |
| ← | Rewind 5 seconds |
| → | Fast forward 5 seconds |
| ↑ | Increase volume |
| ↓ | Decrease volume |
| Ctrl+O | Open file |
| Ctrl+S | Save bookmarks |
| Ctrl+L | Load bookmarks |
| Ctrl+E | Export bookmarks |

## 📁 Project Structure

```
language-learning-audio-player/
├── src/                      # Source code directory
│   ├── audio_engine/         # Audio engine module
│   ├── config/               # Configuration management module
│   ├── controllers/          # Controller module
│   ├── events/               # Event processing module
│   ├── models/               # Data model module
│   ├── signals/              # Signal management module
│   ├── ui/                   # UI component module
│   ├── utils/                # Utility function module
│   ├── custom_tooltip.py     # Custom tooltip component
│   ├── event_handlers.py     # Event handlers
│   ├── main.py               # Application entry
│   ├── main_window.py        # Main window class
│   └── service_registry.py   # Service registry
├── tests/                    # Test code directory
├── .gitignore                # Git ignore file
├── main.py                   # Project main entry
├── requirements.txt          # Dependency list
└── README.md                 # Project documentation
```

## 🎯 Design Philosophy

This project adopts a modular design architecture, following these design principles:

1. **Dependency Injection**: Implemented through ServiceRegistry, improving code testability and maintainability
2. **Modular Design**: Separating different functional modules for independent development and testing
3. **Event-Driven**: Using event-driven approach to handle user interactions, improving code responsiveness
4. **UI-Logic Separation**: Separating UI components from business logic for easy UI modification and extension
5. **Configuration-Driven**: Supporting customization of application behavior through configuration files

## 🤝 Contributing

Contributions to this project are welcome! If you have any ideas or suggestions, please feel free to submit a Pull Request or Issue.

### Contribution Steps

1. Fork this project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 code style
- Use Black for code formatting
- Use Flake8 for code checking
- Add test cases for new features
- Ensure all tests pass before submitting

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details

## 🙏 Acknowledgments

- Thanks to all developers who contributed to this project
- Thanks to the developers of PyQt5, Pygame, and other open-source libraries

---

## 📞 Contact

If you have any questions or suggestions, please feel free to contact us:

- Project Link: [https://github.com/your-username/language-learning-audio-player](https://github.com/your-username/language-learning-audio-player)
- Issue Tracker: [https://github.com/your-username/language-learning-audio-player/issues](https://github.com/your-username/language-learning-audio-player/issues)