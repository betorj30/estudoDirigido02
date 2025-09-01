def saldo(conta):
    return conta['saldo']

def adicionaSaldo(conta, valor):
    conta['saldo'] += valor
    print(f"Novo saldo: R$ {conta['saldo']:.2f}")

def calculaProduto(produto_id):
    from main import pessoa, produtos

    produto = produtos[str(produto_id)]
    if pessoa['saldo'] >= produto['preco']:
        pessoa['saldo'] -= produto['preco']
        print(f"Você comprou {produto['nome']} por R$ {produto['preco']:.2f}. Saldo restante: R$ {pessoa['saldo']:.2f}")
    else:
        print("Saldo insuficiente para essa compra.")