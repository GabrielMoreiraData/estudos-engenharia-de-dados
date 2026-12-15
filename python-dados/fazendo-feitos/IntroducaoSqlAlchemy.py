# Convertido de IntroducaoSqlAlchemy.ipynb (Fazendo-Feitos)

import os
from dotenv import load_dotenv

load_dotenv()

import pandas as pd
import psycopg2
pd.set_option('display.max_columns', None)
caminho_do_arquivo = r"data/V_OCORRENCIA_AMPLA.json"
df = pd.read_json(caminho_do_arquivo, encoding='utf-8-sig')
df.head(3)

# %%

colunas = ["Numero_da_Ocorrencia", "Classificacao_da_Ocorrência", "Data_da_Ocorrencia","Municipio","UF","Regiao","Nome_do_Fabricante","Modelo"]
df = df[colunas]
df.rename( columns={  'Classificacao_da_Ocorrência' : 'Classificacao_da_Ocorrencia'  } ,inplace=True )
df.head()

# %%


from sqlalchemy import create_engine ,Integer, String, Date,VARCHAR
   #tipos de dados ,Integer, String, Date,VARCHAR
   #conexão com  Postgres, MySQL, SQLite e muito mais com alto desempenho 


# String de conexão
conexao = os.getenv("DATABASE_URL")

# Criar uma conexão usando SQLAlchemy
engine = create_engine(conexao)

nome_tabela = 'anac_sqlalchemy' # Nome da tabela nova a ser criada

# Enviado ao banco de dados a criaçao (lembar da importação com varchar, etc.)
df.to_sql(nome_tabela, engine, index=False, if_exists='replace',dtype={ 
                           'Numero_da_Ocorrencia' :   Integer ,
                           'Classificacao_da_Ocorrencia': VARCHAR(50),
                           'Data_da_Ocorrencia':Date  
                           })
#replace = sobrescreve toda a tabela

# if exists = se existir, replace.

#append (no lugar de replace)= adicona dados ao fim da tabela 

# Fechar a conexão
engine.dispose() # dispose = descartar
