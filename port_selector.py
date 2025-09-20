import sys
import serial.tools.list_ports
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QComboBox

class PortSelector(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Otto COM Port Seçici")
        self.setGeometry(200, 200, 300, 150)

        layout = QVBoxLayout()

        self.label = QLabel("Lütfen Otto için bir COM port seçin:")
        layout.addWidget(self.label)

        self.combo = QComboBox()
        self.refresh_ports()
        layout.addWidget(self.combo)

        self.refresh_btn = QPushButton("Yenile")
        self.refresh_btn.clicked.connect(self.refresh_ports)
        layout.addWidget(self.refresh_btn)

        self.ok_btn = QPushButton("Bağlan")
        self.ok_btn.clicked.connect(self.select_port)
        layout.addWidget(self.ok_btn)

        self.setLayout(layout)
        self.selected_port = None

    def refresh_ports(self):
        self.combo.clear()
        ports = serial.tools.list_ports.comports()
        for port in ports:
            self.combo.addItem(port.device)

    def select_port(self):
        self.selected_port = self.combo.currentText()
        self.close()

def select_com_port():
    app = QApplication(sys.argv)
    window = PortSelector()
    window.show()
    app.exec_()
    return window.selected_port
