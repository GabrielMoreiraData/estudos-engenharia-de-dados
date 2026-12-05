
import os

import psycopg2
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

# Conexão lida do .env (nunca versionado)
conexao = psycopg2.connect(os.getenv("DATABASE_URL"))

cursor = conexao.cursor()

query = """
        SELECT *
        FROM anac

"""

df = pd.read_sql_query(query, conexao)

df.head(5)

# Conexão lida do .env (nunca versionado)
engine = create_engine(os.getenv("DATABASE_URL"))

query2 = """
SELECT
        numero_da_ocorrencia,
        data_da_ocorrencia,
        uf
FROM anac
"""

dataframe2 = pd.read_sql_query(query2, engine)
dataframe2.head(5)


