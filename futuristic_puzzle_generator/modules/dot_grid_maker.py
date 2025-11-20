from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout
from .base_module import BaseModule

class DotGridMaker(BaseModule):
    def __init__(self):
        super().__init__()

    def get_name(self):
        return "Dot Grid Maker"

    def get_widget(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        label = QLabel("Dot Grid Maker Module - UI Placeholder")
        layout.addWidget(label)
        return widget
