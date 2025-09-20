import sys
import json
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel
from devmusti.qt.pin_config import PinConfigDialog

class ControlPanel(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Otto Control Panel")
        self.setFixedSize(300, 250)

        layout = QVBoxLayout()

        self.label = QLabel("Otto Kontrol Merkezi")
        layout.addWidget(self.label)

        btn_connect = QPushButton("Bağlan (COM Seç)")
        btn_connect.clicked.connect(self.connect_robot)
        layout.addWidget(btn_connect)

        btn_config = QPushButton("Bağlantıları Ayarla")
        btn_config.clicked.connect(self.open_pin_config)
        layout.addWidget(btn_config)

        self.setLayout(layout)

    def connect_robot(self):
        self.label.setText("🔌 Bağlantı kuruluyor... (simülasyon)")

    def open_pin_config(self):
        dialog = PinConfigDialog(self)
        if dialog.exec_():
            with open("connections.json") as f:
                config = json.load(f)
            self.label.setText("✅ Bağlantılar kaydedildi")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    panel = ControlPanel()
    panel.show()
    sys.exit(app.exec_())
