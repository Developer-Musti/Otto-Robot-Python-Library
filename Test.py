from PyQt5.QtWidgets import QApplication
from devmusti.qt.control_panel import ControlPanel
import sys

if __name__ == "__main__":
    app = QApplication(sys.argv)
    panel = ControlPanel()
    panel.show()
    sys.exit(app.exec_())
