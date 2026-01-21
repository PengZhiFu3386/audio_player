import traceback
import sys

from PyQt5.QtWidgets import (QApplication,  QMessageBox)

# 直接运行时的导入
from main_window import LanguageLearningPlayer


def main():
    """主函数 - 添加异常处理"""
    try:
        # 设置异常钩子，捕获所有未处理的异常

        # 创建应用
        app = QApplication(sys.argv)
        app.setStyle('Fusion')

        # 创建并显示主窗口
        player = LanguageLearningPlayer()
        player.show()

        # 运行应用
        sys.exit(app.exec_())

    except Exception as e:
        print(f"程序启动失败: {e}")
        print(traceback.format_exc())
        QMessageBox.critical(None, "启动错误", f"程序启动失败:\n\n{str(e)}")


if __name__ == "__main__":
    main()