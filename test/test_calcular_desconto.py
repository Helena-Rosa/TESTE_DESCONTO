from desconto.desconto import calcular_desconto
import pytest

@pytest.mark.parametrize("valor, descontos, resultados",
                         (
                             (100, 20, 80),
                             (95, 5, 90.25),
                             (38, 15, 32.30), 
                             (360, 30, 252),
                             (400, 25.5 ,298),
                             (100, 100, 0),
                             (10, 33.33, 6.67)

                         ),
                         ids=["Teste de desconto- valor inteiro",
                              "Teste de desconto avista",
                              "Teste desconto online",
                              "Teste de desconto de 30%",
                              "Teste de desconto- valor quebrado",
                              "Teste com desconto de 100",
                              "Teste de arredondamento de centavos"
                              ])
def test_calcular_desconto_happy_patch(valor, descontos, resultados):
    assert calcular_desconto (valor, descontos) == resultados


