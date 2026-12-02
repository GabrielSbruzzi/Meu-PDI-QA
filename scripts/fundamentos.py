"""Exemplos do Mês 1: variáveis, condicionais, loops e funções."""

def classificar_estoque(quantidade: int) -> str:
    if quantidade < 0:
        return "Quantidade inválida"
    elif quantidade == 0:
        return "Sem estoque"
    elif quantidade <= 5:
        return "Estoque baixo"
    else:
        return "Estoque disponível"


def main():
    produto = "Camiseta"
    quantidade = 4
    print(f"Produto: {produto}")
    print(f"Situação: {classificar_estoque(quantidade)}")

    print("\nContagem de 1 a 3:")
    for numero in range(1, 4):
        print(numero)

    tentativas = 0
    while tentativas < 2:
        tentativas += 1
        print(f"Tentativa {tentativas}")


if __name__ == "__main__":
    main()
