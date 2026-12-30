# Convertido de LendoVariosFormatos.ipynb (Fazendo-Feitos)

import pandas as pd

# %%

# JSON (recorte de 5 colunas, orientado por indice)
origem_pasta = r"data/V_OCORRENCIA_AMPLA_mapeamento.json"
df_json=pd.read_json(origem_pasta, orient="index")
df_json.head()

# %%

#Exel

pasta_origem_excel = r'data/V_OCORRENCIA_AMPLA.xlsx'
df_excel = pd.read_excel(pasta_origem_excel, sheet_name='Base')
df_excel.head()

# %%

#CSV
pasta_origem_CSV = r'data/V_OCORRENCIA_AMPLA.csv'
df_csv = pd.read_csv(pasta_origem_CSV, sep=',')
df_csv.head()

# %%

# parquet
pasta_origem_parquet = r"data/meu_arquivo_parquet.parquet"
df_parquet = pd.read_parquet(pasta_origem_parquet)
df_parquet.head()

# %%

origem_particionado = r"data/meu_arquivo_parquet2.parquet"
df_particionado = pd.read_parquet(origem_particionado,engine="fastparquet")
df_particionado.head()

# %%

# ler um unico arquivo depois da partição
somente_particao = r"data/meu_arquivo_parquet2.parquet/regiao=Sudeste/uf=MG"
# é copiado a pasta e nao o arquivo
df_particao = pd.read_parquet(somente_particao, engine="fastparquet")
df_particao.head()

# %%

import os

pasta = r"data/meu_arquivo_parquet2.parquet/regiao=Sudeste"

df_final = [] # cria lista (dataframe)
# listdir = lisa o diretório(pasta)

for cada_pasta_regiao in os.listdir(pasta): # percorre dentro do endereço acima

    caminho_particao_estado = os.path.join(pasta, cada_pasta_regiao)


    df_estado = pd.read_parquet(caminho_particao_estado, engine='pyarrow')

    df_final.append(df_estado)


    df_completo = pd.concat(df_final,ignore_index=True)


    df_completo.head()
