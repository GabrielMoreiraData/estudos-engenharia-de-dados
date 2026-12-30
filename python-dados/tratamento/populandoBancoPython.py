# Convertido de populandoBancoPython.ipynb (Fazendo-Feitos/mysql)

import os

from dotenv import load_dotenv

load_dotenv()

import mysql.connector
import pandas as pd

df_caregories = pd.read_csv( r"data/categories.csv",sep=';')
df_stores = pd.read_csv(r"data/stores.csv",sep=';')
df_customers = pd.read_csv(r"data/customers.csv", sep=';').fillna('')
df_products = pd.read_csv(r"data/products.csv",sep=';').fillna('')
df_orders = pd.read_csv(r"data/orders.csv",sep=';')
df_order_items = pd.read_csv(r"data/order_items.csv",sep=';').fillna('')
for col in ['order_date', 'required_date', 'shipped_date']:
    df_orders[col] = pd.to_datetime(df_orders[col], errors='coerce')

df_orders['order_date'] = pd.to_datetime(df_orders['order_date'])
df_orders['required_date'] = pd.to_datetime(df_orders['required_date'])
df_orders['shipped_date'] = pd.to_datetime(df_orders['shipped_date'])


def carregando_categorias(df_caregories):



    conexao = mysql.connector.connect(user = 'root', password = os.getenv("MYSQL_PASSWORD", ""), host = 'localhost', database = 'python')
    cursor = conexao.cursor()

    for _, df_caregories_coluna in df_caregories.iterrows():
        
        cursor.execute('''
                        SELECT category_id
                        FROM python.categories
                        WHERE category_id = %s''',(df_caregories_coluna['category_id'],))

        resultado = cursor.fetchone() 

        if not resultado:
        
            cursor.execute(
            ''' 
            insert into python.categories(
            category_id, 
            category_name
            )

            values (%s,%s)

            ''',(
                df_caregories_coluna['category_id'],
                df_caregories_coluna['category_name']
                
                )
            )


    conexao.commit()

    cursor.close()
    conexao.close()

def carregando_stores(df_stores):



    conexao = mysql.connector.connect(user = 'root', password = os.getenv("MYSQL_PASSWORD", ""), host = 'localhost', database = 'python')
    cursor = conexao.cursor()

    for i, df_stores_colunas in df_stores.iterrows():
        
        cursor.execute('''
                        SELECT store_id
                        FROM python.stores
                        WHERE store_id = %s''',(df_stores_colunas['store_id'],))

        resultado = cursor.fetchone() 

        if not resultado:
        
            cursor.execute(
            ''' 
            insert into python.stores(
            store_id,
            store_name,
            phone,
            email,
            street,
            city,
            state,
            zip_code
            )

            values (%s,%s,%s,%s,%s,%s,%s,%s)

            ''',(
                df_stores_colunas['store_id'],
                df_stores_colunas['store_name'],
                df_stores_colunas['phone'],
                df_stores_colunas['email'],
                df_stores_colunas['street'],
                df_stores_colunas['city'],
                df_stores_colunas['state'],
                df_stores_colunas['zip_code']

            
                )
            )


    conexao.commit()

    cursor.close()
    conexao.close()

def carregando_customers(df_customers):

    conexao = mysql.connector.connect(user = 'root', password = os.getenv("MYSQL_PASSWORD", ""), host = 'localhost', database = 'python')
    cursor = conexao.cursor()

    for i, df_customers_colunas in df_customers.iterrows():
        
        cursor.execute('''
                        SELECT customers_id
                        FROM python.customers
                        WHERE customers_id = %s''',(df_customers_colunas['customer_id'],))

        resultado = cursor.fetchone() 

        if not resultado:
        
            cursor.execute(
            ''' 
            insert into python.customers(
            customers_id,
            first_name,
            last_name,
            phone,
            email,
            street,
            city,
            state,
            zip_code
            )

            values (%s,%s,%s,%s,%s,%s,%s,%s,%s)

            ''',(
                df_customers_colunas['customer_id'],
                df_customers_colunas['first_name'],
                df_customers_colunas['last_name'],
                df_customers_colunas['phone'],
                df_customers_colunas['email'],
                df_customers_colunas['street'],
                df_customers_colunas['city'],
                df_customers_colunas['state'],
                df_customers_colunas['zip_code']

            
                )
            )

    conexao.commit()

    cursor.close()
    conexao.close()

def carregando_products(df_products):

    cnx = mysql.connector.connect(user='root',password = os.getenv("MYSQL_PASSWORD", ""),host='localhost',database='python' )  
    cursor = cnx.cursor() 
  
    for i,df_products_coluna in df_products.iterrows():
        cursor.execute('''SELECT product_id 
                        FROM python.products 
                        WHERE product_id =  %s''',( df_products_coluna['product_id'],))
        result=cursor.fetchone()           
        if not result :    
            #inserir dados 
            cursor.execute(
                '''
                insert into python.products(
                product_id,
                product_name,
                brand_id,
                model_year,
                list_price,
                category_id
                ) 
                values (%s,%s,%s,%s,%s,%s)  
                ''',(
                    df_products_coluna['product_id'],
                    df_products_coluna['product_name'],
                    df_products_coluna['brand_id'],
                    df_products_coluna['model_year'],
                    df_products_coluna['list_price'],
                    df_products_coluna['category_id']
 

                    
                )            
            ) 
    cnx.commit()
    cursor.close() 
    cnx.close()

def carregando_orders(df_orders):
    cnx = None
    cursor = None
    try:
        cnx = mysql.connector.connect(
            user='root',
            password = os.getenv("MYSQL_PASSWORD", ""),
            host='localhost',
            database='python'
        )
        cursor = cnx.cursor()

        for _, df_orders_coluna in df_orders.iterrows():
            cursor.execute(
                """
                SELECT order_id
                FROM python.orders
                WHERE order_id = %s
                """,
                (df_orders_coluna['order_id'],)
            )
            result = cursor.fetchone()

            if not result:
                cursor.execute(
                    """
                    INSERT INTO python.orders (
                        order_id,
                        customers_id,
                        store_id,
                        order_status,
                        required_date,
                        order_date,
                        shipped_date,
                        staff_id
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        df_orders_coluna['order_id'],
                        df_orders_coluna['customer_id'],
                        df_orders_coluna['store_id'],
                        df_orders_coluna['order_status'],
                        df_orders_coluna['required_date'],
                        df_orders_coluna['order_date'],
                        df_orders_coluna['shipped_date'],
                        df_orders_coluna['staff_id']
                    )
                )

        cnx.commit()

    except Exception as erro:
        if cnx is not None and cnx.is_connected():
            cnx.rollback()  # desfaz inserções incompletas e libera a trava
        raise erro          # mostra o erro real na tela

    finally:
        if cursor is not None:
            cursor.close()
        if cnx is not None and cnx.is_connected():
            cnx.close()

def carga_order_items(df_order_items):
    cnx = mysql.connector.connect(
        user='root',
        password = os.getenv("MYSQL_PASSWORD", ""),
        host='localhost',
        database='python'
    )
    cursor = cnx.cursor()

    for _, linha in df_order_items.iterrows():
        item_id = int(linha['item_id'])
        product_id = int(linha['product_id'])
        order_id = int(linha['order_id'])

        cursor.execute(
            """
            SELECT 1
            FROM python.order_items
            WHERE item_id = %s
              AND product_id = %s
              AND order_id = %s
            LIMIT 1
            """,
            (item_id, product_id, order_id)
        )
        result = cursor.fetchone()

        if not result:
            cursor.execute(
                """
                INSERT INTO python.order_items (
                    item_id,
                    product_id,
                    order_id,
                    quantity,
                    list_price,
                    discount
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (
                    item_id,
                    product_id,
                    order_id,
                    tratar_int(linha['quantity']),
                    tratar_float(linha['list_price']),
                    tratar_float(linha['discount'])
                )
            )

    cnx.commit()
    cursor.close()
    cnx.close()


def tratar_int(valor):
    return None if pd.isna(valor) else int(valor)

def tratar_float(valor):
    return None if pd.isna(valor) else float(valor)

def tratar_data(valor):
    return None if pd.isna(valor) else valor.date()

def tratar_int(valor):
    return None if pd.isna(valor) else int(valor)

carregando_categorias(df_caregories)
carregando_products(df_products)
carregando_stores(df_stores)
carregando_customers(df_customers)
carregando_orders(df_orders)
carga_order_items(df_order_items)
