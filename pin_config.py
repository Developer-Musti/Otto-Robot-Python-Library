import json
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QComboBox, QPushButton

class PinConfigDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Bağlantıları Ayarla")
        self.setFixedSize(300, 300)

        layout = QVBoxLayout()

        # Örnek pin ayarları
        self.servo_right_leg = QComboBox()
        self.servo_right_leg.addItems([str(i) for i in range(2, 14)])
        layout.addWidget(QLabel("Sağ Bacak (Servo):"))
        layout.addWidget(self.servo_right_leg)

        self.servo_left_leg = QComboBox()
        self.servo_left_leg.addItems([str(i) for i in range(2, 14)])
        layout.addWidget(QLabel("Sol Bacak (Servo):"))
        layout.addWidget(self.servo_left_leg)

        self.buzzer = QComboBox()
        self.buzzer.addItems([str(i) for i in range(2, 14)])
        layout.addWidget(QLabel("Buzzer:"))
        layout.addWidget(self.buzzer)

        save_button = QPushButton("Kaydet")
        save_button.clicked.connect(self.save_config)
        layout.addWidget(save_button)

        self.setLayout(layout)

    def save_config(self):
        config = {
            "right_leg": int(self.servo_right_leg.currentText()),
            "left_leg": int(self.servo_left_leg.currentText()),
            "buzzer": int(self.buzzer.currentText())
        }
        with open("connections.json", "w") as f:
            json.dump(config, f, indent=4)
        self.accept()
