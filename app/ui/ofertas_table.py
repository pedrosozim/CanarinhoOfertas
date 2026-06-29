from PySide6.QtWidgets import (
    QTableWidget,
    QTableWidgetItem,
    QHeaderView
)

from database.database import Database


class OfertasTable(QTableWidget):

    def __init__(self):
        super().__init__()

        self.db = Database()

        self.setColumnCount(6)

        self.setHorizontalHeaderLabels([
            "Produto",
            "Loja",
            "Preço",
            "Desconto",
            "Score IA",
            "Status"
        ])

        self.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.carregar()

    def carregar(self):

        ofertas = self.db.listar()

        self.setRowCount(len(ofertas))

        for linha, oferta in enumerate(ofertas):

            for coluna, valor in enumerate(oferta):

                self.setItem(
                    linha,
                    coluna,
                    QTableWidgetItem(str(valor))
                )