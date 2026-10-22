import streamlit as st
import modulo_usuarios
import modulo_estoque
import modulo_cardapio
import modulo_distribuicao
import modulo_relatorios

st.set_page_config(page_title="Gestão da Merenda Escolar", layout="wide")

# 1. Cria as variáveis na memória se não existirem
if "autenticado" not in st.session_state:
    st.session_state["autenticado"] = False
if "perfil" not in st.session_state:
    st.session_state["perfil"] = None

# 2. Mostra tela de login se não estiver logado
if not st.session_state["autenticado"]:
    modulo_usuarios.tela()

# 3. Mostra o sistema se estiver logado
else:
    st.sidebar.title("Menu da Merenda")
    
    # Exibe quem está logado e o botão de sair
    st.sidebar.success(f"Perfil: {st.session_state['perfil']}")
    if st.sidebar.button("Sair (Logout)"):
        st.session_state["autenticado"] = False
        st.session_state["perfil"] = None
        st.rerun()
        
    st.sidebar.divider()
    
    # MONTANDO O MENU DINÂMICO
    # Por padrão, todos veem estas 3 opções:
    opcoes_menu = ["📦 Estoque", "🍽️ Cardápio", "🥣 Distribuição"]
    
    # Se o perfil for Administrador, adicionamos os Relatórios na lista!
    if st.session_state["perfil"] == "Administrador":
        opcoes_menu.append("📊 Relatórios")
    
    # Desenha o menu na tela baseado na lista montada acima
    opcao = st.sidebar.radio("Escolha o módulo:", opcoes_menu)

    # Navegação
    if opcao == "📦 Estoque":
        modulo_estoque.tela()
    elif opcao == "🍽️ Cardápio":
        modulo_cardapio.tela()
    elif opcao == "🥣 Distribuição":
        modulo_distribuicao.tela()
    elif opcao == "📊 Relatórios":
        modulo_relatorios.tela()