import yfinance as yf
import pandas as pd

ACOES = {
    "Itaú (ITUB4)": "ITUB4.SA",
    "Petrobras (PETR4)": "PETR4.SA",
    "Vale (VALE3)": "VALE3.SA",
}

START = "2025-01-01"
END = "2025-12-31"


def buscar_dados():
    """Baixa os dados históricos de 2025 para as 3 ações."""
    dados = {}
    for nome, ticker in ACOES.items():
        df = yf.download(ticker, start=START, end=END, auto_adjust=True, progress=False)
        df.columns = df.columns.get_level_values(0)
        df = df[["Open", "High", "Low", "Close", "Volume"]].dropna()
        dados[nome] = df
    return dados


def calcular_performance(df):
    """Retorna a variação percentual acumulada desde o início do período."""
    return (df["Close"] / df["Close"].iloc[0] - 1) * 100


def resumo_acao(df):
    """Retorna métricas resumidas de uma ação."""
    preco_atual = df["Close"].iloc[-1]
    preco_inicio = df["Close"].iloc[0]
    variacao_pct = (preco_atual / preco_inicio - 1) * 100
    minimo = df["Close"].min()
    maximo = df["Close"].max()
    return {
        "preco_atual": preco_atual,
        "variacao_pct": variacao_pct,
        "minimo": minimo,
        "maximo": maximo,
    }
