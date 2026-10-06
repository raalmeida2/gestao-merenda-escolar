import streamlit as st
from banco import supabase

def tela():
    st.title("Cadastro e Usuários")
    st.write("Organizar cadastros básicos e perfis de acesso.")

    with st.form("form_usuario"):
        usuario = st.text_input("Nome de Usuário")
        senha = st.text_input("Senha", type="password")
        perfil = st.selectbox("Perfil", ["Administrador", "Cozinha"])
        submit = st.form_submit_button("Salvar Usuário")

        if submit:
            st.success(f"Usuário {usuario} registrado na interface! (Integração Supabase em breve)")