import streamlit as st
from banco import supabase

def tela():
    st.title("Distribuição e Atendimento")
    st.write("Registrar e acompanhar a distribuição das refeições.")

    with st.form("form_distribuicao"):
        data = st.date_input("Data da Distribuição")
        qtd_servida = st.number_input("Total de Refeições Servidas", min_value=0, step=1)
        submit = st.form_submit_button("Registrar Distribuição")

        if submit:
            st.success(f"{qtd_servida} refeições registradas visualmente! (Integração Supabase em breve)")