from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout
from .base_module import BaseModule

class LinedJournalCreator(BaseModule):
    def __init__(self):
        super().__init__()

    def get_name(self):
        return "Lined Journal Creator"

    def get_widget(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        label = QLabel("Lined Journal Creator Module - UI Placeholder")
        layout.addWidget(label)
        return widget
