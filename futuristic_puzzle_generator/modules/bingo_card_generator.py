from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout
from .base_module import BaseModule

class BingoCardGenerator(BaseModule):
    def __init__(self):
        super().__init__()

    def get_name(self):
        return "Bingo Card Generator"

    def get_widget(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        label = QLabel("Bingo Card Generator Module - UI Placeholder")
        layout.addWidget(label)
        return widget
