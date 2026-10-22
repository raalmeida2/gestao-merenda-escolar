import streamlit as st
from banco import supabase

def tela():
    st.title("🍽️ Grupo 3 - Cardápio")
    st.subheader("Planejamento Diário das Refeições")
    
    with st.form("form_cardapio"):
        dia = st.date_input("Data da Refeição")
        refeicao = st.text_input("Descrição do Prato")
        
        if st.form_submit_button("Salvar no Banco de Dados"):
            if refeicao != "":
                # Os nomes à esquerda DEVEM ser iguais às colunas no Supabase
                dados = {
                    "data_refeicao": str(dia), 
                    "descricao_prato": refeicao
                }
                try:
                    supabase.table("cardapio").insert(dados).execute()
                    st.success(f"✅ Cardápio do dia {dia.strftime('%d/%m/%Y')} gravado na nuvem!")
                except Exception as e:
                    st.error(f"❌ Erro ao salvar: {e}")
            else:
                st.warning("⚠️ Por favor, descreva o prato do dia.")
