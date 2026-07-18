from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QScrollArea,
    QMessageBox
)

from dialogs.viewer import TemplateViewer
from storage import Storage
from widgets.category_bar import CategoryBar
from widgets.template_grid import TemplateGrid
from widgets.toolbar import ToolBar
from dialogs.editor import TemplateEditor
from dialogs.settings import SettingsDialog


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.storage = Storage()
        self.templates = self.storage.load()

        self.current_category = "Все"

        self.setWindowTitle("📋 Forum Helper v1.0")
        self.resize(600, 760)

        self.build_ui()

    def build_ui(self):

        layout = QVBoxLayout(self)

        title = QLabel("📋 Forum Helper v1.0")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            font-size:24px;
            font-weight:bold;
            margin:8px;
        """)
        layout.addWidget(title)

        self.toolbar = ToolBar()
        layout.addWidget(self.toolbar)

        self.search = QLineEdit()
        self.search.setPlaceholderText("🔍 Поиск шаблона...")
        self.search.textChanged.connect(self.update_filter)
        layout.addWidget(self.search)

        self.build_categories()

        self.grid = TemplateGrid(self.templates)
        self.connect_grid()

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setWidget(self.grid)
        layout.addWidget(self.scroll)

        self.toolbar.addButton.clicked.connect(self.add_template)
        self.toolbar.favoriteButton.clicked.connect(self.show_favorites)
        self.toolbar.settingsButton.clicked.connect(self.open_settings)

    def build_categories(self):

        categories = ["Все"]

        for template in self.templates:
            if template["category"] not in categories:
                categories.append(template["category"])

        self.category_bar = CategoryBar(
            categories,
            self.change_category
        )

        if self.layout():
            self.layout().addWidget(self.category_bar)

    def connect_grid(self):
        self.grid.copied.connect(self.template_copied)
        self.grid.editRequested.connect(self.edit_template)
        self.grid.deleteRequested.connect(self.delete_template)
        self.grid.favoriteRequested.connect(self.favorite_template)
        self.grid.viewRequested.connect(self.view_template)

    def update_filter(self):
        self.grid.filter(
            self.search.text(),
            self.current_category
        )

    def change_category(self, category):
        self.current_category = category
        self.update_filter()

    def refresh_templates(self):

        self.templates = self.storage.load()

        self.grid.deleteLater()

        self.grid = TemplateGrid(self.templates)

        self.connect_grid()

        self.scroll.setWidget(self.grid)

        # Обновляем категории
        self.category_bar.deleteLater()
        self.build_categories()

        self.update_filter()

    def add_template(self):

        dialog = TemplateEditor(self)

        if dialog.exec():

            self.storage.add(
                dialog.get_template()
            )

            self.refresh_templates()

    def template_copied(self, template):

        QMessageBox.information(
            self,
            "Скопировано",
            f"Шаблон «{template['title']}» скопирован."
        )

    def view_template(self, template):

        dialog = TemplateViewer(
            template,
            self
        )

        dialog.exec()

    def edit_template(self, template):

        index = self.templates.index(template)

        dialog = TemplateEditor(
            self,
            template
        )

        if dialog.exec():

            self.storage.update(
                index,
                dialog.get_template()
            )

            self.refresh_templates()

    def delete_template(self, template):

        answer = QMessageBox.question(
            self,
            "Удаление",
            f"Удалить шаблон «{template['title']}»?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if answer == QMessageBox.StandardButton.Yes:

            index = self.templates.index(template)

            self.storage.remove(index)

            self.refresh_templates()

    def favorite_template(self, template):

        index = self.templates.index(template)

        self.storage.toggle_favorite(index)

        self.refresh_templates()

    def show_favorites(self):

        favorites = self.storage.favorites()

        self.grid.deleteLater()

        self.grid = TemplateGrid(favorites)

        self.connect_grid()

        self.scroll.setWidget(self.grid)

    def open_settings(self):

        QMessageBox.information(
            self,
            "Настройки",
            "Раздел настроек появится в следующей версии."
        )