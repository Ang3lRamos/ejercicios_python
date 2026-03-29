import sys
from PyQt5.QtWidgets import *

class Cafeteria(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Cafetería UDENAR - Pedidos")
        self.setFixedSize(400,500)

        self.setStyleSheet("""
        QWidget{
        background:#f5efe6;
        }

        QPushButton{
        height:35px;
        border-radius:5px;
        }

        """)

        layout = QVBoxLayout()

        titulo = QLabel("Cafetería UDENAR - Sistema de Pedidos")
        titulo.setStyleSheet("font-size:18px;font-weight:bold;color:#5d4037")
        layout.addWidget(titulo)

        layout.addWidget(QLabel("Tipo de bebida"))

        bebida = QComboBox()
        bebida.addItems(["Café","Chocolate","Jugo","Té"])
        layout.addWidget(bebida)

        layout.addWidget(QLabel("Tamaño"))

        pequeno = QRadioButton("Pequeño")
        mediano = QRadioButton("Mediano")
        grande = QRadioButton("Grande")

        mediano.setChecked(True)

        tamaño = QVBoxLayout()
        tamaño.addWidget(pequeno)
        tamaño.addWidget(mediano)
        tamaño.addWidget(grande)

        layout.addLayout(tamaño)

        layout.addWidget(QLabel("Cantidad"))

        cantidad = QSpinBox()
        cantidad.setRange(1,10)
        layout.addWidget(cantidad)

        layout.addWidget(QLabel("Extras"))

        leche = QCheckBox("Leche extra")
        azucar = QCheckBox("Azúcar")
        crema = QCheckBox("Crema")
        canela = QCheckBox("Canela")

        layout.addWidget(leche)
        layout.addWidget(azucar)
        layout.addWidget(crema)
        layout.addWidget(canela)

        layout.addWidget(QLabel("Cliente"))

        cliente = QLineEdit()
        cliente.setPlaceholderText("Nombre del cliente")
        layout.addWidget(cliente)

        layout.addWidget(QLabel("Observaciones"))

        obs = QTextEdit()
        obs.setPlaceholderText("Observaciones especiales...")
        layout.addWidget(obs)

        agregar = QPushButton("Agregar al Pedido")
        agregar.setStyleSheet("background:#6d4c41;color:white")

        cancelar = QPushButton("Cancelar Pedido")
        cancelar.setStyleSheet("background:#bcaaa4")

        layout.addWidget(agregar)
        layout.addWidget(cancelar)

        self.setLayout(layout)

app = QApplication(sys.argv)
window = Cafeteria()
window.show()
sys.exit(app.exec_())