from tabela_de_frequencia import gerar_frequencia

def ordenar_lista(nome_arquivo):
    dados_frequencia = gerar_frequencia(nome_arquivo)

    dados_frequencia.sort(key=lambda x: (x[1], x[0]))

    print("\n Lista Ordenada:")
    for byte, freq in dados_frequencia:
        print(f"Valor decimal (Byte): {byte} | Frequência: {freq}")

    return dados_frequencia

if __name__ == "__main__":
     ordenar_lista(input("Nome do arquivo: "))
