import streamlit as st

def tela():
    st.title("🍽️ Grupo 3 - Cardápio")
    st.subheader("Planejamento Diário das Refeições")
    
    # 1. Cria uma lista na memória para o cardápio
    if "lista_cardapio" not in st.session_state:
        st.session_state["lista_cardapio"] = []
    
    with st.form("form_cardapio"):
        dia = st.date_input("Data da Refeição")
        refeicao = st.text_input("Descrição do Prato (Ex: Macarronada com Carne Moída)")
        
        salvar = st.form_submit_button("Salvar Cardápio")
        
        if salvar:
            if refeicao != "":
                # Salva o prato do dia na lista provisória
                st.session_state["lista_cardapio"].append({
                    "Data": dia.strftime("%d/%m/%Y"),
                    "Prato Programado": refeicao
                })
                st.success(f"✅ Cardápio do dia {dia.strftime('%d/%m/%Y')} registrado!")
            else:
                st.warning("⚠️ Por favor, descreva o prato do dia.")

    # 2. Exibe a tabela do cardápio logo abaixo
    st.divider()
    st.subheader("Cardápio Programado da Semana")
    
    if len(st.session_state["lista_cardapio"]) > 0:
        st.table(st.session_state["lista_cardapio"])
    else:
        st.info("Nenhum cardápio planejado ainda.")