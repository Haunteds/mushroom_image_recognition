from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QMainWindow,
    QPushButton,
    QLabel,
    QLineEdit,
    QGridLayout,
    QFileDialog
)
from PyQt5.QtCore import QSize, Qt
from PyQt5.QtGui import QPixmap
import sys


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mushroom recognition")

        self.selected_photo_file = ""

        self.button_size = (200, 50)

        self.setMinimumSize(QSize(800, 800))
        self.setMaximumSize(QSize(1200, 1200))

        self.image_label = QLabel()
        self.image_label.setText("Image will be here")
        self.image_label.setMinimumSize(300, 300)
        self.image_label.setScaledContents(False)

        self.load_photo_button = QPushButton("Select a picture")
        self.load_photo_button.clicked.connect(self.load_button_pressed)
        self.load_photo_button.setMaximumSize(self.button_size[0], self.button_size[1])

        self.analyze_button = QPushButton("Analyze")
        self.analyze_button.clicked.connect(self.analyze_button_pressed)
        self.analyze_button.setMaximumSize(self.button_size[0], self.button_size[1])

        self.grid_layout = QGridLayout()
        self.grid_layout.setHorizontalSpacing(80)
        self.grid_layout.setColumnMinimumWidth(1, 20)
        self.grid_layout.setColumnMinimumWidth(2, 20)
        self.grid_layout.addWidget(self.load_photo_button, 0, 0)
        self.grid_layout.addWidget(self.analyze_button, 0, 3)
        self.grid_layout.addWidget(self.image_label, 2, 0)

        self.container = QWidget()
        self.container.setLayout(self.grid_layout)

        self.setCentralWidget(self.container)

    def load_button_pressed(self):
        print("clicked")
        self.open_file_dialog()


    @staticmethod
    def analyze_button_pressed():
        print("analyzing")

    def open_file_dialog(self):
        # Returns file path and the filter used.
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select a photo",
            "",
            "Images (*.png *.jpg)")

        if file_path:
            pixmap = QPixmap(file_path)

            if not pixmap.isNull():
                scaled_pixmap = pixmap.scaled(self.image_label.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.image_label.setPixmap(scaled_pixmap)
                self.image_label.adjustSize()
            else:
                self.image_label.setText("Image loading failed")



app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()