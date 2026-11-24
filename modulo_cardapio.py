import streamlit as st
import pandas as pd
from datetime import datetime
from banco import supabase

TIPOS_REFEICAO = ["Café da Manhã", "Almoço", "Café da Tarde", "Jantar"]

def tela():
    st.title("🍽️ Grupo 3 - Cardápio")

    aba_cadastrar, aba_consultar, aba_gerenciar = st.tabs([
        "➕ Cadastrar Cardápio",
        "🔍 Consultar Cardápio",
        "✏️ Alterar / 🗑️ Excluir"
    ])

    # --- ABA 1: INCLUSÃO (CREATE) ---
    with aba_cadastrar:
        st.subheader("Planejar Refeição")
        with st.form("form_cardapio", clear_on_submit=True):
            col_data, col_tipo = st.columns(2)
            with col_data:
                data_refeicao = st.date_input("Data da Refeição")
            with col_tipo:
                tipo_refeicao = st.selectbox("Período da Refeição", TIPOS_REFEICAO)

            titulo = st.text_input("Título", placeholder="Ex: Prato Principal ou Lanche Natural")
            descricao_prato = st.text_area("Descrição", placeholder="Ex: Arroz, feijão, frango grelhado, salada e fruta")

            if st.form_submit_button("Salvar no Cardápio"):
                if titulo.strip() != "" and descricao_prato.strip() != "":
                    try:
                        dados = {
                            "data_refeicao": str(data_refeicao),
                            "tipo_refeicao": tipo_refeicao,
                            "titulo": titulo.strip(),
                            "descricao_prato": descricao_prato.strip()
                        }
                        supabase.table("cardapio").insert(dados).execute()
                        st.success(f"✅ Cardápio de **{tipo_refeicao}** salvo com sucesso!")
                    except Exception as e:
                        st.error(f"❌ Erro ao salvar: {e}")
                else:
                    st.warning("⚠️ Preencha o título e a descrição do cardápio.")

    # Busca atualizada
    try:
        dados_cardapio = supabase.table("cardapio").select("*").order("data_refeicao", desc=True).execute().data or []
    except Exception as e:
        st.error(f"❌ Erro ao carregar cardápio: {e}")
        dados_cardapio = []

    # --- ABA 2: CONSULTA (READ) ---
    with aba_consultar:
        st.subheader("Cardápios Planejados")
        if dados_cardapio:
            col_f1, col_f2 = st.columns([1, 2])
            with col_f1:
                filtro_tipo = st.selectbox("Filtrar por período:", ["Todos"] + TIPOS_REFEICAO, key="card_filtro_tipo")
            with col_f2:
                termo_busca = st.text_input("🔎 Pesquisar por título, descrição ou data:", placeholder="Ex: Frango ou 2026-11")

            df = pd.DataFrame(dados_cardapio)
            for col in ["tipo_refeicao", "titulo", "descricao_prato"]:
                if col not in df.columns:
                    df[col] = "-"
                df[col] = df[col].fillna("-")

            if filtro_tipo != "Todos":
                df = df[df["tipo_refeicao"] == filtro_tipo]

            if termo_busca:
                filtro_titulo = df["titulo"].str.contains(termo_busca, case=False, na=False)
                filtro_desc = df["descricao_prato"].str.contains(termo_busca, case=False, na=False)
                filtro_data = df["data_refeicao"].str.contains(termo_busca, case=False, na=False)
                df = df[filtro_titulo | filtro_desc | filtro_data]

            tabela = df[["id", "data_refeicao", "tipo_refeicao", "titulo", "descricao_prato"]].copy()
            tabela.columns = ["ID", "Data", "Período", "Título", "Descrição"]
            st.dataframe(tabela, use_container_width=True, hide_index=True)
        else:
            st.info("Nenhum cardápio planejado até o momento.")

    # --- ABA 3: ALTERAÇÃO E EXCLUSÃO (UPDATE / DELETE) ---
    with aba_gerenciar:
        st.subheader("Alterar ou Excluir Cardápio")
        if dados_cardapio:
            opcoes = {
                f"#{item['id']} | {item['data_refeicao']} | {item.get('tipo_refeicao') or 'Sem período'} - {item.get('titulo') or 'Sem título'}": item
                for item in dados_cardapio
            }
            escolha = st.selectbox("Selecione o registro:", list(opcoes.keys()))
            item_atual = opcoes[escolha]
            id_sel = item_atual["id"]

            tipo_atual = item_atual.get("tipo_refeicao")
            idx_tipo = TIPOS_REFEICAO.index(tipo_atual) if tipo_atual in TIPOS_REFEICAO else 0
            titulo_atual = item_atual.get("titulo") or ""
            desc_atual = item_atual.get("descricao_prato") or ""

            try:
                data_atual = datetime.strptime(item_atual["data_refeicao"], "%Y-%m-%d").date()
            except Exception:
                data_atual = datetime.now().date()

            col1, col2 = st.columns([2, 1])

            with col1:
                st.markdown("**Editar Planejamento**")
                nova_data = st.date_input("Nova data:", value=data_atual, key=f"card_data_{id_sel}")
                novo_tipo = st.selectbox("Período da refeição:", TIPOS_REFEICAO, index=idx_tipo, key=f"card_tipo_{id_sel}")
                novo_titulo = st.text_input("Novo título:", value=titulo_atual, key=f"card_tit_{id_sel}")
                nova_desc = st.text_area("Nova descrição:", value=desc_atual, key=f"card_desc_{id_sel}")

                if st.button("✏️ Salvar Alterações", key=f"card_btn_upd_{id_sel}"):
                    if novo_titulo.strip() != "" and nova_desc.strip() != "":
                        try:
                            supabase.table("cardapio").update({
                                "data_refeicao": str(nova_data),
                                "tipo_refeicao": novo_tipo,
                                "titulo": novo_titulo.strip(),
                                "descricao_prato": nova_desc.strip()
                            }).eq("id", id_sel).execute()
                            st.success("✅ Cardápio atualizado!")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Erro ao atualizar: {e}")
                    else:
                        st.warning("⚠️ O título e a descrição não podem ficar vazios.")

            with col2:
                st.markdown("**Zona de Exclusão**")
                st.write("Remove este cardápio permanentemente.")
                if st.button("🗑️ Excluir Cardápio", type="primary", key=f"card_btn_del_{id_sel}"):
                    try:
                        supabase.table("cardapio").delete().eq("id", id_sel).execute()
                        st.warning("⚠️ Cardápio excluído!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Erro ao excluir: {e}")
        else:
            st.info("Não há cardápios para alterar ou excluir.")