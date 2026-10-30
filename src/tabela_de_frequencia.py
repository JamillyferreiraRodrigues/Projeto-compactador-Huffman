TABELA_DE_FREQUENCIA_TAM = 256 

#Inicializa a tabela de frequência com zeros
tabela_de_frequencia = [0] * TABELA_DE_FREQUENCIA_TAM


#Lê o arquivo binário e atualiza a tabela de frequência
nome_arquivo = input("Digite o nome do arquivo (ex: amostra.bin): ")

with open(nome_arquivo, "rb") as arquivo:
    dados = arquivo.read()

# Atualiza a tabela de frequência com os valores lidos do arquivo
for byte in dados:
    tabela_de_frequencia[byte] += 1

# Atualiza a tabela de frequência com os valores lidos do arquivo
print(f"Quantidade de bytes: {len(dados)}")
print(f"Valores decimais: {list(dados)}")

#Faz a contagem de frequência dos valores e imprime os resultados
for i in range(TABELA_DE_FREQUENCIA_TAM):
    if tabela_de_frequencia[i] > 0:
        print(f"Valor decimal: {i}, Frequência: {tabela_de_frequencia[i]}")

