from cliente import Cliente
from vendedor import Vendedor
from tecnico import Tecnico
from loja import Loja


def dados(loja):
    loja.funcionarios.append(Vendedor("Ana", 1800))
    loja.funcionarios.append(Tecnico("Bruno", 2000))
    loja.clientes.append(Cliente("Joao", "joao@email.com"))
    loja.produtos.append({"codigo": "SM01", "nome": "Galaxy X200", "preco": 2899.90, "estoque": 15})
    loja.produtos.append({"codigo": "NB01", "nome": "UltraBook Pro", "preco": 4599.00, "estoque": 10})


def texto_cliente(cliente):
    return cliente.nome


def texto_vendedor(vendedor):
    return vendedor.nome


def texto_tecnico(tecnico):
    return tecnico.nome


def texto_produto(produto):
    return produto["nome"] + " - R$ " + str(produto["preco"])


def escolher(lista, formatar_item):
    for i, item in enumerate(lista, start=1):
        print(f"  {i}. {formatar_item(item)}")
    escolha = input("Escolha o numero: ")
    if escolha.isdigit() and 1 <= int(escolha) <= len(lista):
        return lista[int(escolha) - 1]
    return None


def listar_produtos(loja):
    for p in loja.produtos:
        print(f"[{p['codigo']}] {p['nome']} - R$ {p['preco']} ({p['estoque']} un.)")


def novo_pedido(loja):
    print("Escolha o cliente:")
    cliente = escolher(loja.clientes, texto_cliente)

    vendedores = [f for f in loja.funcionarios if isinstance(f, Vendedor)]
    print("Escolha o vendedor:")
    vendedor = escolher(vendedores, texto_vendedor)

    if not cliente or not vendedor:
        print("operacao cancelada.")
        return

    pedido = loja.criar_pedido(cliente, vendedor)
    while True:
        print("Escolha um produto:")
        produto = escolher(loja.produtos, texto_produto)
        if not produto:
            break
        qtd = int(input("Quantidade: "))
        produto["estoque"] -= qtd
        pedido.adicionar_item(produto["nome"], produto["preco"], qtd)
        if input("Adicionar outro produto? (s/n): ").lower() != "s":
            break

    pedido.finalizar()
    print("Pedido finalizado! Total: R$", pedido.calcular_total())


def listar_clientes(loja):
    for c in loja.clientes:
        print(f"{c.nome} | {c.email}")
        for p in c.pedidos:
            print("   pedido - total: R$", p.calcular_total())


def listar_funcionarios(loja):
    for f in loja.funcionarios:
        print(f.exibir_dados())


def registrar_chamado(loja):
    tecnicos = [f for f in loja.funcionarios if isinstance(f, Tecnico)]
    print("Escolha o tecnico:")
    tecnico = escolher(tecnicos, texto_tecnico)
    if tecnico:
        tecnico.atender_chamado()
        print("Chamado registrado. Total:", tecnico.chamados)


def menu():
    print("\n=== LOJA DE ELETRONICOS ===")
    print("1. Listar produtos")
    print("2. Novo pedido")
    print("3. Listar clientes")
    print("4. Listar funcionarios")
    print("5. Registrar chamado tecnico")
    print("0. Sair")
    return input("Opcao: ")


def main():
    loja = Loja("TechPoint")
    dados(loja)

    acoes = {
        "1": listar_produtos,
        "2": novo_pedido,
        "3": listar_clientes,
        "4": listar_funcionarios,
        "5": registrar_chamado,
    }

    while True:
        opcao = menu()
        if opcao == "0":
            break
        acao = acoes.get(opcao)
        if acao:
            acao(loja)
        else:
            print("opcao invalida.")


if __name__ == "__main__":
    main()