import streamlit as st
from banco import supabase

def tela():
    st.title("Estoque e Alimentos")
    st.write("Controlar alimentos, entradas e saídas.")

    with st.form("form_estoque"):
        nome = st.text_input("Nome do Alimento")
        lote = st.text_input("Lote")
        validade = st.date_input("Data de Validade")
        quantidade = st.number_input("Quantidade", min_value=0.0)
        unidade = st.selectbox("Unidade de Medida", ["kg", "litros", "unidades", "pacotes"])
        tipo = st.radio("Tipo de Recebimento", ["Semestral (Não perecível)", "Semanal (Perecível)"])
        submit = st.form_submit_button("Registrar Alimento")

        if submit:
            st.success(f"{nome} adicionado visualmente! (Integração Supabase em breve)")