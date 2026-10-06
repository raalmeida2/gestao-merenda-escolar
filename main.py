import streamlit as st
import modulo_usuarios
import modulo_estoque
import modulo_cardapio
import modulo_distribuicao
import modulo_relatorios

st.set_page_config(page_title="Gestão de Merenda Escolar", layout="wide")

st.sidebar.title("Navegação")
menu = st.sidebar.radio("Selecione o Módulo:", [
    "1. Cadastro e Usuários (G1)",
    "2. Estoque e Alimentos (G2)",
    "3. Cardápio e Planejamento (G3)",
    "4. Distribuição (G4)",
    "5. Relatórios e Painel (G5)"
])

if menu == "1. Cadastro e Usuários (G1)":
    modulo_usuarios.tela()
elif menu == "2. Estoque e Alimentos (G2)":
    modulo_estoque.tela()
elif menu == "3. Cardápio e Planejamento (G3)":
    modulo_cardapio.tela()
elif menu == "4. Distribuição (G4)":
    modulo_distribuicao.tela()
elif menu == "5. Relatórios e Painel (G5)":
    modulo_relatorios.tela()