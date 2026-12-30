# Convertido de mudandoTiposSqlAlchemy.ipynb (Fazendo-Feitos/mysql)

import os

from dotenv import load_dotenv

load_dotenv()

#exemplo conexao sinmples

from sqlalchemy import create_engine 
import pandas as pd
df_customers= pd.read_csv(r"data/customers.csv",sep=';').fillna('')
df_customers.head()


eng = create_engine(f"mysql+mysqldb://root:{os.getenv('MYSQL_PASSWORD', '')}@localhost/python")
cursor = eng.connect()

tabela_destino='clientes_teste_replace'

df_customers.to_sql(name=tabela_destino, con=cursor, if_exists='replace', index=False    )
#                                            replace substitui, append adiciona apartir da ultima linha

# %%

#mudando tipos de colunas
from sqlalchemy import create_engine,VARCHAR,NUMERIC,INTEGER,DATE,DATETIME,String
import pandas as pd

conexao = create_engine(f"mysql+mysqldb://root:{os.getenv('MYSQL_PASSWORD', '')}@localhost/python")

cursor = conexao.connect()

tabela_destino='clientes_schema'

tipo_coluna={
    'customer_id':INTEGER,
    'first_name':VARCHAR(50),
    'last_name':String(50)
     
        }# criar dicionario
#                                                                          dicionario especificando
df_customers.to_sql(name=tabela_destino, con=cursor, if_exists='replace', dtype= tipo_coluna,index=False)
#                                                                  parametro oficial mysql


cursor.close()
eng.dispose()
