import sys

from PySide6.QtWidgets import QApplication

from app.ui.main_window import MainWindow
from database.database import Database


def main():
    # Inicializa o banco de dados
    db = Database()

    # Insere uma oferta de teste
    db.inserir(
        "Mouse Gamer",
        "Shopee",
        129.90,
        46,
        95,
        "Nova"
    )

    # Exibe as ofertas salvas no terminal
    print(db.listar())

    # Inicia a interface
    app = QApplication(sys.argv)

    janela = MainWindow()
    janela.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()