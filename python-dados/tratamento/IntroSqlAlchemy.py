# %%
import os

import pandas as pd
import psycopg2
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

pd.set_option('display.max_columns', None)
caminho_do_arquivo = Path("data") / "V_OCORRENCIA_AMPLA.json"
df = pd.read_json(caminho_do_arquivo, encoding='utf-8-sig')
df.head(3)

# %%
colunas = ["Numero_da_Ocorrencia", "Classificacao_da_Ocorrência", "Data_da_Ocorrencia", "Municipio", "UF", "Regiao", "Nome_do_Fabricante", "Modelo"]
df = df[colunas]
df.rename(columns={'Classificacao_da_Ocorrência': 'Classificacao_da_Ocorrencia'}, inplace=True)
df.head()

# %%
from sqlalchemy import create_engine, Integer, String, Date, VARCHAR
# tipos de dados: Integer, String, Date, VARCHAR
# conexão com Postgres, MySQL, SQLite e muito mais com alto desempenho

# A URL vem do .env, que não é versionado
engine = create_engine(
    os.getenv("DATABASE_URL").replace("postgresql://", "postgresql+psycopg2://", 1)
)

nome_tabela = 'anac_sqlalchemy'  # Nome da tabela nova a ser criada

# Enviando ao banco de dados a criação (lembrar da importação com varchar, etc.)
df.to_sql(nome_tabela, engine, index=False, if_exists='replace', dtype={
    'Numero_da_Ocorrencia': Integer,
    'Classificacao_da_Ocorrencia': VARCHAR(50),
    'Data_da_Ocorrencia': Date
})
# replace = sobrescreve toda a tabela
# if_exists = se existir, replace.
# append (no lugar de replace) = adiciona dados ao fim da tabela

# Fechar a conexão
engine.dispose()  # dispose = descartar
