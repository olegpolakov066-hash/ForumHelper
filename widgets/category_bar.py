from PyQt6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QPushButton,
    QScrollArea
)


class CategoryBar(QScrollArea):

    def __init__(self, categories, callback):
        super().__init__()

        self.callback = callback

        self.setWidgetResizable(True)
        self.setHorizontalScrollBarPolicy(
            self.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self.setVerticalScrollBarPolicy(
            self.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self.setFrameShape(self.Shape.NoFrame)

        container = QWidget()
        self.layout = QHBoxLayout(container)
        self.layout.setContentsMargins(0, 0, 0, 0)
        self.layout.setSpacing(8)

        self.buttons = []

        for category in categories:

            button = QPushButton(category)

            button.setCheckable(True)

            if category == "Все":
                button.setChecked(True)

            button.clicked.connect(
                lambda checked, c=category: self.select(c)
            )

            button.setStyleSheet("""
                QPushButton{
                    background:#2f2f2f;
                    color:white;
                    border:1px solid #444;
                    border-radius:8px;
                    padding:8px 16px;
                }

                QPushButton:hover{
                    border:1px solid #f7b500;
                }

                QPushButton:checked{
                    background:#f7b500;
                    color:black;
                    font-weight:bold;
                }
            """)

            self.layout.addWidget(button)
            self.buttons.append(button)

        self.layout.addStretch()

        self.setWidget(container)

    def select(self, category):

        for button in self.buttons:
            button.setChecked(button.text() == category)

        self.callback(category)