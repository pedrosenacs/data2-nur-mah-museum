# &#x20;# Relatório Técnico — DATA2: Inteligência de Mercado e Benchmarking para o Nur Mah Museum

# 

# \## 1. Contextualização do problema

# 

# O Nur Mah Museum é um museu de arte moderna em expansão que deseja compreender melhor o panorama do setor cultural e de exposições nos Estados Unidos. A direção executiva busca informações que apoiem decisões relacionadas à captação de recursos, formação de parcerias e posicionamento institucional.

# 

# Para apoiar essa tomada de decisão, foi utilizado o dataset público Museum Directory Dataset, que reúne informações sobre museus, zoológicos, aquários, jardins botânicos, instituições de preservação histórica e organizações culturais relacionadas. A base contém dados institucionais, geográficos e financeiros, incluindo a variável `Revenue`, utilizada como referência para análise de receita.

# 

# O objetivo principal deste projeto foi transformar os dados disponíveis em uma análise exploratória clara, identificando padrões de mercado, discrepâncias financeiras e oportunidades estratégicas para o Nur Mah Museum.

# 

# \---

# 

# \## 2. Interpretação do desafio

# 

# O desafio foi interpretado como um projeto de análise de dados com foco em inteligência de mercado. A análise buscou responder às seguintes perguntas principais:

# 

# \- Qual é a distribuição financeira entre os diferentes tipos de museus?

# \- Como a composição dos tipos de museus varia geograficamente?

# \- Existem discrepâncias financeiras relevantes que distorcem a leitura do mercado?

# \- Quais recomendações estratégicas podem ser extraídas para apoiar a direção do Nur Mah Museum?

# 

# Como o Nur Mah Museum é um museu de arte moderna, foi dada atenção especial à categoria `ART MUSEUM`, por ser a mais próxima do posicionamento institucional do museu fictício.

# 

# \---

# 

# \## 3. Abordagem escolhida

# 

# A solução foi desenvolvida em Python, utilizando um Jupyter Notebook como principal artefato analítico. Essa escolha permitiu combinar código, visualizações e narrativa explicativa em um único documento.

# 

# As principais bibliotecas utilizadas foram:

# 

# \- `pandas`, para manipulação e análise de dados;

# \- `numpy`, para operações numéricas;

# \- `matplotlib` e `seaborn`, para construção de gráficos;

# \- `jupyter`, para organização do notebook analítico.

# 

# A análise seguiu as seguintes etapas:

# 

# 1\. Carregamento da base de dados;

# 2\. Diagnóstico inicial de qualidade;

# 3\. Tratamento de valores nulos, inconsistências e duplicidades;

# 4\. Engenharia de features;

# 5\. Análise exploratória de dados;

# 6\. Visualizações;

# 7\. Identificação de outliers;

# 8\. Recomendações estratégicas.

# 

# \---

# 

# \## 4. Qualidade dos dados e decisões de limpeza

# 

# A base original possui 33.072 registros e 25 colunas. As colunas incluem dados institucionais, localização administrativa e física, tipo de museu, códigos geográficos e variáveis financeiras como `Income` e `Revenue`.

# 

# Durante o diagnóstico inicial, foram identificados valores ausentes em diversas colunas. Algumas colunas apresentaram percentuais muito elevados de ausência, como `Alternate Name`, `Institution Name` e campos relacionados ao endereço físico. Essas colunas foram mantidas como referência, mas não foram utilizadas como variáveis centrais da análise.

# 

# A coluna `Revenue`, apesar de essencial para o estudo, apresentou aproximadamente 32,60% de valores ausentes. Além disso, foram identificados valores iguais a zero e valores negativos. Por esse motivo, a análise financeira foi conduzida com cautela, evitando conclusões baseadas apenas em médias simples.

# 

# Também foram observadas possíveis duplicidades institucionais. Não foram encontradas duplicatas exatas, mas foram identificados registros repetidos considerando combinações como nome do museu e estado administrativo. Para tratar esse problema, foi aplicada uma regra conservadora de remoção de duplicidades prováveis, considerando registros com mesmo nome de museu e mesmo estado administrativo.

# 

# Após essa etapa, a base passou de 33.072 registros para 32.847 registros, resultando na remoção de 225 possíveis duplicatas.

# 

# \---

# 

# \## 5. Engenharia de features

# 

# Foram criadas variáveis auxiliares para melhorar a análise financeira e facilitar a interpretação dos dados.

# 

# As principais variáveis criadas foram:

# 

# \- `revenue\_non\_negative`: versão da receita considerando apenas valores não negativos;

# \- `revenue\_log1p`: transformação logarítmica de `Revenue + 1`, usada para reduzir o impacto visual de outliers;

# \- `revenue\_category`: categorização da receita em faixas de porte financeiro;

# \- indicadores auxiliares para valores ausentes e negativos.

# 

# A transformação logarítmica foi utilizada porque a variável `Revenue` apresentou forte assimetria. A média de receita era muito superior à mediana, indicando que poucas instituições com receitas extremamente altas poderiam distorcer a leitura geral do mercado.

# 

# \---

# 

# \## 6. Análise exploratória dos dados

# 

# \### 6.1 Distribuição por tipo de museu

# 

# A análise inicial mostrou que a base é fortemente concentrada em instituições de `HISTORIC PRESERVATION` e `GENERAL MUSEUM`.

# 

# A distribuição percentual indicou que:

# 

# \- `HISTORIC PRESERVATION` representa aproximadamente 44,89% da base;

# \- `GENERAL MUSEUM` representa aproximadamente 26,43%;

# \- `ART MUSEUM` representa aproximadamente 9,75%.

# 

# Esses resultados mostram que museus de arte são uma parcela relevante, mas não dominante, do dataset. Por isso, comparações financeiras do Nur Mah Museum com a média geral da base poderiam gerar interpretações distorcidas, já que a maior parte dos registros pertence a categorias de natureza institucional diferente.

# 

# \---

# 

# \### 6.2 Distribuição financeira por tipo de museu

# 

# A análise financeira por tipo de museu mostrou diferenças relevantes entre as categorias.

# 

# A categoria `ART MUSEUM`, mais próxima do posicionamento do Nur Mah Museum, apresentou a maior receita mediana entre os tipos analisados, com valor aproximado de US$ 1,47 milhão.

# 

# Apesar disso, a média de receita dos museus de arte foi muito superior à mediana, indicando presença de outliers financeiros. Esse comportamento reforça que poucas instituições de grande porte elevam a média e podem distorcer a interpretação do mercado.

# 

# Por esse motivo, a mediana foi considerada uma métrica mais adequada para benchmarking do que a média simples. Para o Nur Mah Museum, a comparação estratégica deve priorizar museus de arte e instituições de porte financeiro semelhante.

# 

# \---

# 

# \### 6.3 Distribuição geográfica

# 

# A análise geográfica mostrou que a distribuição de instituições culturais não é uniforme entre os estados.

# 

# Os estados com maior quantidade de instituições foram:

# 

# \- Califórnia;

# \- Nova York;

# \- Texas;

# \- Pensilvânia;

# \- Ohio;

# \- Illinois;

# \- Flórida;

# \- Michigan;

# \- Massachusetts;

# \- Virgínia.

# 

# A Califórnia foi o estado com maior quantidade de registros, seguida por Nova York e Texas. Além do volume total, a composição por tipo de museu também varia entre os estados.

# 

# Na Califórnia, os museus de arte representam aproximadamente 13% dos registros. Em Nova York, essa participação é de aproximadamente 11%. Já estados como Pensilvânia e Ohio apresentam maior concentração relativa em instituições de preservação histórica.

# 

# Esse resultado indica que estratégias de benchmarking, captação de recursos e parcerias devem considerar não apenas a quantidade total de instituições por estado, mas também a composição do ecossistema cultural local.

# 

# \---

# 

# \### 6.4 Outliers financeiros

# 

# A análise de outliers confirmou a existência de discrepâncias relevantes na variável `Revenue`.

# 

# Utilizando a regra do intervalo interquartil, o limite superior foi definido em aproximadamente US$ 419.635. Com esse critério, foram identificadas 3.812 instituições classificadas como outliers financeiros.

# 

# A tabela de maiores outliers mostrou várias instituições com o mesmo valor máximo de receita, muitas delas associadas a grandes organizações universitárias. Esse padrão sugere que, em alguns casos, a receita pode estar vinculada à instituição mantenedora ou ao grupo institucional, e não necessariamente ao museu individual.

# 

# O histograma em escala logarítmica reforçou a forte assimetria da distribuição financeira. Há uma concentração expressiva de instituições com receita zero ou muito baixa, enquanto uma parcela menor apresenta receitas extremamente elevadas.

# 

# Portanto, análises baseadas apenas na média podem distorcer a leitura do mercado.

# 

# \---

# 

# \## 7. Recomendações estratégicas

# 

# \### 7.1 Realizar benchmarking segmentado com museus de arte

# 

# A categoria `ART MUSEUM` apresentou a maior receita mediana entre os tipos analisados. Como o Nur Mah Museum é um museu de arte moderna, a comparação estratégica deve priorizar instituições dessa mesma categoria.

# 

# Comparar o museu com a média geral do dataset pode gerar conclusões distorcidas, pois a base é dominada por instituições de preservação histórica e museus gerais, que possuem características institucionais diferentes.

# 

# \*\*Ação recomendada:\*\* criar um painel interno de benchmarking com museus de arte de porte semelhante, utilizando mediana, quartis e faixas de receita como referência.

# 

# \---

# 

# \### 7.2 Priorizar parcerias em estados com ecossistema cultural mais denso

# 

# A análise geográfica mostrou que Califórnia, Nova York, Texas, Pensilvânia e Ohio concentram grande quantidade de instituições culturais. Além disso, estados como Califórnia e Nova York apresentam presença relevante de museus de arte.

# 

# Esses mercados podem oferecer maior potencial para parcerias, editais, intercâmbio institucional, captação com patrocinadores e aprendizado com organizações maduras.

# 

# \*\*Ação recomendada:\*\* mapear potenciais parceiros e patrocinadores em estados com alta densidade cultural, priorizando inicialmente regiões com presença relevante de `ART MUSEUM`.

# 

# \---

# 

# \### 7.3 Evitar decisões baseadas apenas na média de receita

# 

# A análise identificou forte assimetria na variável `Revenue`, com 3.812 outliers financeiros pelo critério IQR. Também foram observados casos em que múltiplos museus associados a grandes instituições apresentam o mesmo valor máximo de receita, sugerindo possível influência de organizações mantenedoras.

# 

# Por isso, a média pode superestimar o padrão financeiro típico do mercado e gerar metas pouco realistas para instituições de porte intermediário.

# 

# \*\*Ação recomendada:\*\* utilizar mediana, quartis e análise por categoria para definir metas financeiras realistas, evitando que grandes outliers sejam tratados como referência direta para o Nur Mah Museum.

# 

# \---

# 

# \## 8. Dificuldades encontradas

# 

# As principais dificuldades encontradas durante o desenvolvimento foram:

# 

# \- alto percentual de valores ausentes em algumas colunas;

# \- presença de valores financeiros zerados, negativos ou ausentes;

# \- forte assimetria na variável `Revenue`;

# \- existência de possíveis duplicidades institucionais;

# \- presença de múltiplos registros associados a grandes organizações mantenedoras;

# \- necessidade de interpretar valores extremos sem distorcer a análise de mercado.

# 

# Essas dificuldades reforçam a importância de uma etapa cuidadosa de limpeza, diagnóstico e documentação das decisões tomadas.

# 

# \---

# 

# \## 9. Possíveis melhorias futuras

# 

# Como melhorias futuras, recomenda-se:

# 

# \- enriquecer a base com informações externas, como população, turismo, PIB estadual e investimento público em cultura;

# \- criar um dashboard interativo em Streamlit, Power BI ou Tableau;

# \- aplicar técnicas mais avançadas de detecção de duplicidades com similaridade textual;

# \- construir um modelo preditivo para estimar receita com base em tipo de museu, localização e características institucionais;

# \- analisar separadamente instituições independentes e instituições vinculadas a universidades ou grandes organizações mantenedoras.

# 

# Essas melhorias poderiam aumentar a precisão da análise e gerar recomendações ainda mais específicas para o Nur Mah Museum.

# 

# \---

# 

# \## 10. Uso de Inteligência Artificial

# 

# Ferramentas de Inteligência Artificial foram utilizadas como apoio durante o desenvolvimento do projeto, principalmente para estruturação do repositório, organização do notebook, revisão textual, explicação de conceitos e apoio na elaboração da narrativa analítica.

# 

# As decisões finais de limpeza, análise, interpretação dos resultados e recomendações estratégicas foram revisadas e adaptadas pelo candidato com base nos resultados obtidos no notebook.

# 

# \---

# 

# \## 11. Conclusão

# 

# A análise do Museum Directory Dataset permitiu identificar padrões relevantes no setor cultural dos Estados Unidos. O dataset é majoritariamente composto por instituições de preservação histórica e museus gerais, enquanto museus de arte representam uma parcela menor, porém financeiramente relevante da base.

# 

# A categoria `ART MUSEUM`, mais próxima do posicionamento do Nur Mah Museum, apresentou a maior receita mediana entre os tipos analisados. Esse resultado indica que museus de arte podem formar um grupo estratégico adequado para benchmarking, desde que sejam comparados por porte e contexto institucional.

# 

# A análise também mostrou forte concentração geográfica em estados como Califórnia, Nova York e Texas, além de grande assimetria na distribuição de receita. A presença de outliers financeiros reforça que métricas como mediana, quartis e segmentação por tipo são mais adequadas do que médias gerais.

# 

# Como resultado, recomenda-se que o Nur Mah Museum adote uma estratégia baseada em benchmarking segmentado, priorização geográfica de parcerias e uso cuidadoso de métricas financeiras robustas. Essas ações podem apoiar decisões mais realistas de captação de recursos, posicionamento institucional e desenvolvimento de parcerias estratégicas.

