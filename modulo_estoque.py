import streamlit as st

def tela():
    st.title("Grupo 2 - Estoque")
    st.subheader("Entrada de Alimentos")
    
    # 1. Cria uma lista na memória para guardar os itens do estoque provisoriamente
    if "lista_estoque" not in st.session_state:
        st.session_state["lista_estoque"] = []
    
    with st.form("form_estoque"):
        nome_alimento = st.text_input("Nome do Alimento (ex: Arroz, Feijão, Óleo)")
        quantidade = st.number_input("Quantidade", min_value=0.0, step=0.5)
        unidade = st.selectbox("Unidade de Medida", ["Kg", "Litros", "Pacotes", "Unidades"])
        validade = st.date_input("Data de Validade")
        
        salvar = st.form_submit_button("Salvar no Estoque")
        
        if salvar:
            if nome_alimento != "":
                # Adiciona o que foi digitado na lista da memória
                st.session_state["lista_estoque"].append({
                    "Alimento": nome_alimento,
                    "Qtd": quantidade,
                    "Medida": unidade,
                    "Validade": validade.strftime("%d/%m/%Y")
                })
                st.success(f"Alimento '{nome_alimento}' adicionado à lista!")
            else:
                st.warning("Por favor, informe o nome do alimento.")

    # 2. Mostra a tabela de produtos logo abaixo do formulário
    st.divider()
    st.subheader("Itens Atuais no Estoque")
    
    # Verifica se a lista tem algo salvo. Se sim, mostra a tabela; se não, avisa que está vazia.
    if len(st.session_state["lista_estoque"]) > 0:
        st.table(st.session_state["lista_estoque"])
    else:
        st.info("Nenhum alimento registrado no momento.")