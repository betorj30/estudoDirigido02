from funcoes.utils import saldo, calculaProduto, adicionaSaldo

pessoa = {
    "nome": "",
    "saldo": 0.0
}

produtos = {
    "1": {"nome": "Produto A", "preco": 10.00},
    "2": {"nome": "Produto B", "preco": 20.00},
    "3": {"nome": "Produto C", "preco": 30.00}
}


# =============================
# MENU PRINCIPAL
# =============================
def main():

    pessoa["nome"] = input("Digite seu nome: ")
    pessoa["saldo"] = float(input("Digite seu saldo inicial: "))
    
    print(f"\nBem-vindo, {pessoa["nome"]}! Seu saldo inicial é R$ {pessoa["saldo"]:.2f}")

    while True:
        print("\n=== MENU DE PRODUTOS ===")

        for item in produtos:
            print(f"{item} - {produtos[item]['nome']} - R$ {produtos[item]['preco']:.2f}")

        print("4 - Ver saldo")
        print("5 - Adicionar saldo")
        print("0 - Sair")
        escolha = input("\nEscolha um produto para comprar: ")
        
        if escolha == "1": pessoa["saldo"] = calculaProduto(produtos["1"], pessoa["saldo"])
        elif escolha == "2": pessoa["saldo"] = calculaProduto(produtos["2"], pessoa["saldo"])
        elif escolha == "3": pessoa["saldo"] = calculaProduto(produtos["3"], pessoa["saldo"])
        elif escolha == "4": saldo(pessoa['saldo'])
        elif escolha == "5": pessoa["saldo"] = adicionaSaldo(pessoa['saldo'])
        elif escolha == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida!")

                                                                         
if __name__ == "__main__":
    main()