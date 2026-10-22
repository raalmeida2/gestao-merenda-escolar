import streamlit as st
from banco import supabase

def tela():
    st.title("🥣 Grupo 4 - Distribuição")
    st.subheader("Registo de Refeições Servidas")
    
    with st.form("form_distribuicao"):
        data = st.date_input("Data da Distribuição")
        qtd = st.number_input("Quantidade de Alunos Servidos", min_value=0, step=1)
        
        if st.form_submit_button("Salvar no Banco de Dados"):
            if qtd > 0:
                # Os nomes à esquerda DEVEM ser iguais às colunas no Supabase
                dados = {
                    "data_distribuicao": str(data), 
                    "quantidade_servida": int(qtd)
                }
                try:
                    supabase.table("distribuicao").insert(dados).execute()
                    st.success("✅ Registo gravado na nuvem com sucesso!")
                except Exception as e:
                    st.error(f"❌ Erro ao salvar: {e}")
            else:
                st.warning("⚠️ A quantidade deve ser maior que zero.")