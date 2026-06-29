from PySide6.QtWidgets import QMessageBox


class BotController:

    def iniciar(self):
        print("Bot iniciado!")

    def parar(self):
        print("Bot parado!")

    def configuracoes(self):
        QMessageBox.information(
            None,
            "Canarinho Ofertas",
            "Tela de configurações em desenvolvimento."
        )