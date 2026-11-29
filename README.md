# Compactador e Descompactador de Huffman

Este projeto consiste no desenvolvimento de uma ferramenta de linha de comando, escrita em Python, para compactação e descompactação de arquivos utilizando o algoritmo de **Codificação de Huffman**.

O algoritmo realiza a compressão a partir da frequência de ocorrência dos símbolos no arquivo. Símbolos mais frequentes recebem códigos menores, enquanto os menos frequentes recebem códigos maiores. Dessa forma, é possível reduzir o tamanho dos dados armazenados sem perder informações, permitindo a recuperação do arquivo original durante a descompactação.

## Integrantes

- *Jamilly Ferreira Rodrigues* — Matrícula: 241024571
- *Cecília Ferreira Nunes* — Matrícula: 241024553

## Requisitos e dependências

- Python 3 instalado no computador.
- Bibliotecas padrão do Python: `sys`, `random` e `math`.

Não é necessária a instalação de bibliotecas externas.

## Estrutura do projeto

| Arquivo | Função |
|---|---|
| `meucompactador.py` | Script principal: lê `-c` / `-d` da linha de comando e imprime as estatísticas |
| `tabela_de_frequencia.py` | Conta quantas vezes cada byte (0 a 255) aparece no arquivo |
| `lista_ordenada.py` | Ordena os pares (byte, frequência) em ordem crescente |
| `arvore_bin.py` | Define o nó da árvore e constrói a árvore de Huffman |
| `dicionario.py` | Percorre a árvore e gera o código binário de cada byte |
| `codificador.py` | Serializa a árvore, codifica o texto e grava o `.huff` |
| `decodificador.py` | Lê o `.huff`, reconstrói a árvore e restaura o arquivo |

O arquivo que será compactado deve estar na mesma pasta que contém o diretório src.

## Pasta testes
A.txt - arquivo contendo um único símbolo distinto repetido 106 vezes.

Freq proximas.bin - arquivo em que os 256 valores de byte ocorrem com frequências muito próximas.

gerador.py - programa gerador que produza um arquivo de 5×106 bytes com fonte sintética e entropia conhecida do corpus experimental exclusivo da dupla.

um_byte.txt - arquivo com um único byte.

vazio.txt - arquivo de entrada vazio (0 bytes).

## Como executar

Abra o terminal na pasta onde está o `meucompactador.py`.

### Compactação

```bash
python3 meucompactador.py -c arquivo.txt
```

Gera o arquivo compactado `arquivo.txt.huff` e imprime a entropia (H), o comprimento médio do código (L) e a taxa de compressão.

### Descompactação

```bash
python3 meucompactador.py -d arquivo.txt.huff
```

Gera `arquivo_descompactado.txt`. O nome é diferente do original para nunca sobrescrevê-lo.

## Funcionamento

```
arquivo → frequências → lista ordenada → árvore → dicionário de códigos
        → texto codificado (bits) → bytes → arquivo .huff
```

### Resumo de cada parte do código

**1. Tabela de frequência (`tabela_de_frequencia.py`).**
O arquivo é lido em modo binário e cada byte é usado como índice de um vetor de 256 posições (endereçamento direto). O resultado é uma lista de pares `(byte, frequência)` só dos bytes que existem.

**2. Lista ordenada (`lista_ordenada.py`).**
Os pares são ordenados por frequência crescente (desempate pelo byte). Assim os dois menores ficam sempre no início, que é o que o algoritmo precisa.

**3. Árvore de Huffman (`arvore_bin.py`).**
Cada par vira uma folha (`NoArvore`). Enquanto houver mais de um nó, retiram-se os dois menores, cria-se um nó pai com a soma das frequências e devolve-se o pai à lista. O último nó é a raiz. A frequência da raiz deve ser igual ao tamanho do arquivo, o que serve de teste.

**4. Dicionário de códigos (`dicionario.py`).**
Percorre-se a árvore por recursão: descer à esquerda acrescenta `0`, à direita acrescenta `1`. Ao chegar em uma folha, o caminho é o código do byte. Os códigos ficam em uma matriz de 256 linhas (uma por byte) por `altura da árvore` colunas.

**5. Codificação e gravação (`codificador.py`).**
Cada byte do arquivo, na ordem original, é substituído pelo seu código. A sequência de bits é completada com zeros (*padding*) até um múltiplo de 8 e agrupada em bytes. A ordem do texto fica preservada na própria sequência de bits.

**6. Decodificação (`decodificador.py`).**
Lê o cabeçalho, reconstrói a árvore e percorre os bits: `0` desce à esquerda, `1` à direita, e ao chegar em uma folha escreve o byte e volta à raiz. Para ao atingir o tamanho original, ignorando o padding.

**7. Estatísticas (`meucompactador.py`).**
Após compactar, calcula a entropia, o comprimento médio (lido da árvore gravada no `.huff`) e a taxa = tamanho original / tamanho compactado. Para Huffman vale H ≤ L < H + 1, e usamos isso para validar a implementação.

### Casos especiais

| Caso | Tratamento |
|---|---|
| **Arquivo vazio** | O `.huff` contém só os 4 bytes do tamanho (valor 0). Não há árvore nem corpo. |
| **Um único símbolo distinto** | A árvore degenera: a raiz é a própria folha e o código teria 0 bit. Gravamos só tamanho + folha e o decodificador repete o byte `tamanho` vezes. Evita gastar 1 bit por símbolo. |
| **Arquivos pequenos** | O cabeçalho pode fazer o `.huff` ficar maior que o original. |
| **Arquivos já comprimidos (JPEG, ZIP)** | Entropia próxima de 8 bits: compressão praticamente nula. |


```
