from funcionario import Funcionario


class Tecnico(Funcionario):
    def __init__(self, nome, salario_base):
        super().__init__(nome, salario_base)
        self.chamados = 0

    def atender_chamado(self):
        self.chamados += 1

    def calcular_bonus(self):
        return self.chamados * 15
