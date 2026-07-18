from PyQt6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QTextEdit,
    QPushButton,
    QHBoxLayout,
    QApplication
)


class TemplateViewer(QDialog):

    def __init__(self, template, parent=None):
        super().__init__(parent)

        self.template = template

        self.setWindowTitle(template["title"])
        self.resize(520, 430)

        layout = QVBoxLayout(self)

        title = QLabel(f"<h2>{template['title']}</h2>")
        layout.addWidget(title)

        category = QLabel(f"<b>Категория:</b> {template['category']}")
        layout.addWidget(category)

        self.text = QTextEdit()
        self.text.setReadOnly(True)
        self.text.setPlainText(template["text"])

        layout.addWidget(self.text)

        buttons = QHBoxLayout()

        self.copyButton = QPushButton("📋 Копировать")
        self.closeButton = QPushButton("Закрыть")

        buttons.addWidget(self.copyButton)
        buttons.addWidget(self.closeButton)

        layout.addLayout(buttons)

        self.copyButton.clicked.connect(self.copy)
        self.closeButton.clicked.connect(self.close)

    def copy(self):
        QApplication.clipboard().setText(
            self.template["text"]
        )