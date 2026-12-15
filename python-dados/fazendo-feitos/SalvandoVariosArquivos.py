# Convertido de SalvandoVariosArquivos.ipynb (Fazendo-Feitos)

import os
from dotenv import load_dotenv

load_dotenv()

from sqlalchemy import create_engine
import pandas as pd
#conexao com banco de dados
engine = create_engine(os.getenv("DATABASE_URL"))

"""
query = 
select 
id
,dt_ocorrencia
,uf
,regiao
,classificacao_da_ocorrencia
from public.anac_mapeamento


df=pd.read_sql_query(query,engine ) """
"""Para ler a tabela direto do PostgreSQL sem escrever uma consulta SQL,
 basta apagar a variável query e trocar pd.read_sql_query() por pd.read_sql_table()"""

colunas = ['id', 'dt_ocorrencia', 'uf', 'regiao', 'classificacao_da_ocorrencia']
df = pd.read_sql_table('anac_mapeamento', engine, schema='public', columns=colunas)

df.head(15)

# %%

'''
orient determina a orientação do formato JSON resultante

"split" (Padrão):

Os dados do DataFrame são divididos em uma lista de registros (linhas).
Cada registro é um dicionário representando uma linha do DataFrame.
Exemplo: {"index": {"0": 1, "1": 2}, "columns": ["A", "B"], "data": [[1, 4], [2, 5]]}.

"records":
Cada registro representa uma linha e é uma lista de dicionários.
Cada dicionário contém os pares chave-valor representando coluna-valor.
Exemplo: [{"index": 0, "A": 1, "B": 4}, {"index": 1, "A": 2, "B": 5}].

"index":
As chaves são os índices das linhas, e os valores são os registros (dicionários).
Exemplo: {"0": {"A": 1, "B": 4}, "1": {"A": 2, "B": 5}}.

"columns":
As chaves são os nomes das colunas, e os valores são os registros (dicionários).
Exemplo: {"A": {"0": 1, "1": 2}, "B": {"0": 4, "1": 5}}.

"values":
Os valores são uma lista de listas representando os valores das células do DataFrame.
Exemplo: [[1, 4], [2, 5]].

"table":
A saída é um objeto JSON com uma chave schema contendo informações sobre o DataFrame (índices, colunas) e uma chave data contendo uma lista de listas com os dados.
Exemplo: {"schema": {"fields": [{"name": "index", "type": "integer"}, {"name": "A", "type": "integer"}, {"name": "B", "type": "integer"}], "primaryKey": ["index"], "pandas_version": "0.20.0"}, "data": [[0, 1, 4], [1, 2, 5]]}.
'''

# %%

"""
Para criar um .arquivo diferente os passos são:

Padrões: Importações (pandas, sqlAlchemy), Conexão (postgreesql//)

Conexão: engine = create_engine(os.getenv("DATABASE_URL"))

Definir colunas: colunas = ['id', 'dt_ocorrencia', 'uf', 'regiao', 'classificacao_da_ocorrencia']

Ver e ler DataFrame: df = pd.read_sql_table('anac_mapeamento', engine, schema='public', columns=colunas)

"""

# %%

pasta_destino_json = r"data/V_OCORRENCIA_AMPLA.json"
df.to_json(pasta_destino_json,orient="index")

# %%

#Excel
pasta_destino_excel = r"data/V_OCORRENCIA_AMPLA.xlsx"
df.to_excel(pasta_destino_excel,index = False,sheet_name="Base")

# %%

#csv
pasta_destino_csv = r"data/V_OCORRENCIA_AMPLA.csv"
df.to_csv(pasta_destino_csv, sep=',',index=False)

# %%

pasta_destino_parquet = r"data/meu_arquivo_parquet.parquet"
# Salve o DataFrame em um arquivo Parquet
df.to_parquet(pasta_destino_parquet, index=False,engine='pyarrow')

# %%

# Especifique as colunas para particionamento
pasta_destino_particionado = r"data/meu_arquivo_parquet2.parquet" # tem q muda o nome
colunas_particionamento = ['regiao','uf']
# Salvando particionados
df.to_parquet(pasta_destino_particionado, index=False,
              partition_cols=colunas_particionamento,
              engine='pyarrow'
              )
