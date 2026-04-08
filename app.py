import streamlit as st
from data import buscar_dados, resumo_acao
from charts import grafico_preco, grafico_comparativo, grafico_volume

st.set_page_config(
    page_title="Dashboard de Ações 2025",
    page_icon="📈",
    layout="wide",
)

st.title("📈 Dashboard de Ações — 2025")
st.caption("Itaú (ITUB4) · Petrobras (PETR4) · Vale (VALE3)")

# Carrega dados com cache de 15 minutos
@st.cache_data(ttl=900)
def carregar():
    return buscar_dados()

with st.spinner("Buscando dados..."):
    dados = carregar()

if not dados:
    st.error("Não foi possível carregar os dados. Tente novamente.")
    st.stop()

# --- Métricas resumidas ---
st.subheader("Resumo do Ano")
colunas = st.columns(3)

for col, (nome, df) in zip(colunas, dados.items()):
    res = resumo_acao(df)
    delta_str = f"{res['variacao_pct']:+.2f}%"
    with col:
        st.metric(
            label=nome,
            value=f"R$ {res['preco_atual']:.2f}",
            delta=delta_str,
        )
        st.caption(
            f"Mín: R$ {res['minimo']:.2f} · Máx: R$ {res['maximo']:.2f}"
        )

st.divider()

# --- Gráfico comparativo ---
st.subheader("Performance Comparativa")
st.plotly_chart(grafico_comparativo(dados), use_container_width=True)

st.divider()

# --- Gráficos individuais ---
st.subheader("Cotação Individual")
aba_nomes = list(dados.keys())
abas = st.tabs(aba_nomes)

for aba, (nome, df) in zip(abas, dados.items()):
    with aba:
        st.plotly_chart(grafico_preco(nome, df), use_container_width=True)
        st.plotly_chart(grafico_volume(nome, df), use_container_width=True)

        with st.expander("Ver tabela de dados"):
            df_display = df.copy()
            df_display.index = df_display.index.strftime("%d/%m/%Y")
            df_display.columns = ["Abertura", "Máximo", "Mínimo", "Fechamento", "Volume"]
            for c in ["Abertura", "Máximo", "Mínimo", "Fechamento"]:
                df_display[c] = df_display[c].map("R$ {:.2f}".format)
            df_display["Volume"] = df_display["Volume"].map("{:,.0f}".format)
            st.dataframe(df_display, use_container_width=True)

st.divider()
st.caption("Dados: Yahoo Finance via yfinance · Período: 01/01/2025 – 31/12/2025")
