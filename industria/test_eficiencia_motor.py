from eficiencia_motor import *

def test_calcular_eficiencia():
    assert calcular_eficiencia(900,1000) == 90
    assert calcular_eficiencia(885,1000) == 88.5
    assert "Potencia de entrada deve ser aior que zero"

def test_classificar_eficiencia():
    assert classificar_eficiencia(75.0) == "IE1 - Baixa Eficiencia"
    assert classificar_eficiencia(85.0) == "IE2 - Eficiencia Media"
    assert classificar_eficiencia(92.0) == "IE3 - Alta Eficiencia"

def test_analise_motor():
    resultado = analise_motor(880, 1000)
    assert resultado["eficiencia"] == 88
    assert resultado["classificacao"] == "IE2 - Eficiencia Media"