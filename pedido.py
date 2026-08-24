class Pedido:
    def __init__(self, cliente, vendedor):
        self.cliente = cliente     #associação
        self.vendedor = vendedor    #associação
        self.itens = []             

    def adicionar_item(self, produto, preco, quantidade):
        self.itens.append({"produto": produto, "preco": preco, "qtd": quantidade})

    def calcular_total(self):
        return sum(item["preco"] * item["qtd"] for item in self.itens)

    def finalizar(self):
        self.cliente.pedidos.append(self)
        self.vendedor.vendas.append(self)
