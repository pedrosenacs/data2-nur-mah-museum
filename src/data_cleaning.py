"""Funções auxiliares para limpeza do dataset Museums.

Este arquivo foi criado para manter o notebook mais organizado.
"""

import numpy as np
import pandas as pd


def standardize_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Padroniza nomes de colunas para snake_case."""
    clean_columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace("(", "", regex=False)
        .str.replace(")", "", regex=False)
        .str.replace("/", "_", regex=False)
        .str.replace("-", "_", regex=False)
        .str.replace(" ", "_", regex=False)
    )
    df = df.copy()
    df.columns = clean_columns
    return df


def clean_financial_columns(df: pd.DataFrame, columns=("income", "revenue")) -> pd.DataFrame:
    """Converte colunas financeiras para numérico e marca valores inválidos.

    Regra adotada:
    - valores não numéricos viram NaN;
    - valores negativos são mantidos em colunas originais, mas marcados em flags;
    - cria versões não negativas das colunas para análises de distribuição.
    """
    df = df.copy()
    for col in columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
            df[f"{col}_is_missing"] = df[col].isna()
            df[f"{col}_is_negative"] = df[col] < 0
            df[f"{col}_non_negative"] = df[col].where(df[col] >= 0, np.nan)
            df[f"{col}_log1p"] = np.log1p(df[f"{col}_non_negative"])
    return df


def add_revenue_category(df: pd.DataFrame, revenue_col="revenue_non_negative") -> pd.DataFrame:
    """Cria uma categoria simples de porte financeiro usando quartis."""
    df = df.copy()
    if revenue_col in df.columns:
        valid = df[revenue_col].dropna()
        if valid.nunique() >= 4:
            df["revenue_category"] = pd.qcut(
                df[revenue_col],
                q=4,
                labels=["baixo", "médio-baixo", "médio-alto", "alto"],
                duplicates="drop",
            )
        else:
            df["revenue_category"] = "indefinido"
    return df


def remove_likely_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicatas exatas e duplicatas prováveis por nome + estado.

    A regra é conservadora: primeiro remove linhas exatamente iguais; depois remove
    repetições do mesmo nome de museu no mesmo estado administrativo.
    """
    df = df.copy()
    df = df.drop_duplicates()
    subset = ["museum_name", "state_administrative_location"]
    if all(col in df.columns for col in subset):
        df = df.drop_duplicates(subset=subset, keep="first")
    return df
