# &#x20;# DATA2 — Inteligência de Mercado e Benchmarking para o Nur Mah Museum

# 

# Projeto desenvolvido para o desafio técnico \*\*DATA2 — Ciência e Análise de Dados\*\* da CODE\[] Jr.

# 

# O objetivo do projeto é analisar o setor cultural e de exposições nos Estados Unidos a partir do dataset \*\*Museum Directory Dataset\*\*, apoiando decisões estratégicas para o \*\*Nur Mah Museum\*\*, um museu de arte moderna em expansão.

# 

# \---

# 

# \## 1. Contexto do projeto

# 

# A direção do Nur Mah Museum deseja compreender como sua receita e tipologia se comparam com o restante do mercado cultural. Para isso, foi realizada uma análise exploratória de dados considerando museus, zoológicos, aquários, jardins botânicos, instituições de preservação histórica e organizações culturais relacionadas.

# 

# A análise buscou responder três perguntas principais:

# 

# \- Qual é a distribuição financeira entre diferentes tipos de museus?

# \- Como a composição dos tipos de museus varia geograficamente?

# \- Existem discrepâncias financeiras que distorcem a leitura do mercado?

# 

# Ao final, foram elaboradas recomendações estratégicas para apoiar decisões de captação de recursos, parcerias e posicionamento institucional.

# 

# \---

# 

# \## 2. Dataset utilizado

# 

# O dataset utilizado foi o \*\*Museum Directory Dataset\*\*, disponibilizado publicamente no Kaggle.

# 

# A base contém informações como:

# 

# \- nome do museu;

# \- tipo de museu;

# \- localização administrativa;

# \- localização física;

# \- estado;

# \- latitude e longitude;

# \- período fiscal;

# \- receita (`Revenue`);

# \- renda (`Income`).

# 

# A base original possui:

# 

# \- \*\*33.072 registros\*\*;

# \- \*\*25 colunas\*\*.

# 

# Após o processo de limpeza e tratamento de duplicidades, a base final ficou com:

# 

# \- \*\*32.847 registros\*\*;

# \- \*\*34 colunas\*\*.

# 

# \---

# 

# \## 3. Tecnologias utilizadas

# 

# O projeto foi desenvolvido em Python, utilizando as seguintes bibliotecas:

# 

# \- `pandas`

# \- `numpy`

# \- `matplotlib`

# \- `seaborn`

# \- `jupyter`

# \- `notebook`

# 

# \---

# 

# \## 4. Estrutura do projeto

# 

# ```text

# data2-nur-mah-museum/

# ├── data/

# │   ├── raw/

# │   │   └── museums.csv

# │   └── processed/

# │       └── museums-cleaned.csv

# ├── docs/

# │   └── plano-de-execucao.md

# ├── images/

# │   └── charts/

# ├── notebooks/

# │   └── data2-nur-mah-museum-analysis.ipynb

# ├── reports/

# │   └── relatorio-tecnico.md

# ├── src/

# │   └── data\_cleaning.py

# ├── .gitignore

# ├── README.md

# └── requirements.txt

