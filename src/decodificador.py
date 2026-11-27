from arvore_bin import NoArvore

# Funções para descompactar um arquivo 
def ler_arvore(it):
    # Pré-ordem: 1 = folha (próximo byte é o símbolo), 0 = nó interno
    if next(it) == 1:
        return NoArvore(next(it), 0)
    no = NoArvore(None, 0)
    no.esquerda = ler_arvore(it)
    no.direita = ler_arvore(it)
    return no

def descompactar(nome_arquivo):
    with open(nome_arquivo, "rb") as f:
        dados = f.read()

    # Recupera o tamanho original do arquivo 
    tamanho = int.from_bytes(dados[:4], "big")
    resultado = bytearray()

    # Recupera a árvore e decodifica os dados
    if tamanho:
        it = iter(dados[4:])
        raiz = ler_arvore(it)
        atual = raiz

        # Decodifica os bits do arquivo compactado
        for byte in it:                      # o iterador já está após a árvore
            for i in range(7, -1, -1):
                atual = atual.direita if (byte >> i) & 1 else atual.esquerda
                if atual.esquerda is None and atual.direita is None:
                    resultado.append(atual.byte)
                    atual = raiz
                    if len(resultado) == tamanho:
                        break
            if len(resultado) == tamanho:
                break

    # Salva o arquivo descompactado
    nome_saida = nome_arquivo[:-5] if nome_arquivo.endswith(".huff") else nome_arquivo + ".descompactado"
    with open(nome_saida, "wb") as f:
        f.write(resultado)

    print(f"Arquivo descompactado: {nome_saida}")
    print(f"Tamanho recuperado: {len(resultado)} bytes")


if __name__ == "__main__":
    descompactar(input("Digite o nome do arquivo .huff: "))