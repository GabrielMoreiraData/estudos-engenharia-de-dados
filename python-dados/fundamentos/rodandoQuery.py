# Convertido de rodandoQuery.ipynb (Fazendo-Feitos/mysql)

import os

from dotenv import load_dotenv

load_dotenv()

import mysql.connector
import pandas as pd
conexao = mysql.connector.connect(user='root',
                                  password = os.getenv("MYSQL_PASSWORD", ""),
                                  host='localhost',
                                  database='sakila')

cursor= conexao.cursor()

query1 = """ SELECT * 
            FROM sakila.customer 
            WHERE store_id = 1 """

query2 = """ 
    SELECT 
        `c`.`name` AS `category`, SUM(`p`.`amount`) AS `total_sales`
    FROM
        (((((`sakila`.`payment` `p`
        JOIN `sakila`.`rental` `r` ON ((`p`.`rental_id` = `r`.`rental_id`)))
        JOIN `sakila`.`inventory` `i` ON ((`r`.`inventory_id` = `i`.`inventory_id`)))
        JOIN `sakila`.`film` `f` ON ((`i`.`film_id` = `f`.`film_id`)))
        JOIN `sakila`.`film_category` `fc` ON ((`f`.`film_id` = `fc`.`film_id`)))
        JOIN `sakila`.`category` `c` ON ((`fc`.`category_id` = `c`.`category_id`)))
    GROUP BY `c`.`name`
    ORDER BY `total_sales` DESC
"""

escolha = int(input("Digite a escolha (1 ou 2): "))

dataframe = None

if escolha == 1:
    dataframe = pd.read_sql(query1, conexao)
elif escolha== 2:
    dataframe = pd.read_sql(query2, conexao)
else:
    print("1 ou 2!")

cursor.close()
conexao.close()

if dataframe is not None:
    print(dataframe.head())
