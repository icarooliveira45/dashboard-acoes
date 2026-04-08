import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from data import calcular_performance

CORES = {
    "Itaú (ITUB4)": "#003D80",
    "Petrobras (PETR4)": "#009B3A",
    "Vale (VALE3)": "#0060A9",
}


def grafico_preco(nome, df):
    """Gráfico de candlestick + linha de fechamento para uma ação."""
    fig = go.Figure()

    fig.add_trace(go.Candlestick(
        x=df.index,
        open=df["Open"],
        high=df["High"],
        low=df["Low"],
        close=df["Close"],
        name=nome,
        increasing_line_color="#00C48C",
        decreasing_line_color="#FF5252",
    ))

    fig.update_layout(
        title=f"Cotação — {nome} (2025)",
        xaxis_title="Data",
        yaxis_title="Preço (R$)",
        xaxis_rangeslider_visible=False,
        template="plotly_dark",
        height=420,
    )
    return fig


def grafico_comparativo(dados):
    """Gráfico de performance comparativa das 3 ações (base 100)."""
    fig = go.Figure()

    for nome, df in dados.items():
        perf = calcular_performance(df)
        fig.add_trace(go.Scatter(
            x=df.index,
            y=perf,
            name=nome,
            line=dict(color=CORES[nome], width=2),
            mode="lines",
        ))

    fig.add_hline(y=0, line_dash="dash", line_color="gray", opacity=0.5)

    fig.update_layout(
        title="Performance Comparativa em 2025 (%)",
        xaxis_title="Data",
        yaxis_title="Variação % desde jan/2025",
        template="plotly_dark",
        height=420,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    return fig


def grafico_volume(nome, df):
    """Gráfico de volume negociado."""
    cor = CORES[nome]
    fig = px.bar(
        df,
        x=df.index,
        y="Volume",
        title=f"Volume Negociado — {nome} (2025)",
        color_discrete_sequence=[cor],
        template="plotly_dark",
    )
    fig.update_layout(
        xaxis_title="Data",
        yaxis_title="Volume",
        height=300,
    )
    return fig
