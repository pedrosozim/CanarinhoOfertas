from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QFrame
)
from PySide6.QtCore import Qt


class Sidebar(QWidget):

    def __init__(self):
        super().__init__()

        self.setFixedWidth(240)

        self.setStyleSheet("""
            QWidget{
                background:#202225;
            }

            QLabel{
                color:white;
            }

            QPushButton{
                background:#2d2f33;
                color:white;
                border:none;
                border-radius:8px;
                text-align:left;
                padding:12px;
                font-size:15px;
            }

            QPushButton:hover{
                background:#FFD43B;
                color:black;
            }
        """)

        layout = QVBoxLayout(self)

        logo = QLabel("🐤")
        logo.setAlignment(Qt.AlignCenter)
        logo.setStyleSheet("font-size:48px;")

        titulo = QLabel("Canarinho\nOfertas")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet("""
            font-size:22px;
            font-weight:bold;
            color:#FFD43B;
        """)

        layout.addSpacing(20)
        layout.addWidget(logo)
        layout.addWidget(titulo)
        layout.addSpacing(25)

        botoes = [
            "🏠 Dashboard",
            "🛒 Lojas",
            "🤖 IA",
            "📱 WhatsApp",
            "⚙ Configurações",
            "📝 Logs"
        ]

        for texto in botoes:
            botao = QPushButton(texto)
            botao.setMinimumHeight(45)
            layout.addWidget(botao)

        layout.addStretch()

        versao = QLabel("Versão 0.6")
        versao.setAlignment(Qt.AlignCenter)
        versao.setStyleSheet("color:gray;")

        layout.addWidget(versao)