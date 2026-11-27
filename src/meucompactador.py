import sys

from codificador import compactar
from decodificador import descompactar


def arquivo_existe(nome):
    try:
        with open(nome, "rb"):
            return True
    except FileNotFoundError:
        return False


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
    elif opcao == "-d":
        print("Descompactando...")
        descompactar(nome)
    else:
        print(f"Opção inválida: '{opcao}'. Use -c ou -d.")


if __name__ == "__main__":
    main()