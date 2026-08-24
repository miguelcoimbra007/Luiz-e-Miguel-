class Funcionario:
    def __init__(self, nome, salario_base):
        self.nome = nome
        self.salario_base = salario_base

    def calcular_bonus(self):
        return 0  #polimorfismo pois depende da quantidade de vendas e etc

    def exibir_dados(self):
        return f"{self.nome}  salario base: R$ {self.salario_base}  bonus: R$ {self.calcular_bonus()}"
