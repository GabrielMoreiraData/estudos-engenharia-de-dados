# Convertido de carga3meses.ipynb (Fazendo-Feitos)

import os
from dotenv import load_dotenv

load_dotenv()

import pandas as pd
import psycopg2
from datetime import datetime, timedelta

# %%


caminho = r'data/V_OCORRENCIA_AMPLA.json' # variavel usada na linha abaixo'

df = pd.read_json(caminho, encoding='utf-8-sig')

colunas = ["Numero_da_Ocorrencia", "Classificacao_da_Ocorrência", "Data_da_Ocorrencia","Municipio","UF","Regiao","Nome_do_Fabricante"]

df = df[colunas]

df.rename( columns={  'Classificacao_da_Ocorrência' : 'Classificacao_da_Ocorrencia'  } ,inplace=True )

conexao = psycopg2.connect(os.getenv("DATABASE_URL"))




df.head(5)

# %%

cursor = conexao.cursor()
for indice, colunas in df.iterrows():
    cursor.execute('''
    INSERT INTO anac_sqlalchemy (
                Numero_da_Ocorrencia, 
                Classificacao_da_Ocorrencia, 
                Data_da_Ocorrencia, 
                Municipio, 
                UF, 
                Regiao, 
                Nome_do_Fabricante,
                Modelo) VALUES (%s,%s,%s,%s,%s,%s,%s)
    ''',(
                    colunas["Numero_da_Ocorrencia"],
                    colunas["Classificacao_da_Ocorrencia"],
                    colunas["Data_da_Ocorrencia"],
                    colunas["Municipio"],
                    colunas["UF"],
                    colunas["Regiao"],
                    colunas["Nome_do_Fabricante"]
)
)
conexao.commit()
cursor.close()
conexao.close()
