# Importando as funções
from src.data_loader import carregar_e_limpar_dados
from src.modeling import criar_tabela_rfm, realizar_clusterizacao
from src.visualization import gerar_grafico

def main():
    print("=== INICIANDO SISTEMA DE ANÁLISE RFM ===")
    
    caminho_arquivo = 'data/raw/online_retail.csv'
    
    try:
        # PASSO 1: Carregar os dados
        df = carregar_e_limpar_dados(caminho_arquivo)
        
        # PASSO 2: Criar a tabela RFM
        tabela_rfm = criar_tabela_rfm(df)
        
        # PASSO 3: Rodar a Clusterização
        #dividir os clientes em 3 perfis
        tabela_final = realizar_clusterizacao(tabela_rfm, n_grupos=3)
        
        # PASSO 4: Mostrar o resultado na tela
        print("\n=== PERFIL DOS GRUPOS (MÉDIAS) ===")
        print("Entenda os números abaixo para nomear seus grupos (ex: VIP, Risco, Comum)")
        print("-" * 50)
        # Mostra a média de cada atributo por grupo
        print(tabela_final.groupby('Cluster').mean().round(2))
        print("-" * 50)
        print(f"Total de Clientes analisados: {len(tabela_final)}")
        
        # PASSO 5: Gerar o gráfico
        gerar_grafico(tabela_final)
        
        print("\nProcesso finalizado! Verifique a imagem na pasta 'outputs'.")
        
    except Exception as erro:
        print(f"\n[ERRO CRÍTICO]: {erro}")
        print("Dica: Verifique se você baixou o 'online_retail.csv' e colocou na pasta 'data/raw/'.")

if __name__ == "__main__":
    main()