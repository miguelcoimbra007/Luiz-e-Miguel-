from pedido import Pedido


class Loja:
    def __init__(self, nome):
        self.nome = nome
        self.funcionarios = []  #agregação
        self.clientes = []
        self.produtos = []     
        self.pedidos = []       #composição: pedido só existe dentro da loja

    def criar_pedido(self, cliente, vendedor):
        pedido = Pedido(cliente, vendedor)  
        self.pedidos.append(pedido)
        return pedido
