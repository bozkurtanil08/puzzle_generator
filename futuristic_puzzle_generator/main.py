import sys
import os
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QListWidget, QStackedWidget, QListWidgetItem, QPushButton, QLabel
from PyQt5.QtCore import Qt, QSize, QTimer
from PyQt5.QtGui import QIcon

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Futuristic Puzzle Generator")
        self.setGeometry(100, 100, 1200, 800)

        # Main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout(main_widget)

        # Sidebar
        sidebar = QListWidget()
        sidebar.setFixedWidth(200)
        main_layout.addWidget(sidebar)

        # Content area
        self.content = QStackedWidget()
        main_layout.addWidget(self.content, 1) # Add stretch factor

        # Right Panel
        right_panel = QWidget()
        right_panel.setFixedWidth(220)
        right_panel_layout = QVBoxLayout(right_panel)
        main_layout.addWidget(right_panel)

        # --- Right Panel Widgets ---
        export_button = QPushButton("Export")
        save_button = QPushButton("Save")
        refresh_button = QPushButton("Refresh")
        status_bar = QLabel("Status: Ready")

        right_panel_layout.addWidget(export_button)
        right_panel_layout.addWidget(save_button)
        right_panel_layout.addWidget(refresh_button)
        right_panel_layout.addStretch()
        right_panel_layout.addWidget(status_bar)


        # Connect sidebar to content area
        sidebar.currentRowChanged.connect(self.content.setCurrentIndex)

        # Add modules to sidebar and content area
        from futuristic_puzzle_generator.modules.ai_description_generator import AiDescriptionGenerator
        from futuristic_puzzle_generator.modules.cover_creator import CoverCreator
        from futuristic_puzzle_generator.modules.journal_builder import JournalBuilder
        from futuristic_puzzle_generator.modules.geometric_coloring_page_generator import GeometricColoringPageGenerator
        from futuristic_puzzle_generator.modules.mandala_generator import MandalaGenerator
        from futuristic_puzzle_generator.modules.lined_journal_creator import LinedJournalCreator
        from futuristic_puzzle_generator.modules.planner_tool import PlannerTool
        from futuristic_puzzle_generator.modules.dot_grid_maker import DotGridMaker
        from futuristic_puzzle_generator.modules.kdp_page_guide_generator import KdpPageGuideGenerator
        from futuristic_puzzle_generator.modules.bingo_card_generator import BingoCardGenerator

        modules = [
            AiDescriptionGenerator(),
            CoverCreator(),
            JournalBuilder(),
            GeometricColoringPageGenerator(),
            MandalaGenerator(),
            LinedJournalCreator(),
            PlannerTool(),
            DotGridMaker(),
            KdpPageGuideGenerator(),
            BingoCardGenerator()
        ]

        for module in modules:
            self.add_module(sidebar, module.get_name(), module.get_widget())

        # Apply stylesheet
        with open("futuristic_puzzle_generator/styles/style.qss", "r") as f:
            self.setStyleSheet(f.read())

    def add_module(self, sidebar, name, widget):
        item = QListWidgetItem(name)
        item.setSizeHint(QSize(0, 50))
        sidebar.addItem(item)
        self.content.addWidget(widget)

if __name__ == "__main__":
    # Add the project root to the Python path
    project_root = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.dirname(project_root))

    app = QApplication(sys.argv)

    # Show splash screen
    from futuristic_puzzle_generator.splash import SplashScreen
    splash = SplashScreen()
    splash.show()

    # Close splash screen after 3 seconds
    QTimer.singleShot(3000, splash.close)

    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
