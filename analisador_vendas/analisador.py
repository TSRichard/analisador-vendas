"""
Analisador de Vendas - Portfólio Python
Autor: Seu Nome
Descrição: Lê dados de vendas, calcula estatísticas e gera relatório + gráfico
"""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime

# Configurações
DATA_PATH = Path("C:/Richard/Documentos/Visual Studio/python/analisador_vendas/data/vendas.csv")
OUTPUT_DIR = Path(__file__).parent / "output"
RELATORIO_PATH = OUTPUT_DIR / "relatorio.txt"
GRAFICO_PATH = OUTPUT_DIR / "grafico_vendas.png"

def carregar_dados(caminho):
    """Carrega o arquivo CSV e faz validação básica"""
    try:
        df = pd.read_csv(caminho)
        print(f"✅ Dados carregados: {len(df)} registros")
        return df
    except FileNotFoundError:
        print(f"❌ Arquivo não encontrado: {caminho}")
        return None
    except Exception as e:
        print(f"❌ Erro ao ler arquivo: {e}")
        return None

def calcular_estatisticas(df):
    """Calcula métricas importantes das vendas"""
    estatisticas = {
        'total_vendas': df['valor_venda'].sum(),
        'media_vendas': df['valor_venda'].mean(),
        'max_venda': df['valor_venda'].max(),
        'min_venda': df['valor_venda'].min(),
        'qtde_transacoes': len(df),
        'dias_acima_media': len(df[df['valor_venda'] > df['valor_venda'].mean()]),
        'categoria_mais_vendeu': df.groupby('categoria')['valor_venda'].sum().idxmax()
    }
    return estatisticas

def gerar_relatorio(estatisticas, output_path):
    """Gera arquivo texto com o relatório"""
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("="*50 + "\n")
        f.write("RELATÓRIO DE VENDAS\n")
        f.write(f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
        f.write("="*50 + "\n\n")
        
        f.write(f"💰 Total de vendas: R$ {estatisticas['total_vendas']:,.2f}\n")
        f.write(f"📊 Média por venda: R$ {estatisticas['media_vendas']:,.2f}\n")
        f.write(f"📈 Maior venda: R$ {estatisticas['max_venda']:,.2f}\n")
        f.write(f"📉 Menor venda: R$ {estatisticas['min_venda']:,.2f}\n")
        f.write(f"🔄 Número de transações: {estatisticas['qtde_transacoes']}\n")
        f.write(f"⭐ Dias acima da média: {estatisticas['dias_acima_media']}\n")
        f.write(f"🏆 Categoria que mais vendeu: {estatisticas['categoria_mais_vendeu']}\n")
    
    print(f"✅ Relatório salvo em: {output_path}")

def gerar_grafico(df, output_path):
    """Cria gráfico de barras com vendas por dia"""
    plt.figure(figsize=(12, 6))
    
    # Gráfico de barras
    plt.bar(df['data'], df['valor_venda'], color='skyblue', edgecolor='navy')
    
    # Linha da média
    media = df['valor_venda'].mean()
    plt.axhline(y=media, color='red', linestyle='--', label=f'Média: R$ {media:.2f}')
    
    # Personalização
    plt.title('Vendas por Dia - Janeiro 2024', fontsize=16, fontweight='bold')
    plt.xlabel('Data', fontsize=12)
    plt.ylabel('Valor da Venda (R$)', fontsize=12)
    plt.xticks(rotation=45)
    plt.legend()
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    
    # Salvar
    plt.savefig(output_path, dpi=100, bbox_inches='tight')
    plt.close()
    
    print(f"✅ Gráfico salvo em: {output_path}")

def main():
    """Função principal que orquestra o analisador"""
    print("\n🚀 Iniciando Analisador de Vendas...\n")
    
    # 1. Carregar dados
    df = carregar_dados(DATA_PATH)
    if df is None:
        return
    
    # 2. Calcular estatísticas
    estatisticas = calcular_estatisticas(df)
    
    # 3. Mostrar resumo no terminal
    print("\n📊 RESUMO RÁPIDO:")
    print(f"   Total: R$ {estatisticas['total_vendas']:,.2f}")
    print(f"   Média: R$ {estatisticas['media_vendas']:,.2f}")
    print(f"   Melhor categoria: {estatisticas['categoria_mais_vendeu']}")
    
    # 4. Gerar arquivos
    OUTPUT_DIR.mkdir(exist_ok=True)  # Garante que a pasta existe
    gerar_relatorio(estatisticas, RELATORIO_PATH)
    gerar_grafico(df, GRAFICO_PATH)
    
    print("\n✨ Análise concluída com sucesso!")

if __name__ == "__main__":
    main()