import streamlit as st

def tela():
    st.title("🥣 Grupo 4 - Distribuição")
    st.subheader("Registro de Refeições Servidas")
    
    with st.form("form_distribuicao"):
        data_distribuicao = st.date_input("Data da Distribuição")
        qtd_servida = st.number_input("Quantidade de Alunos Servidos", min_value=0, step=1)
        
        salvar = st.form_submit_button("Registrar Distribuição")
        
        if salvar:
            if qtd_servida > 0:
                st.success(f"✅ Registro de {qtd_servida} refeições salvo visualmente!")
            else:
                st.warning("⚠️ A quantidade de alunos servidos deve ser maior que zero.")