import pandas as pd

def carregar_e_limpar_dados(caminho_arquivo):
    
    print(f"Carregando dados de: {caminho_arquivo}")
    
    try:
        df = pd.read_csv(caminho_arquivo, encoding='ISO-8859-1')
    except FileNotFoundError:
        raise FileNotFoundError(f"Erro: O arquivo não foi encontrado em: {caminho_arquivo}")
    
    # 1. Remover linhas onde o ID do Cliente (CustomerID) é nulo
    df = df.dropna(subset=['CustomerID'])
    
    # 2. Filtros de segurança:
    # Remover devoluções (Quantidade negativa) e erros de sistema (Preço zerado)
    df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]
    
    # 3. Converter a coluna de data para o formato que o Python entende (datetime)
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    
    # 4. Criar coluna de Faturamento Total (Quantidade x Preço Unitário)
    df['TotalVenda'] = df['Quantity'] * df['UnitPrice']
    
    print(f"[OK] Dados limpos com sucesso. Total de transações válidas: {df.shape[0]}")
    return df