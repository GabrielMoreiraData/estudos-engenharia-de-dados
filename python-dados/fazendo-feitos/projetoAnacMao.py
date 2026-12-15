# Convertido de projetoAnacMao.ipynb (Fazendo-Feitos)

import os
from dotenv import load_dotenv

load_dotenv()

import pandas as pandas

pandas.set_option('display.max_columns', None) # mostrar todas as colunas

caminho_do_arquivo = r"data/V_OCORRENCIA_AMPLA.json" # caminho
dataframe = pandas.read_json(caminho_do_arquivo, encoding='utf-8-sig') #dataframe é igual a pandas.ler json (caminho e encoding)

dataframe.head(3)  # 3 linas

# %%

dataframe.columns # comando para aparecer todas as colunas inseridas no dataframe

# %%

apenas_colunas = ["Numero_da_Ocorrencia", "Classificacao_da_Ocorrência", "Data_da_Ocorrencia",
                                          "Municipio","UF","Regiao","Nome_do_Fabricante"]
dataframe = dataframe[apenas_colunas]
dataframe.head() # tratativa de dados (jupiter inteiro)

# %%

dataframe.rename(columns={'Classificacao_da_Ocorrência'  :   'Classificacao_da_Ocorrencia' }, inplace= True)
dataframe.head(10)
# nota: antes de passar parametro, colocar virgula.

# pesquisar oq inplace faz (nao mudou antes de eu colocar)

# %%

import psycopg2



# Criar uma conexão
conexao = psycopg2.connect(os.getenv("DATABASE_URL"))

# %%

# passo 7

cursor = conexao.cursor()
# delete antes da carga

cursor.execute('''

    DELETE FROM Anac
    
''')

conexao.commit()

# %%


for indice,coluna in dataframe.iterrows():    # for que percorre linha a linha do DataFrame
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
