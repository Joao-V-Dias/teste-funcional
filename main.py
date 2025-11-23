def calcular_total_com_desconto(valor_compra):
    if valor_compra >= 100:
        desconto = valor_compra * 0.10
        return valor_compra - desconto
    else:
        return valor_compra