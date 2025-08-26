def calcPontos(valorCompra, redeX, cartaoX):
    """
    Calcula os pontos de fidelidade de acordo com as regras:
    - Compra na rede X com cartão X → pontos = valor * 3
    - Compra na rede X sem cartão X → pontos = valor * 1.5
    - Compra fora da rede X com cartão X → pontos = valor
    - Compra fora da rede X sem cartão X → pontos = 0
    
    O valor da compra é considerado apenas em reais inteiros (centavos descartados).
    """
    valor = int(valorCompra)  # descartar centavos
    pontos = 0
    
    if redeX and cartaoX:
        pontos = valor * 3
    elif redeX:
        pontos = int(valor * 1.5)
    elif cartaoX:
        pontos = valor
    else:
        pontos = 0

    return pontos
