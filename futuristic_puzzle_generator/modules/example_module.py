from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout
from .base_module import BaseModule

class ExampleModule(BaseModule):
    def __init__(self):
        super().__init__()

    def get_name(self):
        return "Example Module"

    def get_widget(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        label = QLabel("This is an example module.")
        layout.addWidget(label)
        return widget
