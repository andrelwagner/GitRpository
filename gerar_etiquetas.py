import csv

# Mapeamento dos apartamentos e suas respectivas repetições com base no documento
dados_etiquetas = {
    range(101, 109): 32,
    range(201, 209): 28,
    range(301, 309): 24,
    range(401, 409): 20,
    range(501, 509): 16,
    range(601, 609): 12,
    range(701, 709): 8,
    range(801, 809): 4,
}

# Criação e escrita do arquivo CSV
with open('etiquetas_apartamentos.csv', 'w', newline='', encoding='utf-8') as arquivo_csv:
    escritor = csv.writer(arquivo_csv, delimiter=',')

    # Cabeçalho da coluna
    escritor.writerow(['Apto'])

    # Preenchimento das linhas com as repetições
    for aptos, quantidade in dados_etiquetas.items():
        for apto in aptos:
            for _ in range(quantidade):
                escritor.writerow([apto])

print("Arquivo 'etiquetas_apartamentos.csv' criado com sucesso com 1.152 linhas!")
