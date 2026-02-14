import matplotlib.pyplot as plt
import seaborn as sns
import os

def gerar_grafico(tabela_rfm, caminho_salvar='outputs/grafico_cluster.png'):
    
    print("Gerando gráfico visual dos grupos")
    
    # Configuração do estilo visual
    plt.figure(figsize=(10, 6))
    sns.set_theme(style="whitegrid")
    
    # Criando o gráfico: Eixo X = Frequência, Eixo Y = Valor Gasto
    grafico = sns.scatterplot(
        data=tabela_rfm, 
        x='Frequencia', 
        y='ValorGasto', 
        hue='Cluster',       
        palette='viridis',   
        s=60,                
        alpha=0.8            
    )
    
    plt.title('Segmentação de Clientes: Quem compra mais vs Quem gasta mais')
    plt.xlabel('Frequência (Quantidade de Compras)')
    plt.ylabel('Valor Total Gasto (R$)')
    plt.legend(title='Grupo')
    
    # Garante que a pasta 'outputs' existe antes de salvar
    os.makedirs(os.path.dirname(caminho_salvar), exist_ok=True)
    
    plt.savefig(caminho_salvar)
    print(f"[OK] Gráfico salvo com sucesso em: {caminho_salvar}")