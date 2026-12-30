# Convertido de bancoPython.ipynb (Fazendo-Feitos/mysql)

import os

from dotenv import load_dotenv

load_dotenv()

import mysql.connector
import pandas as pd
conexao = mysql.connector.connect(user='root',
                                  password = os.getenv("MYSQL_PASSWORD", ""),
                                  host='localhost',
                                  database='python')

cursor= conexao.cursor()

query = '''
        insert into python.testepython (id,nome) values (1,"Gabriel");
            '''
cursor.execute(query)
conexao.commit()

cursor.close()
conexao.close()
