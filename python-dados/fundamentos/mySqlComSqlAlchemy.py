# Convertido de mySqlComSqlAlchemy.ipynb (Fazendo-Feitos/mysql)

import os

from dotenv import load_dotenv

load_dotenv()

from sqlalchemy import create_engine, text
import pandas as pd

# %%

engine = create_engine(f"mysql+pymysql://root:{os.getenv('MYSQL_PASSWORD', '')}@localhost/python")
conexao = engine.connect()

# %%

query = text("""  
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
""")

# SQLAlchemy não sabe como executar 
# diretamente essa string. Colocar (), 'text' (formato texto) e depois a query

resultado = conexao.execute(query)

for row in resultado:
    print(row)

conexao.close()
engine.dispose()

# %%

query = text("""  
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
""")

df_clientes= pd.read_sql(query,engine) #sempre passar query e engine(endereço db)

conexao.close()
engine.dispose() 

df_clientes.head()
