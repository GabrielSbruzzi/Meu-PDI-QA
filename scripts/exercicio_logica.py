"""Cinco exercícios de lógica condicional resolvidos."""

def aprovado(nota):
    return 0 <= nota <= 10 and nota >= 7

def estoque_disponivel(estoque, solicitado):
    return estoque >= solicitado and solicitado > 0

def pode_fazer_login(usuario, senha):
    return bool(usuario.strip()) and bool(senha.strip())

def classificar_idade(idade):
    if idade < 0:
        return "inválida"
    if idade < 18:
        return "menor"
    return "maior"

def aplicar_desconto(valor, cliente_vip):
    if valor < 0:
        raise ValueError("Valor não pode ser negativo")
    return valor * 0.90 if cliente_vip else valor

if __name__ == "__main__":
    print("1. Nota 8 aprovado:", aprovado(8))
    print("2. Estoque 10, pedido 3:", estoque_disponivel(10, 3))
    print("3. Login preenchido:", pode_fazer_login("qa", "123"))
    print("4. Idade 17:", classificar_idade(17))
    print("5. Desconto VIP em R$ 100:", aplicar_desconto(100, True))
