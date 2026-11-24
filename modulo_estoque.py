import streamlit as st
import pandas as pd
from datetime import datetime
from banco import supabase

def tela():
    st.title("📦 Grupo 2 - Estoque")
    
    aba_cadastrar, aba_consultar, aba_gerenciar = st.tabs([
        "➕ Cadastrar / Somar", 
        "🔍 Consultar Estoque", 
        "✏️ Alterar / 🗑️ Excluir"
    ])

    # --- ABA 1: INCLUSÃO (CREATE / UPSERT POR ALIMENTO + LOTE) ---
    with aba_cadastrar:
        st.subheader("Entrada de Alimentos")
        with st.form("form_estoque", clear_on_submit=True):
            nome_alimento = st.text_input("Nome do Alimento")
            lote = st.text_input("Lote", placeholder="Ex: L2026-01")
            quantidade = st.number_input("Quantidade a Adicionar", min_value=0.0, step=0.5)
            unidade = st.selectbox("Unidade de Medida", ["Kg", "Litros", "Pacotes", "Unidades"])
            validade = st.date_input("Data de Validade")
            
            if st.form_submit_button("Salvar no Estoque"):
                if nome_alimento.strip() != "":
                    nome_padronizado = nome_alimento.strip().capitalize()
                    lote_padronizado = lote.strip().upper() if lote.strip() != "" else "SEM LOTE"
                    
                    try:
                        # Verifica se já existe o MESMO alimento e o MESMO lote
                        resposta = (
                            supabase.table("estoque")
                            .select("*")
                            .ilike("nome_alimento", nome_padronizado)
                            .ilike("lote", lote_padronizado)
                            .execute()
                        )
                        
                        if len(resposta.data) > 0:
                            item = resposta.data[0]
                            nova_qtd = float(item["quantidade"]) + float(quantidade)
                            supabase.table("estoque").update({
                                "quantidade": nova_qtd,
                                "validade": str(validade)
                            }).eq("id", item["id"]).execute()
                            st.success(f"🔄 Estoque atualizado! '{nome_padronizado}' (Lote: {lote_padronizado}) agora tem {nova_qtd} {unidade}.")
                        else:
                            dados = {
                                "nome_alimento": nome_padronizado,
                                "lote": lote_padronizado,
                                "quantidade": float(quantidade),
                                "unidade": unidade,
                                "validade": str(validade)
                            }
                            supabase.table("estoque").insert(dados).execute()
                            st.success(f"✅ '{nome_padronizado}' (Lote: {lote_padronizado}) cadastrado com sucesso!")
                    except Exception as e:
                        st.error(f"❌ Erro ao salvar: {e}")
                else:
                    st.warning("⚠️ Informe o nome do alimento.")

    # Busca atualizada para alimentar Consulta e Gerenciamento
    try:
        dados_estoque = supabase.table("estoque").select("*").order("nome_alimento").execute().data
    except Exception as e:
        st.error(f"❌ Erro ao carregar dados do estoque: {e}")
        dados_estoque = []

    # --- ABA 2: CONSULTA (READ) ---
    with aba_consultar:
        st.subheader("Itens Disponíveis no Estoque")
        if dados_estoque:
            termo_busca = st.text_input("🔎 Pesquisar por alimento ou lote:", placeholder="Ex: Arroz ou L2026")
            df = pd.DataFrame(dados_estoque)[["id", "nome_alimento", "lote", "quantidade", "unidade", "validade"]]
            df["lote"] = df["lote"].fillna("SEM LOTE")
            
            if termo_busca:
                filtro_nome = df["nome_alimento"].str.contains(termo_busca, case=False, na=False)
                filtro_lote = df["lote"].str.contains(termo_busca, case=False, na=False)
                df = df[filtro_nome | filtro_lote]
                
            df.columns = ["ID", "Alimento", "Lote", "Quantidade", "Unidade", "Validade"]
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("Nenhum alimento cadastrado no estoque.")

    # --- ABA 3: ALTERAÇÃO E EXCLUSÃO (UPDATE / DELETE) ---
    with aba_gerenciar:
        st.subheader("Alterar ou Excluir Item")
        if dados_estoque:
            opcoes = {
                f"#{item['id']} | {item['nome_alimento']} | Lote: {item.get('lote') or 'SEM LOTE'} ({item['quantidade']} {item['unidade']})": item
                for item in dados_estoque
            }
            escolha = st.selectbox("Selecione o alimento:", list(opcoes.keys()))
            item_atual = opcoes[escolha]
            id_sel = item_atual["id"]

            unidades = ["Kg", "Litros", "Pacotes", "Unidades"]
            idx_unidade = unidades.index(item_atual["unidade"]) if item_atual["unidade"] in unidades else 0
            lote_atual = item_atual.get("lote") or ""
            
            try:
                data_atual = datetime.strptime(item_atual["validade"], "%Y-%m-%d").date()
            except Exception:
                data_atual = datetime.now().date()

            col1, col2 = st.columns([2, 1])

            with col1:
                st.markdown("**Editar Dados**")
                novo_nome = st.text_input("Nome:", value=item_atual["nome_alimento"], key=f"est_nome_{id_sel}")
                novo_lote = st.text_input("Lote:", value=lote_atual, key=f"est_lote_{id_sel}")
                nova_qtd = st.number_input("Quantidade total:", min_value=0.0, step=0.5, value=float(item_atual["quantidade"]), key=f"est_qtd_{id_sel}")
                nova_unidade = st.selectbox("Unidade:", unidades, index=idx_unidade, key=f"est_uni_{id_sel}")
                nova_validade = st.date_input("Validade:", value=data_atual, key=f"est_val_{id_sel}")

                if st.button("✏️ Salvar Alterações", key=f"est_btn_upd_{id_sel}"):
                    if novo_nome.strip() != "":
                        lote_editado = novo_lote.strip().upper() if novo_lote.strip() != "" else "SEM LOTE"
                        try:
                            supabase.table("estoque").update({
                                "nome_alimento": novo_nome.strip().capitalize(),
                                "lote": lote_editado,
                                "quantidade": float(nova_qtd),
                                "unidade": nova_unidade,
                                "validade": str(nova_validade)
                            }).eq("id", id_sel).execute()
                            st.success("✅ Registro atualizado!")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Erro ao atualizar: {e}")
                    else:
                        st.warning("⚠️ O nome não pode ficar vazio.")

            with col2:
                st.markdown("**Zona de Exclusão**")
                st.write("Remove o item definitivamente do banco de dados.")
                if st.button("🗑️ Excluir Item", type="primary", key=f"est_btn_del_{id_sel}"):
                    try:
                        supabase.table("estoque").delete().eq("id", id_sel).execute()
                        st.warning("⚠️ Alimento excluído!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Erro ao excluir: {e}")
        else:
            st.info("Não há itens cadastrados para alterar ou excluir.")