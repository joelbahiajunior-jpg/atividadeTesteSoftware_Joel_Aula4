def calcular_eficiencia(potencia_saida, potencia_entrada):
    if potencia_entrada<=0:
        return "Potencia de entrada deve ser aior que zero"
    eficiencia=(potencia_saida / potencia_entrada)* 100
    return round(eficiencia,2)

def classificar_eficiencia(eficiencia):
    if eficiencia < 80:
        return "IE1 - Baixa Eficiencia"
    elif eficiencia < 90:
        return "IE2 - Eficiencia Media"
    else:
        return "IE3 - Alta Eficiencia"
    
def analise_motor(potencia_saida, potencia_entrada):
    eficiencia=calcular_eficiencia(potencia_saida, potencia_entrada)
    classificacao=classificar_eficiencia(eficiencia)
    return {
        "potencia_saida": potencia_saida,
        "potencia_entrada": potencia_entrada,
        "eficiencia": eficiencia,
        "classificacao": classificacao,
    }