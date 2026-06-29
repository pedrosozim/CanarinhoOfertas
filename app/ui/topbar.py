from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout


class TopBar(QWidget):

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)

        titulo = QLabel("🐤 Canarinho Ofertas")
        titulo.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            color:#FFD43B;
        """)

        status = QLabel("🟢 Online")
        status.setStyleSheet("""
            font-size:16px;
            color:#4CAF50;
        """)

        layout.addWidget(titulo)
        layout.addStretch()
        layout.addWidget(status)