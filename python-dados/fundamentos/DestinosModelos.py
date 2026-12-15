# Convertido de DestinosModelos.ipynb (Fazendo-Feitos)

import os
from dotenv import load_dotenv

load_dotenv()

from sqlalchemy import create_engine
import pandas as pd
import psycopg2
#conexao com banco de dados
engine = create_engine(os.getenv("DATABASE_URL"))


caminho_arquivo = r'data/Destino'

# %%


df = pd.to_excel(caminho_arquivo)

df.head(15)
