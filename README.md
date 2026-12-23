# Unificador de Planilhas Excel (.xlsx)

Script em Python para juntar automaticamente todos os arquivos `.xlsx` de uma pasta em uma única planilha consolidada.

## Funcionalidades

- Lê todos os arquivos `.xlsx` de um diretório específico em ordem alfabética.
- Ignora automaticamente arquivos temporários do Excel (aqueles que começam com `~$`).
- Adiciona a coluna `arquivo_origem` para identificar de qual planilha cada linha veio (opcional).
- Salva o arquivo consolidado na pasta acima da pasta de origem, evitando que ele seja lido novamente em execuções futuras.
- Exibe no terminal o progresso da leitura e o total de linhas consolidadas.

## Pré-requisitos

- Python 3.x
- Bibliotecas: `pandas` e `openpyxl`

Instale as dependências com:

```bash
pip install pandas openpyxl
