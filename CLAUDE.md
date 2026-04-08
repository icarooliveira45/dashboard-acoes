# Dashboard de Ações 2025

Dashboard interativo de ações brasileiras construído com Streamlit, Plotly e yfinance.

## Executar

```bash
streamlit run app.py
```

## Instalar dependências

```bash
pip install -r requirements.txt
```

## Estrutura

- `app.py` — layout principal do Streamlit (métricas, tabs, gráficos)
- `data.py` — busca e processamento dos dados via yfinance
- `charts.py` — funções de gráficos Plotly (candlestick, comparativo, volume)
- `requirements.txt` — dependências do projeto

## Ações monitoradas

| Nome              | Ticker    |
|-------------------|-----------|
| Itaú              | ITUB4.SA  |
| Petrobras         | PETR4.SA  |
| Vale              | VALE3.SA  |

Período: 01/01/2025 – 31/12/2025. Fonte: Yahoo Finance via yfinance.

## Cache

Os dados são cacheados por 15 minutos (`@st.cache_data(ttl=900)`) para reduzir chamadas à API.

## Adicionar uma ação

Em `data.py`, adicione a entrada no dicionário `ACOES`:

```python
ACOES = {
    "Itaú (ITUB4)":      "ITUB4.SA",
    "Petrobras (PETR4)": "PETR4.SA",
    "Vale (VALE3)":      "VALE3.SA",
    "Nova Ação":         "TICKER.SA",  # adicione aqui
}
```

Em `charts.py`, adicione a cor correspondente em `CORES`:

```python
CORES = {
    ...
    "Nova Ação": "#HEXCOR",
}
```
