# Importando módulos
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QListWidget, QComboBox, QHBoxLayout, QVBoxLayout
from PyQt5.QtCore import Qt

# Configurações do App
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




main_window.show()
app.exec_()