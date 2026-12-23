import pandas as pd
from pathlib import Path

# Cole o caminho da pasta aqui em baixo dentro das aspas
pasta = Path(r"")

# Lista os arquivos .xlsx, ignorando temporários do Excel (começam com ~$)
arquivos = sorted(a for a in pasta.glob("*.xlsx") if not a.name.startswith("~$"))
print(f"{len(arquivos)} arquivos encontrados")

dataframes = []
for arquivo in arquivos:
    df = pd.read_excel(arquivo)
    df["arquivo_origem"] = arquivo.name  # opcional
    dataframes.append(df)
    print(f"Lido: {arquivo.name} ({len(df)} linhas)")

# Junta tudo em um único dataframe
df_final = pd.concat(dataframes, ignore_index=True)

# Salva na pasta acima, para não ser lido numa próxima execução
# Lembre-se de alterar o nome do arquivo
saida = pasta.parent / "nome_do_arquivo"
df_final.to_excel(saida, index=False)
print(f"\nTotal: {len(df_final)} linhas salvas em {saida}")