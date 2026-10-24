from pathlib import Path

nome_arquivo = input("Digite o nome do arquivo (ex: amostra.bin): ")
caminho = Path(nome_arquivo)

with open(caminho, "rb") as arquivo:
    dados = arquivo.read()

print(f"Quantidade de bytes: {len(dados)}")
print(f"Valores dscanecimais: {list(dados)}")
