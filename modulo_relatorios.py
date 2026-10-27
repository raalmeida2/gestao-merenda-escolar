import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from banco import supabase

def tela():
    st.title("📊 Grupo 5 - Relatórios")
    st.subheader("Painel de Indicadores em Tempo Real")
    
    try:
        # 1. Busca os dados no Supabase
        resposta_estoque = supabase.table("estoque").select("*").execute()
        resposta_cardapio = supabase.table("cardapio").select("*").execute()
        resposta_distribuicao = supabase.table("distribuicao").select("*").execute()
        
        # 2. Exibe os cartões de resumo
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Itens Cadastrados", len(resposta_estoque.data))
        with col2:
            st.metric("Dias Planejados", len(resposta_cardapio.data))
        with col3:
            st.metric("Registros de Distribuição", len(resposta_distribuicao.data))
            
        st.divider() # Linha divisória para separar as seções
        
        # 3. Processamento Inteligente do Estoque
        if resposta_estoque.data:
            
            st.subheader("⚠️ Alertas do Sistema")
            
            hoje = datetime.now().date()
            limite_dias = hoje + timedelta(days=7) # Regra: Alerta para 7 dias
            alertas_exibidos = False # Variável para controlar se houve algum alerta
            
            # --- MOTOR DE REGRAS (Alertas) ---
            for alimento in resposta_estoque.data:
                nome = alimento['nome_alimento']
                qtd = float(alimento['quantidade'])
                unidade = alimento['unidade']
                validade_str = alimento['validade']
                
                # Regra 1: Alerta de Estoque Baixo
                if qtd <= 5.0:
                    st.warning(f"📉 **Estoque Baixo:** Restam apenas {qtd} {unidade} de {nome}.")
                    alertas_exibidos = True
                    
                # Regra 2: Alerta de Validade
                if validade_str:
                    try:
                        # Converte a data de texto (Y-M-D) para data real do Python
                        validade_data = datetime.strptime(validade_str, '%Y-%m-%d').date()
                        
                        if validade_data < hoje:
                            st.error(f"❌ **PRODUTO VENCIDO:** {nome} venceu em {validade_data.strftime('%d/%m/%Y')}!")
                            alertas_exibidos = True
                        elif validade_data <= limite_dias:
                            st.warning(f"⏳ **Vencimento Próximo:** {nome} vence em {validade_data.strftime('%d/%m/%Y')}.")
                            alertas_exibidos = True
                    except Exception:
                        pass # Ignora se a data tiver vindo vazia ou formatada errada
            
            # Se passou pelo teste todo e não teve problemas:
            if not alertas_exibidos:
                st.success("✅ Tudo tranquilo! Estoque abundante e validades em dia.")
                
            st.divider()
            
            # --- TABELA INTERATIVA DE ESTOQUE ---
            st.subheader("📋 Detalhamento do Estoque")
            
            # Converte os dados do Supabase para um DataFrame (Tabela Pandas)
            df_estoque = pd.DataFrame(resposta_estoque.data)
            
            # Filtra apenas as colunas que queremos mostrar para o diretor
            tabela_visual = df_estoque[['nome_alimento', 'quantidade', 'unidade', 'validade']]
            
            # Renomeia as colunas para ficar elegante em português
            tabela_visual.columns = ['Nome do Alimento', 'Quantidade', 'Unidade', 'Data de Validade']
            
            # Exibe a tabela interativa na tela (escondendo a coluna de índice numérico)
            st.dataframe(tabela_visual, use_container_width=True, hide_index=True)
            
        else:
            st.info("O estoque está vazio no momento. Peça ao Grupo 2 para cadastrar alimentos.")
            
    except Exception as e:
        st.error(f"❌ Erro ao buscar os dados: {e}")