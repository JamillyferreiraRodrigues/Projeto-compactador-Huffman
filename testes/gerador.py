import math
import random
import sys

# Parâmetros da dupla (m = 24)
K = 8
R = 0.63
N = 1_000
SEMENTE = 2026


def probabilidades(k, r):
    # p_i = r^i (1 - r) / (1 - r^k), i = 0..k-1
    return [(r ** i) * (1 - r) / (1 - r ** k) for i in range(k)]


def entropia(probs):
    return -sum(p * math.log2(p) for p in probs if p > 0)


def main():
    nome_saida = sys.argv[1] if len(sys.argv) > 1 else "fonte_sintetica.bin"

    probs = probabilidades(K, R)

    # Geração i.i.d. com a distribuição geométrica truncada
    random.seed(SEMENTE)
    dados = bytes(random.choices(range(K), weights=probs, k=N))

    with open(nome_saida, "wb") as f:
        f.write(dados)

    # Entropia empírica a partir das frequências observadas
    freq = [0] * K
    for b in dados:
        freq[b] += 1
    emp = [c / N for c in freq]

    print(f"Arquivo '{nome_saida}' gerado com {N} bytes (semente {SEMENTE}).")
    print(f"k = {K}, r = {R}")
    print("\n i | p_i teórico | p_i empírico")
    for i in range(K):
        print(f" {i} |  {probs[i]:.6f}  |  {emp[i]:.6f}")
    print(f"\nSoma das probabilidades: {sum(probs):.6f}")
    print(f"Entropia teórica H(X):   {entropia(probs):.6f} bits/símbolo")
    print(f"Entropia empírica Ĥ:     {entropia(emp):.6f} bits/símbolo")


if __name__ == "__main__":
    main()
