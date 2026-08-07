CUPONS_DESCONTO = {
    "DEVOP10": 10,
    "DEVOPS10": 10
}


def obter_desconto(codigo: str):
    if codigo is None:
        return 0

    codigo = codigo.upper()

    if codigo not in CUPONS_DESCONTO:
        raise ValueError("Cupom inválido.")

    return CUPONS_DESCONTO[codigo]


def calcular_total(itens, desconto_percentual=0, cupom=None):
    """
    Calcula o total de uma compra.

    Cada item representa uma tupla no formato:
    (preco_unitario, quantidade)
    """

    if not 0 <= desconto_percentual <= 100:
        raise ValueError("O desconto precisa estar entre 0 e 100.")

    subtotal = sum(
        preco_unitario * quantidade
        for preco_unitario, quantidade in itens
    )

    # Desconto informado diretamente
    desconto_total = desconto_percentual

    # Desconto do cupom
    if cupom is not None:
        desconto_total += obter_desconto(cupom)

    if desconto_total > 100:
        raise ValueError("O desconto total não pode ser maior que 100%.")

    total = subtotal * (1 - desconto_total / 100)

    return round(total, 2)