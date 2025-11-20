from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout
from .base_module import BaseModule

class JournalBuilder(BaseModule):
    def __init__(self):
        super().__init__()

    def get_name(self):
        return "Journal Builder"

    def get_widget(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        label = QLabel("Journal Builder Module - UI Placeholder")
        layout.addWidget(label)
        return widget
