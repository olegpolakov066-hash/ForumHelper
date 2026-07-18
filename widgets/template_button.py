from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QPushButton, QApplication


class TemplateButton(QPushButton):

    def __init__(self, template):
        super().__init__(template["title"])

        self.template = template

        self.setMinimumHeight(46)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        self.setStyleSheet("""
            QPushButton{
                background:#f7b500;
                color:black;
                border:none;
                border-radius:10px;
                font-size:13px;
                font-weight:bold;
                padding:10px;
            }

            QPushButton:hover{
                background:#ffd54f;
            }

            QPushButton:pressed{
                background:#e5a600;
            }
        """)

        self.clicked.connect(self.copy)

    def copy(self):
        QApplication.clipboard().setText(self.template["text"])