import sys
from PyQt5.QtWidgets import QApplication, QWidget, QGridLayout, QVBoxLayout, QPushButton, QLineEdit, QLabel
from PyQt5.QtCore import Qt

class Calculadora(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Calculadora Básica")
        self.setFixedSize(300, 350)

        layout = QVBoxLayout()

        titulo = QLabel("Calculadora Básica")
        titulo.setStyleSheet("font-size:18px; font-weight:bold;")
        layout.addWidget(titulo)

        self.display = QLineEdit()
        self.display.setPlaceholderText("0")
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignRight)
        self.display.setFixedHeight(40)

        layout.addWidget(self.display)

        grid = QGridLayout()

        botones = [
            ("7",0,0),("8",0,1),("9",0,2),("/",0,3),
            ("4",1,0),("5",1,1),("6",1,2),("*",1,3),
            ("1",2,0),("2",2,1),("3",2,2),("-",2,3),
            ("C",3,0),("0",3,1),(".",3,2),("+",3,3)
        ]

        for texto,fila,col in botones:
            boton = QPushButton(texto)
            boton.setFixedSize(60,40)

            if texto.isdigit() or texto==".":
                boton.setStyleSheet("background:#e0e0e0; font-size:16px;")
            elif texto=="C":
                boton.setStyleSheet("background:#ff6b6b; color:white; font-size:16px;")
            else:
                boton.setStyleSheet("background:#f39c12; color:white; font-size:16px;")

            grid.addWidget(boton,fila,col)

        layout.addLayout(grid)

        igual = QPushButton("=")
        igual.setFixedHeight(40)
        igual.setStyleSheet("background:#2e86de; color:white; font-size:18px;")
        layout.addWidget(igual)

        self.setLayout(layout)

app = QApplication(sys.argv)
window = Calculadora()
window.show()
sys.exit(app.exec_())