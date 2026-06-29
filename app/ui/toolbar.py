from PySide6.QtWidgets import (
    QWidget,
    QPushButton,
    QHBoxLayout,
    QLineEdit
)

from app.controllers.bot_controller import BotController


class ToolBar(QWidget):

    def __init__(self):
        super().__init__()

        self.controller = BotController()

        layout = QHBoxLayout(self)

        self.pesquisa = QLineEdit()
        self.pesquisa.setPlaceholderText("Pesquisar produto...")

        self.pesquisa.setStyleSheet("""
            QLineEdit{
                background:#2d2f33;
                color:white;
                border-radius:8px;
                padding:8px;
            }
        """)

        self.bt_iniciar = QPushButton("▶ Iniciar Bot")
        self.bt_parar = QPushButton("⏹ Parar Bot")
        self.bt_config = QPushButton("⚙ Configurações")

        estilo = """
        QPushButton{
            background:#FFD43B;
            color:black;
            border:none;
            border-radius:8px;
            padding:10px;
            font-weight:bold;
        }

        QPushButton:hover{
            background:#ffdf70;
        }
        """

        self.bt_iniciar.setStyleSheet(estilo)
        self.bt_parar.setStyleSheet(estilo)
        self.bt_config.setStyleSheet(estilo)

        self.bt_iniciar.clicked.connect(self.controller.iniciar)
        self.bt_parar.clicked.connect(self.controller.parar)
        self.bt_config.clicked.connect(self.controller.configuracoes)

        layout.addWidget(self.pesquisa)
        layout.addWidget(self.bt_iniciar)
        layout.addWidget(self.bt_parar)
        layout.addWidget(self.bt_config)