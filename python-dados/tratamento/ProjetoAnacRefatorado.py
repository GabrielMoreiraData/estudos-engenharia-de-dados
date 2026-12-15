# Convertido de ProjetoAnacRefatorado.ipynb (Fazendo-Feitos)

import os
from dotenv import load_dotenv

load_dotenv()

import pandas as pandas
import psycopg2

# %%


caminho_do_arquivo = r"data/V_OCORRENCIA_AMPLA.json" # caminho
dataframe = pandas.read_json(caminho_do_arquivo, encoding='utf-8-sig') #dataframe é igual a pandas.ler json (caminho e encoding)

# %%

apenas_colunas = ["Numero_da_Ocorrencia", "Classificacao_da_Ocorrência", "Data_da_Ocorrencia",
                                          "Municipio","UF","Regiao","Nome_do_Fabricante"]
dataframe = dataframe[apenas_colunas]
dataframe.rename(columns={'Classificacao_da_Ocorrência'  :   'Classificacao_da_Ocorrencia' }, inplace= True)

# %%


# Criar uma conexão
conexao = psycopg2.connect(os.getenv("DATABASE_URL"))

# %%

cursor = conexao.cursor()
cursor.execute('''

    DELETE FROM Anac
    
''')


for indice,coluna in dataframe.iterrows():   
    cursor.execute("""
                
                INSERT INTO Anac (     
                    Numero_da_Ocorrencia, 
                    Classificacao_da_Ocorrencia, 
                    Data_da_Ocorrencia, 
                    Municipio,                        
                    UF, 
                    Regiao, 
                    Nome_do_Fabricante
            )   VALUES (%s,%s,%s,%s,%s,%s,%s)
            """ ,(
                            coluna["Numero_da_Ocorrencia"],
                            coluna["Classificacao_da_Ocorrencia"],
                            coluna["Data_da_Ocorrencia"],
                            coluna["Municipio"],
                            coluna["UF"],
                            coluna["Regiao"],
                            coluna["Nome_do_Fabricante"],         
                    )
                    )
conexao.commit()  # sempre fora do for
cursor.close()
conexao.close()
