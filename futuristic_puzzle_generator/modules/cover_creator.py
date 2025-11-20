from PyQt5.QtWidgets import (QWidget, QLabel, QVBoxLayout, QLineEdit, QPushButton, 
                             QComboBox, QColorDialog, QFileDialog, QFontDialog, 
                             QSlider, QCheckBox, QHBoxLayout, QMessageBox)
from PyQt5.QtGui import QColor, QFont, QPixmap, QPainter, QImage
from PyQt5.QtCore import Qt
from .base_module import BaseModule
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4, landscape
from reportlab.lib.utils import ImageReader

class CoverCreator(BaseModule):
    def __init__(self):
        super().__init__()

    def get_name(self):
        return "Cover Creator"

    def get_widget(self):
        widget = QWidget()
        main_layout = QVBoxLayout(widget)

        # Inputs
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Enter Book Title")
        main_layout.addWidget(self.title_input)

        self.subtitle_input = QLineEdit()
        self.subtitle_input.setPlaceholderText("Enter Subtitle")
        main_layout.addWidget(self.subtitle_input)

        self.author_input = QLineEdit()
        self.author_input.setPlaceholderText("Enter Author Name")
        main_layout.addWidget(self.author_input)

        # Templates
        self.template_combo = QComboBox()
        self.template_combo.addItems(["KDP", "A4", "Square", "Landscape"])
        main_layout.addWidget(self.template_combo)

        # Background Options
        self.bg_color_button = QPushButton("Background Color")
        self.bg_color_button.clicked.connect(self.select_bg_color)
        main_layout.addWidget(self.bg_color_button)

        self.bg_texture_button = QPushButton("Background Texture")
        self.bg_texture_button.clicked.connect(self.select_bg_texture)
        main_layout.addWidget(self.bg_texture_button)

        self.bg_image_button = QPushButton("Upload Background Image")
        self.bg_image_button.clicked.connect(self.upload_bg_image)
        main_layout.addWidget(self.bg_image_button)

        # Font Options
        self.font_button = QPushButton("Select Title Font")
        self.font_button.clicked.connect(self.select_font)
        main_layout.addWidget(self.font_button)

        self.font_size_slider = QSlider(Qt.Horizontal)
        self.font_size_slider.setRange(10, 100)
        main_layout.addWidget(self.font_size_slider)

        # Output Options
        self.export_pdf_button = QPushButton("Export as PDF")
        self.export_pdf_button.clicked.connect(self.export_pdf)
        main_layout.addWidget(self.export_pdf_button)

        self.export_png_button = QPushButton("Export as PNG")
        self.export_png_button.clicked.connect(self.export_png)
        main_layout.addWidget(self.export_png_button)

        # Preview Area
        self.preview_label = QLabel()
        self.preview_label.setFixedSize(400, 600)
        self.preview_label.setStyleSheet("border: 1px solid black;")
        main_layout.addWidget(self.preview_label, alignment=Qt.AlignCenter)

        self.update_preview()

        return widget

    def update_preview(self):
        # Get values from UI
        template = self.template_combo.currentText()
        title = self.title_input.text()
        subtitle = self.subtitle_input.text()
        author = self.author_input.text()
        # Get other values like colors, fonts, etc.

        # Create a blank image
        width, height = self.get_template_size(template)
        image = Image.new('RGB', (width, height), color='white')
        draw = ImageDraw.Draw(image)

        # Draw elements
        # This is a simplified drawing logic. A real implementation would be more complex.
        try:
            title_font = ImageFont.truetype("Arial.ttf", 40)
            subtitle_font = ImageFont.truetype("Arial.ttf", 20)
            author_font = ImageFont.truetype("Arial.ttf", 15)
        except IOError:
            title_font = ImageFont.load_default()
            subtitle_font = ImageFont.load_default()
            author_font = ImageFont.load_default()


        draw.text((width/2, height/4), title, font=title_font, fill='black', anchor='ms')
        draw.text((width/2, height/2), subtitle, font=subtitle_font, fill='black', anchor='ms')
        draw.text((width/2, 3*height/4), author, font=author_font, fill='black', anchor='ms')

        # Convert to QPixmap for display
        qimage = QImage(image.tobytes(), image.width, image.height, QImage.Format_RGB888)
        pixmap = QPixmap.fromImage(qimage)
        self.preview_label.setPixmap(pixmap.scaled(self.preview_label.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation))

    def get_template_size(self, template):
        if template == "KDP":
            return (1875, 2813) # 6x9 inches at 300 DPI
        elif template == "A4":
            return (2480, 3508) # A4 at 300 DPI
        elif template == "Square":
            return (2400, 2400) # 8x8 inches at 300 DPI
        elif template == "Landscape":
            return (3508, 2480) # A4 landscape at 300 DPI
        return (1875, 2813) # Default to KDP

    def select_bg_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            # Logic to apply background color
            self.update_preview()

    def select_bg_texture(self):
        # Logic to select a background texture
        self.update_preview()

    def upload_bg_image(self):
        options = QFileDialog.Options()
        options |= QFileDialog.DontUseNativeDialog
        file_name, _ = QFileDialog.getOpenFileName(self.get_widget(), "Open Image", "", "Image Files (*.png *.jpg *.bmp)", options=options)
        if file_name:
            # Logic to handle uploaded image
            self.update_preview()

    def select_font(self):
        font, ok = QFontDialog.getFont()
        if ok:
            # Logic to apply font
            self.update_preview()

    def export_pdf(self):
        options = QFileDialog.Options()
        options |= QFileDialog.DontUseNativeDialog
        file_path, _ = QFileDialog.getSaveFileName(self.get_widget(), "Save Cover as PDF", "", "PDF Files (*.pdf);;All Files (*)", options=options)

        if file_path:
            template = self.template_combo.currentText()
            width, height = self.get_template_size(template)
            
            c = canvas.Canvas(file_path, pagesize=(width, height))
            
            # This is a simplified drawing logic. A real implementation would be more complex.
            # For a real implementation, you would draw the image created in update_preview onto the canvas.
            
            c.drawString(100, height - 100, self.title_input.text())
            c.drawString(100, height - 200, self.subtitle_input.text())
            c.drawString(100, height - 300, self.author_input.text())
            
            c.save()
            QMessageBox.information(self.get_widget(), "Saved", "Cover saved successfully as PDF.")

    def export_png(self):
        options = QFileDialog.Options()
        options |= QFileDialog.DontUseNativeDialog
        file_path, _ = QFileDialog.getSaveFileName(self.get_widget(), "Save Cover as PNG", "", "PNG Files (*.png);;All Files (*)", options=options)

        if file_path:
            template = self.template_combo.currentText()
            width, height = self.get_template_size(template)
            image = Image.new('RGB', (width, height), color='white')
            draw = ImageDraw.Draw(image)

            try:
                title_font = ImageFont.truetype("Arial.ttf", 120)
                subtitle_font = ImageFont.truetype("Arial.ttf", 60)
                author_font = ImageFont.truetype("Arial.ttf", 40)
            except IOError:
                title_font = ImageFont.load_default()
                subtitle_font = ImageFont.load_default()
                author_font = ImageFont.load_default()

            draw.text((width/2, height/4), self.title_input.text(), font=title_font, fill='black', anchor='ms')
            draw.text((width/2, height/2), self.subtitle_input.text(), font=subtitle_font, fill='black', anchor='ms')
            draw.text((width/2, 3*height/4), self.author_input.text(), font=author_font, fill='black', anchor='ms')
            
            image.save(file_path, 'PNG')
            QMessageBox.information(self.get_widget(), "Saved", "Cover saved successfully as PNG.")
