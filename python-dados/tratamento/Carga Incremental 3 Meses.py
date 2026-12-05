
import os
from pathlib import Path

from sqlalchemy import create_engine ,Integer, String, Date,VARCHAR,text
import pandas as pd
from datetime import datetime
from dateutil.relativedelta import relativedelta
from dotenv import load_dotenv

load_dotenv()

pd.set_option('display.max_columns', None)

# Dataset local (pasta data/ ignorada pelo git)
caminho_do_arquivo = Path("data") / "V_OCORRENCIA_AMPLA.json"

df = pd.read_json(caminho_do_arquivo, encoding='utf-8-sig')

colunas = ["Numero_da_Ocorrencia", "Classificacao_da_Ocorrência", "Data_da_Ocorrencia","Municipio","UF","Regiao","Nome_do_Fabricante","Modelo"]

df = df[colunas]

df.rename( columns={  'Classificacao_da_Ocorrência' : 'Classificacao_da_Ocorrencia'  } ,inplace=True )


df.shape[0] # retorna a quantidade total de linhas


from datetime import datetime, timedelta

#Método 1

data_atual = datetime.now()# Data Atual

data_ha_3_meses = data_atual - timedelta(days=90) # Subtrai 3 meses usando timedelta (traz min,sec, etc)

data_ha_3_meses_apenas_data = data_ha_3_meses.date() # .date faz trazer apenas data.

#Método 2
data_atual2 = datetime.now()
d_menos3M = data_atual - relativedelta(months=3)
dAtual_menos3M = d_menos3M.date()


df['Data_da_Ocorrencia'] = pd.to_datetime(df['Data_da_Ocorrencia'])
data_ha_3_meses_apenas_data = pd.to_datetime(data_ha_3_meses_apenas_data)
dt_d_menos3M = pd.to_datetime(dAtual_menos3M)


# %%
dAtual_menos3M = pd.to_datetime(dAtual_menos3M)
df = df[df['Data_da_Ocorrencia'] >= dAtual_menos3M]

quantidade_linhas = df.shape[0]

# Conexão lida do .env (nunca versionado)
engine = create_engine(os.getenv("DATABASE_URL"))

nome_tabela = 'anac_sqlalchemy'

cursor = engine.connect()

# Deletar registros com base no ano atual
cursor=engine.connect() 
delete = text(f'''    delete from public.anac_sqlalchemy	
                  WHERE "Data_da_Ocorrencia" >= CURRENT_DATE - INTERVAL '3 months';
                ''')
deleteMesmo = text(f'''    delete from public.anac_sqlalchemy
                ''')
cursor.execute(deleteMesmo)
cursor.execute(delete)
cursor.commit()

# Enviar DataFrame para o banco de dados
df.to_sql(nome_tabela, engine, index=False, if_exists='append',
                     dtype={ 
                           'Numero_da_Ocorrencia' :   Integer ,
                           'Classificacao_da_Ocorrencia': VARCHAR(50),
                           'Data_da_Ocorrencia':Date  
                           })

engine.dispose()
cursor.close()




