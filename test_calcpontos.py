import pytest
from calc_pontos import calcPontos

# --- Caso 1: Compra na rede X com cartão X ---
def test_rede_com_cartao():
    assert calcPontos(100.99, True, True) == 300   # valor inteiro com centavos
    assert calcPontos(1.99, True, True) == 3       # valor mínimo positivo
    assert calcPontos(0, True, True) == 0          # valor limite zero

# --- Caso 2: Compra na rede X sem cartão X ---
def test_rede_sem_cartao():
    assert calcPontos(80.75, True, False) == 120
    assert calcPontos(1.99, True, False) == 1      # 1 * 1.5 = 1.5 → int = 1

# --- Caso 3: Compra fora da rede X com cartão X ---
def test_fora_rede_com_cartao():
    assert calcPontos(50.45, False, True) == 50
    assert calcPontos(2.99, False, True) == 2

# --- Caso 4: Compra fora da rede X sem cartão X ---
def test_fora_rede_sem_cartao():
    assert calcPontos(40.99, False, False) == 0
    assert calcPontos(0, False, False) == 0        # limite inferior
