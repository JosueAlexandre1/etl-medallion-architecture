from db import DB
import os
import pandas as pd

# Defina host e porta caso esteja fora do container
os.environ["POSTGRES_HOST"] = "db"  # ou "db" se estiver dentro do container
os.environ["POSTGRES_PORT"] = "5432"       # a porta mapeada no docker-compose

db = DB()

caminho_dados = "02-silver-validated"

# Confirma se a pasta existe
if not os.path.exists(caminho_dados):
    raise Exception(f"Pasta {caminho_dados} não encontrada!")

arquivos = os.listdir(caminho_dados)
print(f"Arquivos encontrados: {arquivos}")

for file in arquivos:
    caminho_arquivo = os.path.join(caminho_dados, file)
    df = pd.read_parquet(caminho_arquivo)
    print(f"Lendo {file}, {len(df)} linhas e {len(df.columns)} colunas")

    table_name = file.replace(".parquet", "")
    db.create_table(table_name, df.columns.tolist())
    print(f"Tabela {table_name} criada ou verificada")

    db.insert_data(table_name, df)
    print(f"Tabela {table_name} populada com sucesso")

db.close()
print("Conexão encerrada")
