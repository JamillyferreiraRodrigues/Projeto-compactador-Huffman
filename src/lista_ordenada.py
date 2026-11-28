from tabela_de_frequencia import gerar_frequencia


def ordenar_lista(nome_arquivo):
    dados_frequencia = gerar_frequencia(nome_arquivo)

    dados_frequencia.sort(key=lambda x: (x[1], x[0]))

    return dados_frequencia


if __name__ == "__main__":
    lista = ordenar_lista(input("Nome do arquivo: "))
    print(lista)