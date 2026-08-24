from funcionario import Funcionario


class Vendedor(Funcionario):
    def __init__(self, nome, salario_base):
        super().__init__(nome, salario_base)
        self.vendas = []   #associacao

    def calcular_bonus(self):
        total_vendido = sum(pedido.calcular_total() for pedido in self.vendas)
        return total_vendido * 0.05
