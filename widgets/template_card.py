from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QAction
from PyQt6.QtWidgets import (
    QApplication,
    QFrame,
    QLabel,
    QMenu,
    QVBoxLayout,
)


class TemplateCard(QFrame):

    copied = pyqtSignal(dict)
    editRequested = pyqtSignal(dict)
    deleteRequested = pyqtSignal(dict)
    favoriteRequested = pyqtSignal(dict)
    viewRequested = pyqtSignal(dict)

    def __init__(self, template):
        super().__init__()

        self.template = template

        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumSize(180, 90)
        self.setMaximumWidth(220)

        self.setStyleSheet("""
        QFrame{
            background:#2b2b2b;
            border:1px solid #404040;
            border-radius:12px;
        }

        QFrame:hover{
            border:2px solid #f7b500;
            background:#343434;
        }

        QLabel{
            background:transparent;
            border:none;
        }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 10, 12, 10)

        title = template["title"]

        if template.get("favorite", False):
            title = "⭐ " + title

        self.titleLabel = QLabel(title)
        self.titleLabel.setStyleSheet("""
            font-size:16px;
            font-weight:bold;
            color:white;
        """)

        self.categoryLabel = QLabel(template["category"])
        self.categoryLabel.setStyleSheet("""
            color:#aaaaaa;
            font-size:11px;
        """)

        layout.addWidget(self.titleLabel)
        layout.addStretch()
        layout.addWidget(self.categoryLabel)

        self.setToolTip(template["text"])

    def mousePressEvent(self, event):

        if event.button() == Qt.MouseButton.LeftButton:

            QApplication.clipboard().setText(
                self.template["text"]
            )

            self.copied.emit(self.template)

        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event):

        if event.button() == Qt.MouseButton.LeftButton:
            self.viewRequested.emit(self.template)

        super().mouseDoubleClickEvent(event)

    def contextMenuEvent(self, event):

        menu = QMenu(self)

        editAction = QAction("✏️ Редактировать", self)
        favAction = QAction("⭐ В избранное", self)
        deleteAction = QAction("🗑️ Удалить", self)

        menu.addAction(editAction)
        menu.addAction(favAction)
        menu.addSeparator()
        menu.addAction(deleteAction)

        editAction.triggered.connect(
            lambda: self.editRequested.emit(self.template)
        )

        favAction.triggered.connect(
            lambda: self.favoriteRequested.emit(self.template)
        )

        deleteAction.triggered.connect(
            lambda: self.deleteRequested.emit(self.template)
        )

        menu.exec(event.globalPos())