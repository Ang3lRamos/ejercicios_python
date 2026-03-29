import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt

class PacienteForm(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Ficha de Paciente Médico")
        self.setFixedSize(400,500)

        layout = QVBoxLayout()

        titulo = QLabel("Ficha de Paciente Médico")
        titulo.setStyleSheet("font-size:18px;font-weight:bold")
        layout.addWidget(titulo)

        # Nombre
        layout.addWidget(QLabel("Nombre completo"))
        nombre = QLineEdit()
        nombre.setPlaceholderText("Ingrese nombre completo")
        layout.addWidget(nombre)

        # Edad
        layout.addWidget(QLabel("Edad"))
        edad = QSpinBox()
        edad.setRange(0,120)
        edad.setValue(18)
        layout.addWidget(edad)

        # Genero
        layout.addWidget(QLabel("Género"))

        masculino = QRadioButton("Masculino")
        femenino = QRadioButton("Femenino")
        otro = QRadioButton("Otro")

        grupo = QButtonGroup(self)
        grupo.addButton(masculino)
        grupo.addButton(femenino)
        grupo.addButton(otro)

        genero_layout = QHBoxLayout()
        genero_layout.addWidget(masculino)
        genero_layout.addWidget(femenino)
        genero_layout.addWidget(otro)

        layout.addLayout(genero_layout)

        # Documento
        layout.addWidget(QLabel("Tipo de documento"))
        documento = QComboBox()
        documento.addItems(["Cédula","Tarjeta de Identidad","Pasaporte"])
        layout.addWidget(documento)

        # Tipo sangre
        layout.addWidget(QLabel("Tipo de sangre"))
        sangre = QComboBox()
        sangre.addItems(["A+","A-","B+","B-","AB+","AB-","O+","O-"])
        layout.addWidget(sangre)

        # Peso
        layout.addWidget(QLabel("Peso"))
        peso = QDoubleSpinBox()
        peso.setRange(1,300)
        peso.setDecimals(1)
        peso.setSuffix(" kg")
        layout.addWidget(peso)

        # Altura (corregido >99)
        layout.addWidget(QLabel("Altura"))
        altura = QSpinBox()
        altura.setRange(30,250)
        altura.setSuffix(" cm")
        layout.addWidget(altura)

        # Observaciones
        layout.addWidget(QLabel("Observaciones"))
        obs = QTextEdit()
        obs.setPlaceholderText("Notas del médico...")
        layout.addWidget(obs)

        discapacidad = QCheckBox("Paciente con discapacidad")
        acompanante = QCheckBox("Requiere acompañante")

        layout.addWidget(discapacidad)
        layout.addWidget(acompanante)

        # Botones
        botones = QHBoxLayout()

        guardar = QPushButton("Guardar Ficha")
        guardar.setStyleSheet("background:green;color:white;height:35px")

        cancelar = QPushButton("Cancelar")
        cancelar.setStyleSheet("background:red;color:white;height:35px")

        botones.addWidget(guardar)
        botones.addWidget(cancelar)

        layout.addLayout(botones)

        self.setLayout(layout)

app = QApplication(sys.argv)
window = PacienteForm()
window.show()
sys.exit(app.exec_())