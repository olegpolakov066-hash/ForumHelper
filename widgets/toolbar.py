from PyQt6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QPushButton
)


class ToolBar(QWidget):

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        self.addButton = QPushButton("➕ Добавить")
        self.favoriteButton = QPushButton("⭐ Избранное")
        self.settingsButton = QPushButton("⚙ Настройки")

        for button in (
            self.addButton,
            self.favoriteButton,
            self.settingsButton
        ):
            button.setMinimumHeight(38)
            button.setStyleSheet("""
                QPushButton{
                    background:#f7b500;
                    color:black;
                    border:none;
                    border-radius:8px;
                    font-weight:bold;
                    padding:8px 14px;
                }

                QPushButton:hover{
                    background:#ffd54f;
                }

                QPushButton:pressed{
                    background:#d89b00;
                }
            """)

            layout.addWidget(button)