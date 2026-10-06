import streamlit as st
from banco import supabase

def tela():
    st.title("Relatórios e Painel")
    st.write("Transformar os dados em informações para a Gestão.")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total de Alimentos (Estoque)", "0")
    with col2:
        st.metric("Refeições Servidas (Mês)", "0")

    st.info("Os gráficos e indicadores alimentados pelo Supabase aparecerão aqui nas próximas etapas.")