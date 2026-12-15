# Convertido de conexaoMySql.ipynb (Fazendo-Feitos)

import os
from dotenv import load_dotenv

load_dotenv()

import mysql.connector

conexao = mysql.connector.connect(user='root',
                                  password = os.getenv("MYSQL_PASSWORD", ""),
                                  host='localhost',
                                  database='sakila')

cursor= conexao.cursor()


cursor.close()
conexao.close()

# %%

import mysql.connector

config = {
  'user': 'root',
  "password": os.getenv("MYSQL_PASSWORD", ""),
  'host': 'localhost',
  'database': 'sakila'  
}

cnx = mysql.connector.connect(**config)
cursor = cnx.cursor()   

#Ações em banco de dados 
    
cursor.close() 
cnx.close()
