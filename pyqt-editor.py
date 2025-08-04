# Importando módulos
import os
from PyQt5.QtWidgets import QApplication, QWidget, QFileDialog, QLabel, QPushButton, QListWidget, QComboBox, QHBoxLayout, QVBoxLayout
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PIL import Image, ImageFilter, ImageEnhance
#

# Configurações do App
#class ImageEditor(QWidget):
app = QApplication([])
main_window = QWidget()
main_window.setWindowTitle("PhotoQt")
main_window.resize(900, 700)

# Todos os objetos/widgets do app
btn_folder = QPushButton("Pasta")
file_list = QListWidget()

btn_left = QPushButton("Esquerda")
btn_right = QPushButton("Direita")
mirror = QPushButton("Inverter")
sharpness = QPushButton("Nitidez")
gray = QPushButton("B/P")
saturation = QPushButton("Cor")
contrast = QPushButton("Contraste")
blur = QPushButton("Borrão")

# Dropdown Box
filter_box = QComboBox()
filter_box.addItem("Original")
filter_box.addItem("Esquerda")
filter_box.addItem("Direita")
filter_box.addItem("Inverter")
filter_box.addItem("Nitidez")
filter_box.addItem("B/P")
filter_box.addItem("Cor")
filter_box.addItem("Contraste")
filter_box.addItem("Borrão")

picture_box = QLabel("A imagem vai aparecer aqui!")


# Design do app
master_layout = QHBoxLayout()

col1 = QVBoxLayout()
col2 = QVBoxLayout()

col1.addWidget(btn_folder)
col1.addWidget(file_list)
col1.addWidget(filter_box)
col1.addWidget(btn_left)
col1.addWidget(btn_right)
col1.addWidget(mirror)
col1.addWidget(sharpness)
col1.addWidget(gray)
col1.addWidget(saturation)
col1.addWidget(contrast)
col1.addWidget(blur)

col2.addWidget(picture_box)

master_layout.addLayout(col1, 20)
master_layout.addLayout(col2, 80)

main_window.setLayout(master_layout)

# Funcionalidade do App


working_directory = ""

# Filtrar arquivos e extensões
def filter(files, extensions):
    results = []
    for file in files:
        for ext in extensions:
            if file.endswith(ext):
                results.append(file)
    return results


# Escolha o atual diretório de trabalho

def getWorkDirectory():
    global working_directory
    working_directory = QFileDialog.getExistingDirectory()
    extensions = ['.jpg','.jpeg','.png','.svg']
    filenames = filter(os.listdir(working_directory), extensions)
    file_list.clear()
    for filename in filenames:
        file_list.addItem(filename)


# Classe Editor com todos os métodos de edição de imagem

class Editor():
    def __init__(self):
        self.image = None
        self.original = None
        self.filename = None
        self.save_folder = "edits/"

    def load_image(self, filename):
        self.filename = filename
        fullname = os.path.join(working_directory, self.filename)
        self.image = Image.open(fullname)
        self.original = self.image.copy()

    def save_image(self):
        path = os.path.join(working_directory, self.save_folder)
        if not(os.path.exists(path) or os.path.isdir(path)):
            os.mkdir(path)
        
        fullname = os.path.join(path, self.filename)
        self.image.save(fullname)

    def show_image(self, path):
        picture_box.hide()
        image = QPixmap(path)
        w, h = picture_box.width(), picture_box.height()
        image = image.scaled(w,h, Qt.KeepAspectRatio)
        picture_box.setPixmap(image)
        picture_box.show()
    
    

    """
    def gray(self):
        self.image = self.image.convert("L")
        self.save_image()
        image_path = os.path.join(working_directory, self.save_folder, self.filename)
        self.show_image(image_path)

    def left(self):
        self.image = self.image.transpose(Image.ROTATE_90)
        self.save_image()
        image_path = os.path.join(working_directory, self.save_folder, self.filename)
        self.show_image(image_path)
    
    def right(self):
        self.image = self.image.transpose(Image.ROTATE_270)
        self.save_image()
        image_path = os.path.join(working_directory, self.save_folder, self.filename)
        self.show_image(image_path)

    def mirror(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.save_image()
        image_path = os.path.join(working_directory, self.save_folder, self.filename)
        self.show_image(image_path)

    def sharp(self):
        self.image = self.image.filter(ImageFilter.SHARPEN)
        self.save_image()
        image_path = os.path.join(working_directory, self.save_folder, self.filename)
        self.show_image(image_path)

    def color(self):
        self.image = ImageEnhance.Color(self.image).enhance(1.2)
        self.save_image()
        image_path = os.path.join(working_directory, self.save_folder, self.filename)
        self.show_image(image_path)

    def contrast(self):
        self.image = ImageEnhance.Contrast(self.image).enhance(1.2)
        self.save_image()
        image_path = os.path.join(working_directory, self.save_folder, self.filename)
        self.show_image(image_path)

    def blur(self):
        self.image = self.image.filter(ImageFilter.BLUR)
        self.save_image()
        image_path = os.path.join(working_directory, self.save_folder, self.filename)
        self.show_image(image_path)
    """

    def transformImage(self, transformation):
        transformations = {
            "B/P": lambda image: image.convert("L"),
            "Cor": lambda image: ImageEnhance.Color(image).enhance(1.2),
            "Contraste": lambda image: ImageEnhance.Contrast(image).enhance(1.2),
            "Borrão": lambda image: image.filter(ImageFilter.BLUR),
            "Esquerda": lambda image: image.transpose(Image.ROTATE_90),
            "Direita": lambda image: image.transpose(Image.ROTATE_270),
            "Inverter": lambda image: image.transpose(Image.FLIP_LEFT_RIGHT),
            "Nitidez": lambda image: image.filter(ImageFilter.SHARPEN)
        }
        transform_function = transformations.get(transformation)
        if transform_function:
            self.image = transform_function(self.image)
            self.save_image()
        
        self.save_image()
        image_path = os.path.join(working_directory, self.save_folder, self.filename)
        self.show_image(image_path)


    def apply_filter(self, filter_name):
        if filter_name == "Original":
            self.image = self.original.copy()
        else:
            mapping = {
                "B/P": lambda image: image.convert("L"),
                "Cor": lambda image: ImageEnhance.Color(image).enhance(1.2),
                "Contraste": lambda image: ImageEnhance.Contrast(image).enhance(1.2),
                "Borrão": lambda image: image.filter(ImageFilter.BLUR),
                "Esquerda": lambda image: image.transpose(Image.ROTATE_90),
                "Direita": lambda image: image.transpose(Image.ROTATE_270),
                "Inverter": lambda image: image.transpose(Image.FLIP_LEFT_RIGHT),
                "Nitidez": lambda image: image.filter(ImageFilter.SHARPEN)
            }
            filter_function = mapping.get(filter_name)
            if filter_function:
                self.image = filter_function(self.image)
                self.save_image()
                image_path = os.path.join(working_directory, self.save_folder, self.filename)
                self.show_image(image_path)
            pass

        self.save_image()
        image_path = os.path.join(working_directory, self.save_folder, self.filename)
        self.show_image(image_path)


def handle_filter():
    if file_list.currentRow() >= 0:
        select_filter = filter_box.currentText()
        main.apply_filter(select_filter)


def displayImage():
    if file_list.currentRow() >= 0:
        filename = file_list.currentItem().text()
        main.load_image(filename)
        main.show_image(os.path.join(working_directory, main.filename))


main = Editor()

btn_folder.clicked.connect(getWorkDirectory)
file_list.currentRowChanged.connect(displayImage)
filter_box.currentTextChanged.connect(handle_filter)

gray.clicked.connect(lambda: main.transformImage("B/P"))
btn_left.clicked.connect(lambda: main.transformImage("Esquerda"))
btn_right.clicked.connect(lambda: main.transformImage("Direita"))
mirror.clicked.connect(lambda: main.transformImage("Inverter"))
sharpness.clicked.connect(lambda: main.transformImage("Nitidez"))
saturation.clicked.connect(lambda: main.transformImage("Cor"))
contrast.clicked.connect(lambda: main.transformImage("Contraste"))
blur.clicked.connect(lambda: main.transformImage("Borrão"))

main_window.show()
app.exec_()