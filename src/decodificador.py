from arvore_bin import NoArvore


def ler_arvore(it):
    # Pré-ordem: 1 = folha (próximo byte é o símbolo), 0 = nó interno
    if next(it) == 1:
        return NoArvore(next(it), 0)
    no = NoArvore(None, 0)
    no.esquerda = ler_arvore(it)
    no.direita = ler_arvore(it)
    return no


def gerar_nome_saida(nome_huff):
    base = nome_huff[:-5] if nome_huff.endswith(".huff") else nome_huff

    raiz, ponto, extensao = base.rpartition(".")
    if ponto:
        return f"{raiz}_descompactado.{extensao}"
    return f"{base}_descompactado"


def descompactar(nome_arquivo):
    with open(nome_arquivo, "rb") as f:
        dados = f.read()

    tamanho = int.from_bytes(dados[:4], "big")
    resultado = bytearray()

    if tamanho:
        it = iter(dados[4:])
        raiz = ler_arvore(it)

        if raiz.esquerda is None and raiz.direita is None:
            resultado.extend([raiz.byte] * tamanho)     # símbolo único
        else:
            atual = raiz
            for byte in it:
                for i in range(7, -1, -1):
                    atual = atual.direita if (byte >> i) & 1 else atual.esquerda
                    if atual.esquerda is None and atual.direita is None:
                        resultado.append(atual.byte)
                        atual = raiz
                        if len(resultado) == tamanho:
                            break
                if len(resultado) == tamanho:
                    break

    nome_saida = gerar_nome_saida(nome_arquivo)
    with open(nome_saida, "wb") as f:
        f.write(resultado)

    print(f"Arquivo descompactado: {nome_saida}")
    print(f"Tamanho recuperado: {len(resultado)} bytes")


if __name__ == "__main__":
    descompactar(input("Digite o nome do arquivo .huff: "))