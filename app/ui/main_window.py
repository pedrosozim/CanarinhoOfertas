from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QStatusBar
)

from app.ui.sidebar import Sidebar
from app.ui.dashboard import Dashboard
from app.ui.topbar import TopBar
from app.ui.toolbar import ToolBar

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("🐤 Canarinho Ofertas")
        self.resize(1350, 800)

        central = QWidget()
        self.setCentralWidget(central)

        principal = QHBoxLayout(central)

        # Sidebar
        sidebar = Sidebar()
        principal.addWidget(sidebar)

        # Conteúdo
        conteudo = QWidget()
        principal.addWidget(conteudo)

        layout = QVBoxLayout(conteudo)

        # Barra superior
        layout.addWidget(TopBar())

        # Barra de ferramentas
        layout.addWidget(ToolBar())

        # Dashboard
        layout.addWidget(Dashboard())

        # Barra de status
        status = QStatusBar()
        status.showMessage("Status: Pronto | Versão 0.6")
        self.setStatusBar(status)

        # Tema
        self.setStyleSheet("""
            QMainWindow{
                background:#1e1e1e;
            }

            QWidget{
                background:#1e1e1e;
                color:white;
            }

            QStatusBar{
                background:#2d2d30;
                color:white;
            }
        """)