class Oferta:

    def __init__(
        self,
        produto,
        loja,
        preco,
        desconto,
        score,
        status
    ):
        self.produto = produto
        self.loja = loja
        self.preco = preco
        self.desconto = desconto
        self.score = score
        self.status = status