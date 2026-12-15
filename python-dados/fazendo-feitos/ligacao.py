# Convertido de ligacao.ipynb (Fazendo-Feitos)

import os
from dotenv import load_dotenv

load_dotenv()

import psycopg2



conexao = psycopg2.connect(os.getenv("DATABASE_URL"))

cursor = conexao.cursor()
## adiconar coisar ## refatorando o codigo 
conexao.commit()


cursor.close()
conexao.close()
