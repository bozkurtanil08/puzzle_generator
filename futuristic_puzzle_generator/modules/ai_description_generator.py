import g4f
import asyncio
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QTextEdit, QHBoxLayout, QFileDialog, QMessageBox
from PyQt5.QtGui import QClipboard
from PyQt5.QtCore import QThread, pyqtSignal

from .base_module import BaseModule

class G4FThread(QThread):
    finished = pyqtSignal(str)

    def __init__(self, title, theme, keywords):
        super().__init__()
        self.title = title
        self.theme = theme
        self.keywords = keywords

    def run(self):
        try:
            response = asyncio.run(self.get_response())
            self.finished.emit(response)
        except Exception as e:
            self.finished.emit(f"An error occurred: {e}")

    async def get_response(self):
        return await g4f.ChatCompletion.create_async(
            model=g4f.models.gpt_35_turbo,
            messages=[{"role": "user", "content": f"Generate a product description for a book with the title '{self.title}', theme '{self.theme}', and keywords '{self.keywords}'."}],
        )

class AiDescriptionGenerator(BaseModule):
    def __init__(self):
        super().__init__()

    def get_name(self):
        return "AI Description Generator"

    def get_widget(self):
        widget = QWidget()
        main_layout = QVBoxLayout(widget)

        # Inputs
        input_layout = QVBoxLayout()
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Enter Book Title")
        input_layout.addWidget(self.title_input)

        self.theme_input = QLineEdit()
        self.theme_input.setPlaceholderText("Enter Theme")
        input_layout.addWidget(self.theme_input)

        self.keywords_input = QLineEdit()
        self.keywords_input.setPlaceholderText("Enter Keywords (comma-separated)")
        input_layout.addWidget(self.keywords_input)

        main_layout.addLayout(input_layout)

        # Generate Button
        self.generate_button = QPushButton("Generate Description")
        self.generate_button.clicked.connect(self.generate_description)
        main_layout.addWidget(self.generate_button)

        # Output
        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        main_layout.addWidget(self.output_text)

        # Action Buttons
        action_layout = QHBoxLayout()
        self.copy_button = QPushButton("Copy Text")
        self.copy_button.clicked.connect(self.copy_text)
        action_layout.addWidget(self.copy_button)

        self.save_button = QPushButton("Save as TXT")
        self.save_button.clicked.connect(self.save_text)
        action_layout.addWidget(self.save_button)

        main_layout.addLayout(action_layout)

        return widget

    def generate_description(self):
        title = self.title_input.text()
        theme = self.theme_input.text()
        keywords = self.keywords_input.text()

        self.output_text.setText("Generating description...")
        self.g4f_thread = G4FThread(title, theme, keywords)
        self.g4f_thread.finished.connect(self.on_g4f_finished)
        self.g4f_thread.start()

    def on_g4f_finished(self, description):
        self.output_text.setText(description)

    def copy_text(self):
        clipboard = QClipboard()
        clipboard.setText(self.output_text.toPlainText())
        QMessageBox.information(self.get_widget(), "Copied", "Description copied to clipboard.")

    def save_text(self):
        text = self.output_text.toPlainText()
        if not text:
            QMessageBox.warning(self.get_widget(), "Empty Content", "There is no description to save.")
            return

        options = QFileDialog.Options()
        options |= QFileDialog.DontUseNativeDialog
        file_path, _ = QFileDialog.getSaveFileName(self.get_widget(), "Save Description", "", "Text Files (*.txt);;All Files (*)", options=options)

        if file_path:
            with open(file_path, 'w') as f:
                f.write(text)
            QMessageBox.information(self.get_widget(), "Saved", "Description saved successfully.")
