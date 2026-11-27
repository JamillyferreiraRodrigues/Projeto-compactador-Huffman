from lista_ordenada import ordenar_lista

class NoArvore:
    def __init__(self, byte, frequencia):
        self.byte = byte
        self.frequencia = frequencia
        self.esquerda = None
        self.direita = None

def construir_arvore(nome_arquivo):
    bytes_frequencia = ordenar_lista(nome_arquivo)
   
    if not bytes_frequencia:
        return None 

    # 1. Transforma todos os pares (byte, frequencia) em objetos NoArvore
    lista_nos = []
    for byte, frequencia in bytes_frequencia:
        lista_nos.append(NoArvore(byte, frequencia))

    # 2. Une os dois menores até sobrar apenas 1 nó (a raiz)
    while len(lista_nos) > 1:
        # Garante que os dois menores estejam nas posições 0 e 1
        lista_nos.sort(key=lambda no: no.frequencia)

        menor_esquerda = lista_nos.pop(0)
        menor_direita = lista_nos.pop(0)

        soma = menor_esquerda.frequencia + menor_direita.frequencia
        no_pai = NoArvore(None, soma)
        no_pai.esquerda = menor_esquerda
        no_pai.direita = menor_direita

        lista_nos.append(no_pai)

    raiz = lista_nos[0]
    
    return raiz
if __name__ == "__main__":
    raiz = construir_arvore(input("Nome do arquivo: "))
    if raiz:
        print("Frequência da raiz:", raiz.frequencia)