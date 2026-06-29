import sqlite3


class Database:

    def __init__(self):
        self.conexao = sqlite3.connect("database/canarinho.db")
        self.cursor = self.conexao.cursor()
        self.criar_tabela()

    def criar_tabela(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS ofertas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produto TEXT,
                loja TEXT,
                preco REAL,
                desconto INTEGER,
                score INTEGER,
                status TEXT
            )
        """)
        self.conexao.commit()

    def inserir(self, produto, loja, preco, desconto, score, status):
        self.cursor.execute("""
            INSERT INTO ofertas
            (produto, loja, preco, desconto, score, status)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            produto,
            loja,
            preco,
            desconto,
            score,
            status
        ))
        self.conexao.commit()

    def listar(self):
        self.cursor.execute("""
            SELECT produto, loja, preco, desconto, score, status
            FROM ofertas
            ORDER BY id DESC
        """)
        return self.cursor.fetchall()

    def fechar(self):
        self.conexao.close()