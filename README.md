# Prorct
Соколова Елена

○ Ползунок длины пароля

○ Чекбоксы для выбора символов (цифры, буквы, спецсимволы)

○ Кнопка генерации

○ Таблица истории

○def generate_password(self):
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
