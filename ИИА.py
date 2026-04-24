
import sys
import random
import string
import json
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QSlider, QCheckBox, QPushButton, QTableWidget, 
                             QTableWidgetItem, QMessageBox, QHeaderView)
from PyQt6.QtCore import Qt

class PasswordGenerator(QWidget):
    def __init__(self):
        super().__init__()
        self.history_file = "history.json"
        self.init_ui()
        self.load_history()

    def init_ui(self):
        self.setWindowTitle("Random Password Generator")
        self.setMinimumWidth(400)
        layout = QVBoxLayout()

        # Ползунок длины
        self.len_label = QLabel("Длина пароля: 12")
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setRange(4, 32)
        self.slider.setValue(12)
        self.slider.valueChanged.connect(lambda v: self.len_label.setText(f"Длина пароля: {v}"))
        
        # Чекбоксы
        self.cb_digits = QCheckBox("Цифры (0-9)")
        self.cb_lower = QCheckBox("Строчные буквы (a-z)")
        self.cb_upper = QCheckBox("Прописные буквы (A-Z)")
        self.cb_symbols = QCheckBox("Спецсимволы (!@#$)")
        
        for cb in [self.cb_digits, self.cb_lower, self.cb_upper]: 
            cb.setChecked(True)

        # Кнопка
        self.btn_gen = QPushButton("Сгенерировать пароль")
        self.btn_gen.clicked.connect(self.generate_password)
        self.btn_gen.setStyleSheet("background-color: #4CAF50; color: white; font-weight: bold;")

        # Таблица истории
        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels(["Пароль", "Длина"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        # Сборка интерфейса
        layout.addWidget(self.len_label)
        layout.addWidget(self.slider)
        layout.addWidget(self.cb_digits)
        layout.addWidget(self.cb_lower)
        layout.addWidget(self.cb_upper)
        layout.addWidget(self.cb_symbols)
        layout.addWidget(self.btn_gen)
        layout.addWidget(QLabel("История:"))
        layout.addWidget(self.table)

        self.setLayout(layout)

    def generate_password(self):
        chars = ""
        if self.cb_digits.isChecked(): chars += string.digits
        if self.cb_lower.isChecked(): chars += string.ascii_lowercase
        if self.cb_upper.isChecked(): chars += string.ascii_uppercase
        if self.cb_symbols.isChecked(): chars += string.punctuation

        if not chars:
            QMessageBox.warning(self, "Ошибка", "Выберите хотя бы один тип символов!")
            return

        length = self.slider.value()
        password = "".join(random.choice(chars) for _ in range(length))
        
        self.add_to_history(password)

    def add_to_history(self, pwd):
        # Добавление в таблицу
        row = self.table.rowCount()
        self.table.insertRow(row)
        self.table.setItem(row, 0, QTableWidgetItem(pwd))
        self.table.setItem(row, 1, QTableWidgetItem(str(len(pwd))))
        self.save_history()

    def save_history(self):
        history = []
        for i in range(self.table.rowCount()):
            history.append({
                "password": self.table.item(i, 0).text(),
                "length": self.table.item(i, 1).text()
            })
        with open(self.history_file, "w") as f:
            json.dump(history, f)

    def load_history(self):
        try:
            with open(self.history_file, "r") as f:
                history = json.load(f)
                for item in history:
                    row = self.table.rowCount()
                    self.table.insertRow(row)
                    self.table.setItem(row, 0, QTableWidgetItem(item["password"]))
                    self.table.setItem(row, 1, QTableWidgetItem(item["length"]))
        except FileNotFoundError:
            pass

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PasswordGenerator()
    window.show()
    sys.exit(app.exec())
