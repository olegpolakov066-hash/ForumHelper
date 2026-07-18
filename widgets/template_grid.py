from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QWidget, QGridLayout

from widgets.template_card import TemplateCard


class TemplateGrid(QWidget):

    copied = pyqtSignal(dict)
    editRequested = pyqtSignal(dict)
    deleteRequested = pyqtSignal(dict)
    favoriteRequested = pyqtSignal(dict)
    viewRequested = pyqtSignal(dict)

    def __init__(self, templates):
        super().__init__()

        self.templates = templates
        self.cards = []

        self.grid = QGridLayout(self)
        self.grid.setContentsMargins(10, 10, 10, 10)
        self.grid.setHorizontalSpacing(12)
        self.grid.setVerticalSpacing(12)

        self.build()

    def build(self):

        row = 0
        col = 0

        for template in self.templates:

            card = TemplateCard(template)

            card.copied.connect(self.copied.emit)
            card.editRequested.connect(self.editRequested.emit)
            card.deleteRequested.connect(self.deleteRequested.emit)
            card.favoriteRequested.connect(self.favoriteRequested.emit)
            card.viewRequested.connect(self.viewRequested.emit)

            self.cards.append((card, template))

            self.grid.addWidget(card, row, col)

            col += 1

            if col >= 3:
                col = 0
                row += 1

    def filter(self, text="", category="Все"):

        text = text.lower().strip()

        for card, template in self.cards:

            visible = (
                (
                    text in template["title"].lower()
                    or text in template["text"].lower()
                    or text in template["category"].lower()
                )
                and
                (
                    category == "Все"
                    or template["category"] == category
                )
            )

            card.setVisible(visible)