from desconto.desconto import calcular_desconto
import pytest



def test_desconto_menor_zero():
    with pytest.raises(ValueError, match= "O desconto deve estar entre 0 e 100"):
        calcular_desconto(0, -5)


def test_desconto_maior_cem():
    with pytest.raises(ValueError, match= "O desconto deve estar entre 0 e 100"):
        calcular_desconto(100, 150)


def test_valo_vazio():
    with pytest.raises(TypeError, match= "Erro: O valor total e o desconto devem ser numéricos."):
        calcular_desconto(None, 25)



