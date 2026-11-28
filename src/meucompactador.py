import sys
import math

from codificador import compactar
from decodificador import descompactar, ler_arvore


def arquivo_existe(nome):
    try:
        with open(nome, "rb"):
            return True
    except FileNotFoundError:
        return False


def tamanho_arquivo(nome):
    with open(nome, "rb") as f:
        f.seek(0, 2)      # cursor no final do arquivo
        return f.tell()   # posição = tamanho em bytes


def bits_totais(no, profundidade, freq):
    # Soma de (frequência do byte x comprimento do seu código) nas folhas
    if no.esquerda is None and no.direita is None:
        return freq[no.byte] * profundidade
    return (bits_totais(no.esquerda, profundidade + 1, freq)
            + bits_totais(no.direita, profundidade + 1, freq))


def mostrar_estatisticas(nome_original, nome_compactado):
    with open(nome_original, "rb") as f:
        dados = f.read()
    n = len(dados)

    print("\nResultados:")
    if n == 0:
        print("Arquivo vazio: H, L e taxa de compressão não definidos.")
        return

    freq = [0] * 256
    for b in dados:
        freq[b] += 1

    # (i) Entropia estimada (símbolo = byte, bloco de 8 bits): H = soma de p * log2(1/p)
    entropia = 0.0
    for f in freq:
        if f:
            p = f / n
            entropia += p * math.log2(1 / p)

    # (ii) Comprimento médio: soma de p * |código|, lido da árvore gravada no .huff
    with open(nome_compactado, "rb") as f:
        compactado = f.read()
    raiz = ler_arvore(iter(compactado[4:]))
    if raiz.esquerda is None and raiz.direita is None:
        # símbolo único: 1 bit/símbolo se o corpo existe, 0 se foi omitido
        comprimento_medio = 1.0 if len(compactado) > 6 else 0.0
    else:
        comprimento_medio = bits_totais(raiz, 0, freq) / n

    # (iii) Taxa de compressão = tamanho original / tamanho compactado
    tam_original = tamanho_arquivo(nome_original)
    tam_compactado = tamanho_arquivo(nome_compactado)

    print(f"Entropia (H): {entropia:.6f} bits/símbolo")
    print(f"Comprimento médio (L): {comprimento_medio:.6f} bits/símbolo")
    print(f"Taxa de compressão:    {tam_original / tam_compactado:.4f}"
          f" ({tam_original} / {tam_compactado})")


def main():
    # Esperado: python3 meucompactador.py -c arquivo.txt
    if len(sys.argv) != 3:
        print("Uso:")
        print("  python3 meucompactador.py -c arquivo.txt        (compactar)")
        print("  python3 meucompactador.py -d arquivo.txt.huff   (descompactar)")
        return

    opcao = sys.argv[1]
    nome = sys.argv[2]

    if not arquivo_existe(nome):
        print(f"Erro: arquivo '{nome}' não encontrado.")
        return

    if opcao == "-c":
        print("Compactando...")
        compactar(nome)
        mostrar_estatisticas(nome, nome + ".huff")
    elif opcao == "-d":
        print("Descompactando...")
        descompactar(nome)
    else:
        print(f"Opção inválida: '{opcao}'. Use -c ou -d.")


if __name__ == "__main__":
    main()