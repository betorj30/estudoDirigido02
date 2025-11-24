def saldo(saldo_atual):
    print(f"\nSeu saldo atual é R$ {saldo_atual:.2f}")

def adicionaSaldo(saldo_atual):
    novo_valor = float(input("\nDigite o valor a ser adicionado ao saldo: "))

    if novo_valor <= 0:
        print("Valor inválido. Tente novamente.")
        return

    saldo_atual += novo_valor
    print(f"\nNovo saldo: R$ {saldo_atual:.2f}")
    return saldo_atual

def calculaProduto(produto, saldo_atual):
    print(f"\nVocê escolheu {produto['nome']} que custa R$ {produto['preco']:.2f}")
    if saldo_atual < produto['preco']:
        print("Saldo insuficiente para essa compra.")
        return saldo_atual

    quantity = int(input("\nDigite a quantidade que deseja comprar: "))
    total_price = produto['preco'] * quantity
    if saldo_atual >= total_price:
        saldo_atual -= total_price
        print(f"\nVocê comprou {quantity} unidade(s) de {produto['nome']} por R$ {total_price:.2f}. Saldo restante: R$ {saldo_atual:.2f}")
        return saldo_atual
    else:
        print("Saldo insuficiente para essa compra.")
        return saldo_atual
