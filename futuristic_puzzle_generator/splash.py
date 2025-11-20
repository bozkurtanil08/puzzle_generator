import sys
from PyQt5.QtWidgets import QSplashScreen, QApplication
from PyQt5.QtGui import QPixmap, QFont
from PyQt5.QtCore import Qt, QTimer

class SplashScreen(QSplashScreen):
    def __init__(self):
        super().__init__(QPixmap("futuristic_puzzle_generator/assets/splash.png"))
        self.showMessage("Initializing JARVIS Puzzle System...", Qt.AlignBottom | Qt.AlignCenter, Qt.white)
        self.setFont(QFont("Arial", 16))

    def show_message(self, message):
        self.showMessage(message, Qt.AlignBottom | Qt.AlignCenter, Qt.white)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    splash = SplashScreen()
    splash.show()

    def update_splash():
        if splash.isVisible():
            splash.show_message("Loading Modules... ✅")
        else:
            timer.stop()

    timer = QTimer()
    timer.timeout.connect(update_splash)
    timer.start(1000)

    QTimer.singleShot(3000, splash.close)
    sys.exit(app.exec_())
