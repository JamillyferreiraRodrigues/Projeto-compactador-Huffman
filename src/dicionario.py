from arvore_bin import construir_arvore

TAM = 256   

# Retorna a altura da árvore
def altura_arvore(raiz):
    if raiz is None:
        return -1
    return 1 + max(altura_arvore(raiz.esquerda), altura_arvore(raiz.direita))

# Aloca uma matriz de strings com 'TAM' linhas e 'colunas' colunas
def aloca_dicionario(colunas):
    return [[""] * colunas for _ in range(TAM)]

# Gera o dicionário de códigos a partir da árvore
def gerar_dicionario(dicionario, raiz, caminho, colunas):
    if raiz is None:
        return

    # Folha: copia o caminho para a linha do byte
    if raiz.esquerda is None and raiz.direita is None:
        if not caminho:                      # árvore de um símbolo só
            caminho = ["0"]
        for i, bit in enumerate(caminho):
            dicionario[raiz.byte][i] = bit   # linha = byte, coluna = posição
        return

    # Nó interno: percorre os filhos
    gerar_dicionario(dicionario, raiz.esquerda, caminho + ["0"], colunas)
    gerar_dicionario(dicionario, raiz.direita, caminho + ["1"], colunas)

# Retorna o código de um byte específico
def codigo_do_byte(dicionario, byte):
    return "".join(dicionario[byte])

# Imprime o dicionário de códigos
def imprimir_dicionario(dicionario):
    print("\nDicionário de códigos:")
    for byte in range(TAM):
        codigo = codigo_do_byte(dicionario, byte)
        if codigo:
            print(f"Byte: {byte:3d} | Caractere: {chr(byte)!r:6} | Código: {codigo}")

# Função principal
def main(nome_arquivo):
    raiz = construir_arvore(nome_arquivo) 
    if raiz is None:
        return

    altura = altura_arvore(raiz)
    colunas = max(altura, 1)               
    print(f"Altura da árvore: {altura}")

    # Aloca o dicionário e gera os códigos
    dicionario = aloca_dicionario(colunas)
    gerar_dicionario(dicionario, raiz, [], colunas)
    imprimir_dicionario(dicionario)

    # Conferência: a raiz deve valer o total de bytes
    print("\nFrequência da raiz:", raiz.frequencia)


if __name__ == "__main__":
    main(input("Nome do arquivo: "))