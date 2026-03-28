from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QListWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFileDialog
)
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
import os
from image_editor import ImageEditor

class App():
    def __init__(self):
        # Configurations
        self.app = QApplication([])
        self.window = QWidget()
        self.window.setWindowTitle("My Image Editor")
        self.window.resize(700, 500)
        
        # Create the editor instance
        self.editor = ImageEditor()

        self.init_ui()
        self.connect_events()

    def init_ui(self):
        # Interface
        main_layout = QHBoxLayout()
        left_layout = QVBoxLayout()
        right_layout = QVBoxLayout()
        main_layout.addLayout(left_layout)
        main_layout.addLayout(right_layout)

        # Buttons
        self.folder_btn = QPushButton("Folder")
        self.left_btn = QPushButton("Left")
        self.right_btn = QPushButton("Right")
        self.mirror_btn = QPushButton("Mirror")
        self.sharpen_btn = QPushButton("Sharpness")
        self.bw_btn = QPushButton("B&W")

        self.file_list = QListWidget()
        self.image_label = QLabel()

        # Add widgets to layouts
        left_layout.addWidget(self.folder_btn)
        left_layout.addWidget(self.file_list)
        
        right_layout.addWidget(self.image_label)

        btn_wrapper = QHBoxLayout()
        btn_wrapper.addWidget(self.left_btn)
        btn_wrapper.addWidget(self.right_btn)
        btn_wrapper.addWidget(self.mirror_btn)
        btn_wrapper.addWidget(self.sharpen_btn)
        btn_wrapper.addWidget(self.bw_btn)

        right_layout.addLayout(btn_wrapper)
        
        self.window.setLayout(main_layout)

    def list_file_names(self):
        selected_folder = QFileDialog.getExistingDirectory()
        filenames = os.listdir(selected_folder)
        self.file_list.clear()
        for filename in filenames:
            self.file_list.addItem(filename)

    def show_image(self, path = None):
        # path is either 'images' or 'output'
        if not isinstance(path, str) or path != "output": 
            path = "images"

        file_name = self.file_list.currentItem().text()
        
        # Create pixmap image and load it to image_label
        pixmapimage = QPixmap(os.path.join(f"./{path}/{file_name}"))
        w, h = self.image_label.width(), self.image_label.height()
        pixmapimage = pixmapimage.scaled(w, h, Qt.KeepAspectRatio)
        
        self.image_label.setPixmap(pixmapimage)
        self.image_label.show()

        # Save the image to the editor
        self.editor.load_image(file_name)
    
    def turn_bw(self):
        self.editor.do_bw()
        self.show_image("output")
        
    def turn_left(self):
        self.editor.do_left()
        self.show_image("output")
    
    def turn_right(self):   
        self.editor.do_right()
        self.show_image("output")

    def flip_image(self):
        self.editor.do_flip()
        self.show_image("output")
    
    def sharpen_image(self):
        self.editor.do_sharpen()
        self.show_image("output")

    def connect_events(self):
        self.folder_btn.clicked.connect(self.list_file_names)
        self.bw_btn.clicked.connect(self.turn_bw)
        # Connect remaining methods to specific buttons on the interface
        self.left_btn.clicked.connect(self.turn_left)
        self.right_btn.clicked.connect(self.turn_right)
        self.mirror_btn.clicked.connect(self.flip_image)
        self.sharpen_btn.clicked.connect(self.sharpen_image)

        self.file_list.currentItemChanged.connect(self.show_image)

    def run(self):
        # Execution
        self.window.show()
        self.app.exec()

if __name__ == "__main__":
    app = App()
    app.run()
    