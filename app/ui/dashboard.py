from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QFrame
)

from app.ui.ofertas_table import OfertasTable


class Card(QFrame):

    def __init__(self, titulo, valor):
        super().__init__()

        self.setStyleSheet("""
            QFrame{
                background:#2d2d30;
                border-radius:10px;
                padding:10px;
            }
        """)

        layout = QVBoxLayout(self)

        titulo_label = QLabel(titulo)
        titulo_label.setStyleSheet("font-size:16px;color:#bbbbbb;")

        valor_label = QLabel(str(valor))
        valor_label.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            color:white;
        """)

        layout.addWidget(titulo_label)
        layout.addWidget(valor_label)


class Dashboard(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        cards = QHBoxLayout()

        cards.addWidget(Card("📦 Ofertas Hoje", 0))
        cards.addWidget(Card("🔥 Publicadas", 0))
        cards.addWidget(Card("⭐ Score Médio", 0))

        layout.addLayout(cards)

        titulo = QLabel("📋 Últimas Ofertas")
        titulo.setStyleSheet("""
            font-size:22px;
            font-weight:bold;
            padding:15px;
        """)

        layout.addWidget(titulo)

        self.tabela = OfertasTable()
        layout.addWidget(self.tabela)