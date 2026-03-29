import sys
from PyQt5.QtWidgets import *

class SurveyView(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Encuesta Satisfacción — UDENAR")
        self.setFixedSize(400,500)

        layout = QVBoxLayout()

        titulo = QLabel("Encuesta de Satisfacción")
        titulo.setStyleSheet("font-size:18px;font-weight:bold")
        layout.addWidget(titulo)

        layout.addWidget(QLabel("Código estudiante"))
        codigo = QLineEdit()
        codigo.setPlaceholderText("2024-SIS-001")
        layout.addWidget(codigo)

        layout.addWidget(QLabel("Programa"))

        programa = QComboBox()
        programa.addItems([
            "Ingeniería de Sistemas",
            "Ingeniería Civil",
            "Administración",
            "Derecho",
            "Contaduría"
        ])

        layout.addWidget(programa)

        layout.addWidget(QLabel("Semestre"))

        semestre = QSpinBox()
        semestre.setRange(1,10)
        layout.addWidget(semestre)

        layout.addWidget(QLabel("Calificación general"))

        calificacion = QComboBox()
        calificacion.addItems(["Excelente","Bueno","Regular","Malo"])
        layout.addWidget(calificacion)

        layout.addWidget(QLabel("Nivel de satisfacción infraestructura"))

        infraestructura = QSpinBox()
        infraestructura.setRange(1,10)
        layout.addWidget(infraestructura)

        layout.addWidget(QLabel("Recursos utilizados"))

        biblio = QCheckBox("Biblioteca")
        lab = QCheckBox("Laboratorios")
        wifi = QCheckBox("WiFi")
        cafe = QCheckBox("Cafetería")
        deportes = QCheckBox("Deportes")

        layout.addWidget(biblio)
        layout.addWidget(lab)
        layout.addWidget(wifi)
        layout.addWidget(cafe)
        layout.addWidget(deportes)

        layout.addWidget(QLabel("Comentarios"))

        comentarios = QTextEdit()
        comentarios.setPlaceholderText("Escriba sus comentarios...")
        layout.addWidget(comentarios)

        enviar = QPushButton("Enviar Encuesta")
        enviar.setStyleSheet("background:green;color:white;height:35px")

        limpiar = QPushButton("Limpiar")

        layout.addWidget(enviar)
        layout.addWidget(limpiar)

        self.setLayout(layout)
        
app = QApplication(sys.argv)
window = SurveyView()
window.show()
sys.exit(app.exec_())