import os

def gravar_arquivo(nome_arquivo, dados):
    # Modo "w" cria o arquivo do zero - se já existir, descarta e regrava

    with open(nome_arquivo, "w") as arquivo:
        for linha in dados: 
            arquivo.write(linha + "\n")
    print(f"Arquivo '{nome_arquivo}' gravado com sucesso!")


def calcular_quadrados():
    resultados = []
    for numero in range(10, 151):
        quadrado = numero ** 2 
        resultados.append(f"O quadrado de {numero} é {quadrado}")
    return resultados

# Programa Principal
dados = calcular_quadrados()
gravar_arquivo("quadrados.txt", dados)
