import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px 

from src.data_loader import carregar_e_limpar_dados
from src.modeling import criar_tabela_rfm, realizar_clusterizacao

#Configuração da Página
st.set_page_config(page_title="Dashboard RFM", layout="wide")

st.title("📊 OmniRetail RFM Engine")
st.markdown("Segmentação de Clientes automática usando **K-Means**.")

#SIDEBAR
st.sidebar.header("Configurações")

#Upload de Arquivo
arquivo_upload = st.sidebar.file_uploader("Carregue seu CSV", type=["csv", "xlsx"])

#Escolha do número de Clusters
k_clusters = st.sidebar.slider("Número de Grupos (Clusters)", min_value=2, max_value=8, value=3)


caminho_padrao = 'data/raw/online_retail.csv'

if arquivo_upload is not None:
    df_raw = carregar_e_limpar_dados(arquivo_upload)
    st.success("Arquivo carregado com sucesso!")
elif io_error := True:
    try:
        df_raw = carregar_e_limpar_dados(caminho_padrao)
        st.info(f"Usando dados de exemplo: {caminho_padrao}")
    except:
        st.warning("Por favor, faça upload de um arquivo CSV.")
        st.stop()

#Abas para organizar a visualização
aba1, aba2, aba3 = st.tabs(["📋 Dados", "🔍 Análise de Grupos", "📈 Gráficos Avançados"])

with aba1:
    st.subheader("Visualização dos Dados Limpos")
    st.dataframe(df_raw.head(100))
    st.metric("Total de Transações", df_raw.shape[0])

with aba2:
    with st.spinner('Calculando RFM e Clusterizando...'):
        tabela_rfm = criar_tabela_rfm(df_raw)
        tabela_final = realizar_clusterizacao(tabela_rfm, n_grupos=k_clusters)
    
    st.subheader("Médias por Grupo")
    medias = tabela_final.groupby('Cluster').mean().round(2)
    st.dataframe(medias.style.highlight_max(axis=0, color='lightgreen'))
    
    csv = tabela_final.to_csv(index=True).encode('utf-8')
    st.download_button(
        "📥 Baixar Resultados (CSV)",
        csv,
        "segmentacao_clientes.csv",
        "text/csv",
        key='download-csv'
    )

with aba3:
    st.subheader("Visualização Interativa")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Dispersão: Frequência vs Valor**")
        fig, ax = plt.subplots(figsize=(8, 5))
        sns.scatterplot(data=tabela_final, x='Frequencia', y='ValorGasto', hue='Cluster', palette='viridis', ax=ax)
        st.pyplot(fig)
        
    with col2:
        st.markdown("**Boxplot: Comparação de Valor**")
        fig2, ax2 = plt.subplots(figsize=(8, 5))
        sns.boxplot(data=tabela_final, x='Cluster', y='ValorGasto', palette='viridis', showfliers=False, ax=ax2)
        st.pyplot(fig2)

    #Gráfico 3D Interativo
    st.markdown("---")
    st.subheader("Visão 3D (Arraste para girar)")
    fig_3d = px.scatter_3d(
        tabela_final, 
        x='Recencia', 
        y='Frequencia', 
        z='ValorGasto',
        color='Cluster',
        opacity=0.7,
        size_max=10
    )
    st.plotly_chart(fig_3d, use_container_width=True)