import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from banco import supabase

def tela():
    st.title("📊 Grupo 5 - Relatórios")
    st.subheader("Painel de Indicadores em Tempo Real")
    
    try:
        # 1. Busca os dados no Supabase
        resposta_estoque = supabase.table("estoque").select("*").order("nome_alimento").execute()
        resposta_cardapio = supabase.table("cardapio").select("*").order("data_refeicao", desc=True).execute()
        resposta_distribuicao = supabase.table("distribuicao").select("*").order("data_distribuicao", desc=True).execute()
        
        dados_estoque = resposta_estoque.data or []
        dados_cardapio = resposta_cardapio.data or []
        dados_distribuicao = resposta_distribuicao.data or []

        total_refeicoes = sum(int(item.get("quantidade_servida") or 0) for item in dados_distribuicao)

        # 2. Cartões de resumo (KPIs)
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Itens no Estoque", len(dados_estoque))
        with col2:
            st.metric("Cardápios Planejados", len(dados_cardapio))
        with col3:
            st.metric("Registros de Distribuição", len(dados_distribuicao))
        with col4:
            st.metric("Refeições Servidas", total_refeicoes)
            
        st.divider()
        
        # 3. Motor de Alertas (com identificação do Lote)
        if dados_estoque:
            st.subheader("⚠️ Alertas do Sistema")
            
            hoje = datetime.now().date()
            limite_dias = hoje + timedelta(days=7)
            alertas_exibidos = False
            
            for alimento in dados_estoque:
                nome = alimento["nome_alimento"]
                lote = alimento.get("lote") or "SEM LOTE"
                qtd = float(alimento["quantidade"])
                unidade = alimento["unidade"]
                validade_str = alimento.get("validade")
                
                # Regra 1: Alerta de Estoque Baixo
                if qtd <= 5.0:
                    st.warning(f"📉 **Estoque Baixo:** Restam apenas {qtd} {unidade} de **{nome}** (Lote: `{lote}`).")
                    alertas_exibidos = True
                    
                # Regra 2: Alerta de Validade
                if validade_str:
                    try:
                        validade_data = datetime.strptime(validade_str, "%Y-%m-%d").date()
                        
                        if validade_data < hoje:
                            st.error(f"❌ **PRODUTO VENCIDO:** **{nome}** (Lote: `{lote}`) venceu em {validade_data.strftime('%d/%m/%Y')}!")
                            alertas_exibidos = True
                        elif validade_data <= limite_dias:
                            st.warning(f"⏳ **Vencimento Próximo:** **{nome}** (Lote: `{lote}`) vence em {validade_data.strftime('%d/%m/%Y')}.")
                            alertas_exibidos = True
                    except Exception:
                        pass
            
            if not alertas_exibidos:
                st.success("✅ Tudo tranquilo! Estoque abundante e validades em dia.")
                
            st.divider()
        
        # 4. Relatórios detalhados em abas
        st.subheader("📋 Relatórios Detalhados")
        aba_est, aba_card, aba_dist = st.tabs(["📦 Estoque", "🍽️ Cardápio", "🥣 Distribuição"])
        
        # --- ABA ESTOQUE ---
        with aba_est:
            if dados_estoque:
                df_estoque = pd.DataFrame(dados_estoque)
                if "lote" not in df_estoque.columns:
                    df_estoque["lote"] = "SEM LOTE"
                df_estoque["lote"] = df_estoque["lote"].fillna("SEM LOTE")
                
                tabela_estoque = df_estoque[["nome_alimento", "lote", "quantidade", "unidade", "validade"]].copy()
                tabela_estoque.columns = ["Nome do Alimento", "Lote", "Quantidade", "Unidade", "Data de Validade"]
                st.dataframe(tabela_estoque, use_container_width=True, hide_index=True)
            else:
                st.info("O estoque está vazio no momento. Peça ao Grupo 2 para cadastrar alimentos.")
                
        # --- ABA CARDÁPIO ---
        with aba_card:
            if dados_cardapio:
                df_cardapio = pd.DataFrame(dados_cardapio)
                for col in ["tipo_refeicao", "titulo", "descricao_prato"]:
                    if col not in df_cardapio.columns:
                        df_cardapio[col] = "-"
                    df_cardapio[col] = df_cardapio[col].fillna("-")
                
                tabela_cardapio = df_cardapio[["data_refeicao", "tipo_refeicao", "titulo", "descricao_prato"]].copy()
                tabela_cardapio.columns = ["Data", "Período", "Título", "Descrição"]
                st.dataframe(tabela_cardapio, use_container_width=True, hide_index=True)
            else:
                st.info("Nenhum cardápio cadastrado até o momento.")
                
        # --- ABA DISTRIBUIÇÃO ---
        with aba_dist:
            if dados_distribuicao:
                df_dist = pd.DataFrame(dados_distribuicao)
                for col in ["tipo_refeicao", "prato_servido"]:
                    if col not in df_dist.columns:
                        df_dist[col] = "Não informado"
                    df_dist[col] = df_dist[col].fillna("Não informado")

                # Resumo agrupado por período da refeição
                st.markdown("**Total de Refeições por Período**")
                resumo_periodo = (
                    df_dist.groupby("tipo_refeicao", as_index=False)["quantidade_servida"]
                    .sum()
                    .rename(columns={"tipo_refeicao": "Período", "quantidade_servida": "Total Servido"})
                )
                st.dataframe(resumo_periodo, use_container_width=True, hide_index=True)

                st.markdown("**Histórico Detalhado**")
                tabela_dist = df_dist[["data_distribuicao", "tipo_refeicao", "prato_servido", "quantidade_servida"]].copy()
                tabela_dist.columns = ["Data", "Período", "Cardápio Servido", "Refeições Servidas"]
                st.dataframe(tabela_dist, use_container_width=True, hide_index=True)
            else:
                st.info("Nenhum registro de distribuição encontrado.")
            
    except Exception as e:
        st.error(f"❌ Erro ao buscar os dados: {e}")