# Plano de Execução — DATA2

## Etapa 1 — Setup

- Criar repositório público.
- Criar branch `feature/code-challenge`.
- Adicionar estrutura de pastas.
- Colocar `museums.csv` em `data/raw/`.

Commit sugerido:

```bash
git commit -m "chore: setup project structure"
```

## Etapa 2 — Perfil inicial dos dados

- Carregar CSV.
- Ver dimensões, colunas e tipos.
- Medir valores nulos.
- Medir duplicidades.
- Ver estatísticas de `Income` e `Revenue`.

Commit sugerido:

```bash
git commit -m "feat: add initial data profiling"
```

## Etapa 3 — Limpeza

- Padronizar nomes de colunas.
- Converter `Income` e `Revenue` para numérico.
- Marcar valores ausentes e negativos.
- Criar `revenue_log1p` para análise com outliers.
- Salvar dataset limpo.

Commit sugerido:

```bash
git commit -m "feat: add data cleaning pipeline"
```

## Etapa 4 — EDA

- Receita por tipo de museu.
- Quantidade de instituições por estado.
- Composição de tipos por estado.
- Outliers de receita.

Commit sugerido:

```bash
git commit -m "feat: add exploratory data analysis"
```

## Etapa 5 — Recomendações e relatório

- Criar três recomendações executivas.
- Finalizar README.
- Finalizar relatório técnico.

Commit sugerido:

```bash
git commit -m "docs: add technical report and recommendations"
```

## Etapa 6 — Entrega

- Subir branch para GitHub.
- Abrir Pull Request de `feature/code-challenge` para `main`.
- Enviar link do Pull Request.
