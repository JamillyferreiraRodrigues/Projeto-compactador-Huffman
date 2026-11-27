TABELA_DE_FREQUENCIA_TAM = 256 

def gerar_frequencia(nome_arquivo):
    tabela_de_frequencia = [0] * TABELA_DE_FREQUENCIA_TAM

    with open(nome_arquivo, "rb") as arquivo:
        dados = arquivo.read()

    for byte in dados:
        tabela_de_frequencia[byte] += 1

    print(f"Quantidade de bytes: {len(dados)}")
    
    # Criamos uma lista combinando o índice (byte) e a frequência dele
    lista_frequencias = []
    for i in range(TABELA_DE_FREQUENCIA_TAM):
        if tabela_de_frequencia[i] > 0:
            # Guarda a tupla (byte, frequencia)
            lista_frequencias.append((i, tabela_de_frequencia[i]))
            
    return lista_frequencias  # Envia os dados para quem chamar a função

if __name__ == "__main__":
    nome = input("Digite o nome do arquivo (ex: exemplo.txt): ")
    gerar_frequencia(nome)