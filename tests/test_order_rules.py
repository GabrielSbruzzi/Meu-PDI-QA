import pytest
from src.order_rules import validate_order_quantity


@pytest.mark.parametrize(
    "quantity,stock,expected_valid",
    [
        (1, 10, True),       # limite inferior válido
        (50, 80, True),      # valor dentro da faixa
        (100, 100, True),    # limite superior válido
        (0, 10, False),      # abaixo do mínimo
        (101, 150, False),   # acima do máximo
        (5, 3, False),       # estoque insuficiente
        (-1, 10, False),     # quantidade negativa
        (2.5, 10, False),    # tipo inválido
    ],
)
def test_validate_order_quantity(quantity, stock, expected_valid):
    valid, message = validate_order_quantity(quantity, stock)
    assert valid is expected_valid
    assert isinstance(message, str)
    assert message


def test_negative_stock_is_rejected():
    valid, message = validate_order_quantity(1, -1)
    assert valid is False
    assert message == "O estoque disponível não pode ser negativo."
