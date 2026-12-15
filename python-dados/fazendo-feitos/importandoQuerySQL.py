# Convertido de importandoQuerySQL.ipynb (Fazendo-Feitos)

import os
from dotenv import load_dotenv

load_dotenv()

import psycopg2
import pandas as pd



conexao = psycopg2.connect(os.getenv("DATABASE_URL"))

cursor = conexao.cursor()

query = """
        SELECT *
        FROM anac

"""

df = pd.read_sql_query(query, conexao)

df.head(5)

# %%

from sqlalchemy import create_engine
import pandas as pd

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
