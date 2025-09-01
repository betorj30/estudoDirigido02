
import funcoes/utils.py 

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

    pessoa.nome = input("Digite seu nome: ")
    pessoa.saldo = float(input("Digite seu saldo inicial: "))
    
    print(f"\nBem-vindo, {pessoa.nome}! Seu saldo inicial é R$ {pessoa.saldo:.2f}")

    while True:
        print("\n=== MENU DE PRODUTOS ===")

        for item in produtos:
            print(f"{item} - {produtos[item]['nome']} - R$ {produtos[item]['preco']:.2f}")

        print("4 - Ver saldo")
        print("5 - Adicionar saldo")
        print("0 - Sair")
        escolha = input("Escolha um produto para comprar: ")
        
        if escolha == "1": calculaProduto(1)
        elif escolha == "2": calculaProduto(2)
        elif escolha == "3": calculaProduto(3)
        elif escolha == "4": exercicio4()
        elif escolha == "5": exercicio5()
        elif escolha == "6": exercicio6()
        elif escolha == "7": exercicio7()
        elif escolha == "8": exercicio8()
        elif escolha == "9": exercicio9()
        elif escolha == "10": exercicio10()
        elif escolha == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida!")

                                                                         
if __name__ == "__main__":
    main()