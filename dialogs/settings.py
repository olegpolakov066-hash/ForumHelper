from PyQt6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QCheckBox,
)


class SettingsDialog(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Настройки")
        self.resize(350, 250)

        layout = QVBoxLayout(self)

        title = QLabel("⚙ Настройки")
        title.setStyleSheet("""
            font-size:20px;
            font-weight:bold;
        """)
        layout.addWidget(title)

        self.darkTheme = QCheckBox("Тёмная тема")
        self.darkTheme.setChecked(True)

        self.copyNotify = QCheckBox("Показывать уведомление после копирования")
        self.copyNotify.setChecked(True)

        layout.addWidget(self.darkTheme)
        layout.addWidget(self.copyNotify)

        layout.addStretch()

        closeButton = QPushButton("Закрыть")
        closeButton.clicked.connect(self.accept)

        layout.addWidget(closeButton)