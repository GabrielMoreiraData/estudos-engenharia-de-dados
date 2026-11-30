# Estudos de Engenharia de Dados — Python & SQL

Repositório de estudos práticos de **Engenharia de Dados**, reunindo exercícios,
anotações e pequenos projetos em **Python** e **SQL**.

O foco é sair dos fundamentos e chegar em pipelines de dados de ponta a ponta:
extração, transformação, modelagem, carga, orquestração e qualidade.

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16+-4169E1?logo=postgresql&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.x-150458?logo=pandas&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.x-D71F00)

> Repositório em construção: o conteúdo cresce junto com a trilha de estudos.

## Conteúdo

- **Python para dados:** sintaxe, estruturas, funções, orientação a objetos,
  leitura de arquivos, ambientes virtuais e testes.
- **pandas:** limpeza, transformação, joins, agregações e escrita em Parquet/CSV.
- **SQL:** consultas, joins, subqueries, CTEs, window functions e otimização.
- **PostgreSQL:** DDL, modelagem, índices, transações e carga de dados.
- **Pipelines:** ETL/ELT, ingestão de CSV e API, validação e orquestração.
- **Projetos:** aplicações pequenas que juntam as peças em um fluxo completo.

## Estrutura planejada

```text
.
├── python/
│   ├── fundamentos/      # sintaxe, coleções, funções, OOP, arquivos
│   ├── pandas/           # limpeza, transformação e análise
│   ├── ingestao/         # CSV, JSON, APIs e banco de dados
│   └── projetos/         # scripts e pipelines em Python
├── sql/
│   ├── fundamentos/      # SELECT, JOIN, GROUP BY, subqueries
│   ├── modelagem/        # DDL, normalização, chaves e índices
│   ├── analytics/        # CTEs, window functions, agregações
│   └── otimizacao/       # EXPLAIN, índices e boas práticas
├── projetos/             # pipelines completos (Python + SQL)
├── dados/                # apenas dados fictícios ou de exemplo
├── docs/                 # anotações e referências
└── README.md
```

Cada pasta de estudo terá um `README.md` curto explicando o objetivo, os
arquivos e como executar os exemplos.

## Tecnologias

| Ferramenta | Uso |
|---|---|
| Python 3.12+ | linguagem principal dos scripts e pipelines |
| pandas | manipulação e transformação de dados |
| SQLAlchemy + psycopg | acesso ao PostgreSQL a partir do Python |
| PostgreSQL 16+ | banco para modelagem e práticas de SQL |
| pytest | testes dos scripts e das transformações |
| Jupyter Notebook | exploração e anotações |
| Git e GitHub | versionamento e histórico de estudos |

## Como começar

Pré-requisitos: Python 3.12+, Git e, para os estudos de SQL, um PostgreSQL local
ou em container.

```bash
git clone https://github.com/GabrielMoreiraData/estudos-python-engenharia-de-dados.git
cd estudos-python-engenharia-de-dados

python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Linux/macOS
source .venv/bin/activate

pip install pandas sqlalchemy psycopg[binary] python-dotenv pytest
```

Credenciais de banco ficam em um arquivo `.env` local (nunca versionado):

```dotenv
DATABASE_URL=postgresql+psycopg://usuario:senha@localhost:5432/estudos
```

## Trilha de estudos

- [ ] **1. Python essencial** — tipos, coleções, funções, módulos, erros e arquivos
- [ ] **2. Python aplicado** — OOP, ambientes virtuais, dependências e testes
- [ ] **3. SQL essencial** — SELECT, filtros, JOINs, agregações e subqueries
- [ ] **4. SQL avançado** — CTEs, window functions e otimização com `EXPLAIN`
- [ ] **5. Modelagem** — normalização, chaves, índices e DDL no PostgreSQL
- [ ] **6. pandas** — limpeza, transformação, joins e escrita em Parquet
- [ ] **7. ETL/ELT** — extração de CSV/API, transformação e carga no banco
- [ ] **8. Qualidade** — validação de dados, testes e idempotência
- [ ] **9. Orquestração** — Airflow ou Prefect para agendar o pipeline
- [ ] **10. Nuvem e escala** — S3, BigQuery/Snowflake e Spark

## Projetos sugeridos

1. **CSV → PostgreSQL:** ler um CSV, tratar tipos e datas com pandas, carregar
   no banco via SQLAlchemy e validar a contagem de linhas.
2. **API → Parquet → PostgreSQL:** consumir uma API pública, salvar o resultado
   em Parquet e carregar uma tabela analítica.
3. **Modelo dimensional:** criar um esquema estrela simples (fato + dimensões)
   e responder perguntas com SQL.
4. **Pipeline com qualidade:** adicionar checagens de nulos, duplicatas e
   domínio de valores antes da carga.
5. **Orquestração:** transformar um dos projetos acima em uma DAG agendada.

## Convenções

- Código Python em `snake_case`, com nomes descritivos e docstrings curtas.
- SQL com palavras-chave em maiúsculas e um arquivo por exercício ou consulta.
- Commits no padrão [Conventional Commits](https://www.conventionalcommits.org/):
  `feat:`, `fix:`, `docs:`, `test:` e `chore:`.
- Nenhum dado real, credencial ou informação pessoal é versionado. Use apenas
  dados fictícios em `dados/` e variáveis de ambiente para segredos.

## Referências

- [Documentação do Python](https://docs.python.org/3/)
- [Documentação do pandas](https://pandas.pydata.org/docs/)
- [Documentação do PostgreSQL](https://www.postgresql.org/docs/)
- [SQLAlchemy](https://docs.sqlalchemy.org/)
- [Awesome Data Engineering](https://github.com/igorbarinov/awesome-data-engineering)

---

Feito por [Gabriel Moreira](https://github.com/GabrielMoreiraData) para estudos
de Engenharia de Dados.
