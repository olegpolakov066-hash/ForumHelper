from PyQt6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QTextEdit,
    QPushButton,
    QHBoxLayout,
    QMessageBox
)


class TemplateEditor(QDialog):

    def __init__(self, parent=None, template=None):
        super().__init__(parent)

        self.setWindowTitle("Редактор шаблона")
        self.resize(500, 450)

        layout = QVBoxLayout(self)

        layout.addWidget(QLabel("Название"))

        self.titleEdit = QLineEdit()

        layout.addWidget(self.titleEdit)

        layout.addWidget(QLabel("Категория"))

        self.categoryEdit = QLineEdit()

        layout.addWidget(self.categoryEdit)

        layout.addWidget(QLabel("Текст"))

        self.textEdit = QTextEdit()

        layout.addWidget(self.textEdit)

        buttons = QHBoxLayout()

        self.saveButton = QPushButton("💾 Сохранить")
        self.cancelButton = QPushButton("Отмена")

        buttons.addWidget(self.saveButton)
        buttons.addWidget(self.cancelButton)

        layout.addLayout(buttons)

        if template:
            self.titleEdit.setText(template["title"])
            self.categoryEdit.setText(template["category"])
            self.textEdit.setPlainText(template["text"])

        self.saveButton.clicked.connect(self.accept_data)
        self.cancelButton.clicked.connect(self.reject)

    def accept_data(self):

        if not self.titleEdit.text().strip():
            QMessageBox.warning(self, "Ошибка", "Введите название.")
            return

        if not self.categoryEdit.text().strip():
            QMessageBox.warning(self, "Ошибка", "Введите категорию.")
            return

        self.accept()

    def get_template(self):

        return {
            "title": self.titleEdit.text(),
            "category": self.categoryEdit.text(),
            "text": self.textEdit.toPlainText()
        }