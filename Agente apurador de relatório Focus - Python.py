from bcb import Expectativas 
import pandas as pd
from datetime import datetime, timedelta
import os
    
def buscar_ultimo_focus(indicadores_alvo):
    print(f"--- Coletando último relatório disponível (Hoje: {datetime.now().strftime('%d/%m/%Y')}) ---")
    
    try:
        exp = Expectativas()
        ep = exp.get_endpoint('ExpectativasMercadoAnuais')
        
        # Buscamos uma janela de 10 dias para garantir que pegaremos o último relatório
        # mesmo se houver feriado na segunda-feira.
        data_inicio = (datetime.now() - timedelta(days=10)).strftime('%Y-%m-%d')
        
        df = (
            ep.query()
            .filter(ep.Data >= data_inicio)
            .select(ep.Indicador, ep.Data, ep.DataReferencia, ep.Mediana)
            .collect()
        )
        
        if df.empty:
            print("Nenhum dado encontrado no período recente.")
            return None
            
        # 1. Filtrar pelos seus indicadores
        df_filtrado = df[df['Indicador'].isin(indicadores_alvo)].copy()
        
        # 2. Pegar apenas a data mais recente que existe na base para cada indicador
        # Isso garante que você veja o último Focus publicado.
        ultima_data = df_filtrado['Data'].max()
        df_ultimo = df_filtrado[df_filtrado['Data'] == ultima_data]
        
        # 3. Formatação para facilitar a leitura na Newsletter
        df_ultimo = df_ultimo.sort_values('Indicador')
        
        print(f"Dados referentes ao relatório de: {pd.to_datetime(ultima_data).strftime('%d/%m/%Y')}")
        return df_ultimo
        
    except Exception as e:
        print(f"Erro na conexão com o Banco Central: {e}")
        return None

# --- EXECUÇÃO MANUAL ---
# Liste aqui os indicadores que você quer para a Newsletter
meus_indicadores = ['IPCA', 'Selic', 'PIB Total', 'Câmbio']

resultado = buscar_ultimo_focus(meus_indicadores)

if resultado is not None:
    # Exibe no console
    print("\nRESULTADOS:")
    print(resultado)
    
    # Salva com a data do dia para você ter um histórico
    data_hoje = datetime.now().strftime('%Y-%m-%d')
    
    # Cria o arquivo Excel (.xlsx) usando o pandas
    nome_arquivo = f"*****caminho do arquivo ****"
    resultado.to_excel(nome_arquivo, index=False, engine='openpyxl')
    
    print(f"\nArquivo '{nome_arquivo}' gerado com sucesso!")


os.startfile("*********")