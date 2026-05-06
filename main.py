from PySide2.QtWidgets import QMainWindow, QApplication
from mainwindow import MainWindow
import sys

#Aplicacion de Qt
app = QApplication()

#Se crea un boton con la palabra Hola
#crea una nueva ventana de QmainWindow
window = MainWindow()

#se hace visible el boton
window.show()

#Qt loop
sys.exit(app.exec_())

#pyside2-uic mainwindow.ui > ui_mainwindow.py
