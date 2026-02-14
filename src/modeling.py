import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def criar_tabela_rfm(df):

    print("Calculando métricas RFM (Recência, Frequência, Monetário)")
    
    # Definimos uma data de referência (1 dia após a última venda registrada no arquivo)
    data_referencia = df['InvoiceDate'].max() + pd.timedelta_range(start='1 days', periods=1, freq='D')[0]
    
    # Agrupamos os dados por ID do Cliente
    tabela_rfm = df.groupby(['CustomerID']).agg({
        'InvoiceDate': lambda x: (data_referencia - x.max()).days, # Recência: Dias desde a última compra
        'InvoiceNo': 'count',                                      # Frequência: Quantidade de compras
        'TotalVenda': 'sum'                                        # Monetário: Total gasto
    })
    
    # Renomeando as colunas para ficar organizado
    tabela_rfm.rename(columns={
        'InvoiceDate': 'Recencia',
        'InvoiceNo': 'Frequencia',
        'TotalVenda': 'ValorGasto'
    }, inplace=True)
    
    return tabela_rfm

def realizar_clusterizacao(tabela_rfm, n_grupos=3):
    
    print(f" Aplicando K-Means com {n_grupos} grupos")
    
    # 1. Padronização (StandardScaler)
    escalador = StandardScaler()
    dados_padronizados = escalador.fit_transform(tabela_rfm)
    
    # 2. Aplicação do Modelo K-Means
    kmeans = KMeans(n_clusters=n_grupos, random_state=42, n_init=10)
    kmeans.fit(dados_padronizados)
    
    # 3. Criamos uma coluna nova chamada 'Cluster' com o número do grupo (0, 1, 2...)
    tabela_rfm['Cluster'] = kmeans.labels_
    
    return tabela_rfm