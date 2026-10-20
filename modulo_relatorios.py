import streamlit as st

def tela():
    st.title("📊 Grupo 5 - Relatórios")
    st.subheader("Painel de Indicadores (Dashboard)")
    
    st.info("Este módulo é exclusivo para o perfil de Gestão.")
    
    # Criando 3 colunas para os cartões de indicadores (Métricas)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(label="Refeições Servidas no Mês", value="1.420", delta="12% acima da meta")
        
    with col2:
        st.metric(label="Itens Críticos no Estoque", value="3", delta="-2 (Atenção)", delta_color="inverse")
        
    with col3:
        st.metric(label="Usuários Ativos", value="2", delta="Ok", delta_color="off")