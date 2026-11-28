from arvore_bin import construir_arvore
from dicionario import altura_arvore, aloca_dicionario, gerar_dicionario, codigo_do_byte


def codificar_texto(dicionario, dados_originais):
    # Substitui cada byte do arquivo original pelo seu código binário ("0" e "1")
    return "".join(codigo_do_byte(dicionario, byte) for byte in dados_originais)


def bits_para_bytes(string_bits):
    # Calcula quantos zeros faltam para fechar um múltiplo de 8 bits
    padding = (8 - len(string_bits) % 8) % 8
    string_bits += "0" * padding

    # Fatia de 8 em 8 bits e converte cada bloco em 1 byte real
    corpo = bytearray()
    for i in range(0, len(string_bits), 8):
        bloco = string_bits[i:i+8]
        corpo.append(int(bloco, 2))

    return corpo


def serializar_arvore(no, saida):
    if no.esquerda is None and no.direita is None:   # Caso base folha
        saida.append(1)                              # Marcador de nó folha (byte 1)
        saida.append(no.byte)                        # O byte original da letra
    else:                                            # Nó interno (soma)
        saida.append(0)                              # Marcador de nó interno (byte 0)
        serializar_arvore(no.esquerda, saida)        # Desce pela esquerda
        serializar_arvore(no.direita, saida)         # Desce pela direita



def salvar_arquivo_compactado(nome_saida, raiz, dicionario, dados_originais):
    # Tamanho original em 4 bytes (big-endian)
    cabecalho_tamanho = len(dados_originais).to_bytes(4, "big")

    # Serializa a árvore dentro de um bytearray
    cabecalho_arvore = bytearray()
    serializar_arvore(raiz, cabecalho_arvore)

    # Gera o corpo compactado já com zero-padding
    # Corpo: vazio se houver um único símbolo
    raiz_e_folha = raiz.esquerda is None and raiz.direita is None

    if raiz_e_folha:
        corpo = bytearray()
    else:
        bits = codificar_texto(dicionario, dados_originais)
        corpo = bits_para_bytes(bits)

    # Grava tudo em ordem no arquivo binário
    with open(nome_saida, "wb") as f:
        f.write(cabecalho_tamanho)   # 1º: 4 bytes do tamanho original
        f.write(cabecalho_arvore)    # 2º: árvore em pré-ordem
        f.write(corpo)               # 3º: corpo com zero-padding

    print(f"\nArquivo '{nome_saida}' salvo com sucesso!")
    print(f"Tamanho original:   {len(dados_originais)} bytes")
    print(f"Tamanho compactado: {len(cabecalho_tamanho) + len(cabecalho_arvore) + len(corpo)} bytes")


def compactar(nome_arquivo):

    #  Lê os dados originais do arquivo para codificar
    with open(nome_arquivo, "rb") as f:
        dados_originais = f.read()
        
    nome_saida = nome_arquivo + ".huff"

     # Arquivo vazio: só o cabeçalho de tamanho (4 bytes com valor 0)
    if len(dados_originais) == 0:
        with open(nome_saida, "wb") as f:
            f.write((0).to_bytes(4, "big"))
        return

    raiz = construir_arvore(nome_arquivo)

    altura = altura_arvore(raiz)
    colunas = max(altura_arvore(raiz), 1)
    dicionario = aloca_dicionario(colunas)
    gerar_dicionario(dicionario, raiz, [], colunas)

    salvar_arquivo_compactado(nome_saida, raiz, dicionario, dados_originais)


if __name__ == "__main__":
    compactar(input("Nome do arquivo: "))