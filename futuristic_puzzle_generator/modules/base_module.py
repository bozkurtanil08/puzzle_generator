from PyQt5.QtWidgets import QWidget

class BaseModule(QWidget):
    def __init__(self):
        super().__init__()

    def get_name(self):
        raise NotImplementedError

    def get_widget(self):
        raise NotImplementedError
