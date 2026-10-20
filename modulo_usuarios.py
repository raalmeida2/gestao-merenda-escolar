import streamlit as st

def tela():
    # AQUI ESTÁ A MUDANÇA DO TÍTULO!
    st.title("Gestão da Merenda Escolar")
    st.write("Bem-vindo(a)! Faça o login para acessar os módulos do sistema.")
    
    aba_login, aba_cadastro = st.tabs(["🔐 Login", "📝 Novo Cadastro"])
    
    with aba_login:
        st.subheader("Acesso ao Sistema")
        
        with st.form("form_login"):
            usuario_login = st.text_input("Usuário (cozinha ou gestao)")
            senha_login = st.text_input("Senha", type="password")
            
            btn_entrar = st.form_submit_button("Entrar")
            
            if btn_entrar:
                # 1. Verifica login da COZINHA
                if usuario_login.lower() == "cozinha" and senha_login == "123456":
                    st.session_state["autenticado"] = True
                    st.session_state["perfil"] = "Cozinha"
                    st.rerun()
                    
                # 2. Verifica login da GESTÃO
                elif usuario_login.lower() == "gestao" and senha_login == "Cerqueira@2026":
                    st.session_state["autenticado"] = True
                    st.session_state["perfil"] = "Administrador"
                    st.rerun()
                    
                # 3. Se errar tudo
                else:
                    st.error("Usuário ou senha incorretos. Tente novamente.")
                    
    with aba_cadastro:
        st.subheader("Cadastrar Novo Usuário")
        st.info("O cadastro de novos usuários está desativado temporariamente. Utilize os usuários padrão para testar o sistema.")