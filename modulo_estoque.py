import streamlit as st
from banco import supabase

def tela():
    st.title("📦 Grupo 2 - Estoque")
    st.subheader("Entrada de Alimentos")
    
    with st.form("form_estoque"):
        nome_alimento = st.text_input("Nome do Alimento")
        quantidade = st.number_input("Quantidade", min_value=0.0, step=0.5)
        unidade = st.selectbox("Unidade de Medida", ["Kg", "Litros", "Pacotes", "Unidades"])
        validade = st.date_input("Data de Validade")
        
        if st.form_submit_button("Salvar no Banco de Dados"):
            if nome_alimento != "":
                # Os nomes à esquerda DEVEM ser iguais às colunas no Supabase
                dados = {
                    "nome_alimento": nome_alimento, 
                    "quantidade": float(quantidade), 
                    "unidade": unidade, 
                    "validade": str(validade)
                }
                try:
                    supabase.table("estoque").insert(dados).execute()
                    st.success(f"✅ Alimento '{nome_alimento}' salvo na nuvem!")
                except Exception as e:
                    st.error(f"❌ Erro ao salvar: {e}")
            else:
                st.warning("⚠️ Por favor, informe o nome do alimento.")