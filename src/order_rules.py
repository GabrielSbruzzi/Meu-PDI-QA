"""Regras simples de validação de quantidade para demonstrar lógica de programação."""

def validate_order_quantity(quantity: int, available_stock: int, minimum: int = 1, maximum: int = 100) -> tuple[bool, str]:
    """Retorna (válido, mensagem) para uma quantidade solicitada."""
    if not isinstance(quantity, int) or isinstance(quantity, bool):
        return False, "A quantidade deve ser um número inteiro."
    if quantity < minimum:
        return False, f"A quantidade mínima permitida é {minimum}."
    if quantity > maximum:
        return False, f"A quantidade máxima permitida é {maximum}."
    if available_stock < 0:
        return False, "O estoque disponível não pode ser negativo."
    if quantity > available_stock:
        return False, "Estoque insuficiente."
    return True, "Pedido válido."
