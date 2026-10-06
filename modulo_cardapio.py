import streamlit as st
from banco import supabase

def tela():
    st.title("Cardápio e Planejamento")
    st.write("Organizar o cardápio mensal oferecido pelo Estado de SP.")

    with st.form("form_cardapio"):
        dia = st.date_input("Dia da Refeição")
        refeicao = st.text_area("Descrição do Prato")
        submit = st.form_submit_button("Salvar Cardápio")

        if submit:
            st.success("Cardápio do dia salvo visualmente! (Integração Supabase em breve)")