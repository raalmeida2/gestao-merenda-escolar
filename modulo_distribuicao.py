import streamlit as st
import pandas as pd
from datetime import datetime
from banco import supabase

TIPOS_REFEICAO = ["Café da Manhã", "Almoço", "Café da Tarde", "Jantar"]

def formatar_cardapio(item):
    periodo = item.get("tipo_refeicao") or "Sem período"
    titulo = item.get("titulo") or "Sem título"
    desc = item.get("descricao_prato") or ""
    return f"{item['data_refeicao']} | {periodo} | {titulo} — {desc}"

def tela():
    st.title("🥣 Grupo 4 - Distribuição")

    aba_cadastrar, aba_consultar, aba_gerenciar = st.tabs([
        "➕ Registrar Distribuição",
        "🔍 Consultar Histórico",
        "✏️ Alterar / 🗑️ Excluir"
    ])

    # Carrega os cardápios cadastrados no Grupo 3
    try:
        dados_cardapio = supabase.table("cardapio").select("*").order("data_refeicao", desc=True).execute().data or []
    except Exception as e:
        st.error(f"❌ Erro ao carregar cardápios: {e}")
        dados_cardapio = []

    # --- ABA 1: INCLUSÃO (CREATE VINCULADO AO CARDÁPIO) ---
    with aba_cadastrar:
        st.subheader("Registrar Refeições Servidas")

        if dados_cardapio:
            filtro_periodo = st.selectbox(
                "Filtrar cardápios por período:",
                ["Todos"] + TIPOS_REFEICAO,
                key="dist_cad_filtro"
            )

            if filtro_periodo == "Todos":
                cardapios_disponiveis = dados_cardapio
            else:
                cardapios_disponiveis = [
                    c for c in dados_cardapio if c.get("tipo_refeicao") == filtro_periodo
                ]

            if cardapios_disponiveis:
                opcoes_cardapio = {formatar_cardapio(c): c for c in cardapios_disponiveis}
                escolha_card = st.selectbox(
                    "Selecione o cardápio servido:",
                    list(opcoes_cardapio.keys()),
                    key="dist_cad_select_card"
                )
                card_sel = opcoes_cardapio[escolha_card]
                id_card = card_sel["id"]

                # Pré-preenche data e período com base no cardápio selecionado
                try:
                    data_padrao = datetime.strptime(card_sel["data_refeicao"], "%Y-%m-%d").date()
                except Exception:
                    data_padrao = datetime.now().date()

                periodo_card = card_sel.get("tipo_refeicao")
                idx_periodo = TIPOS_REFEICAO.index(periodo_card) if periodo_card in TIPOS_REFEICAO else 0

                col1, col2, col3 = st.columns(3)
                with col1:
                    data_distribuicao = st.date_input(
                        "Data da Distribuição",
                        value=data_padrao,
                        key=f"dist_cad_data_{id_card}"
                    )
                with col2:
                    tipo_refeicao = st.selectbox(
                        "Período da Refeição",
                        TIPOS_REFEICAO,
                        index=idx_periodo,
                        key=f"dist_cad_tipo_{id_card}"
                    )
                with col3:
                    quantidade_servida = st.number_input(
                        "Quantidade Servida",
                        min_value=1,
                        step=1,
                        value=1,
                        key=f"dist_cad_qtd_{id_card}"
                    )

                if st.button("💾 Salvar Registro", key="dist_btn_salvar"):
                    titulo_card = card_sel.get("titulo") or "Sem título"
                    desc_card = card_sel.get("descricao_prato") or ""
                    prato_texto = f"{titulo_card} - {desc_card}"

                    try:
                        dados = {
                            "data_distribuicao": str(data_distribuicao),
                            "tipo_refeicao": tipo_refeicao,
                            "cardapio_id": id_card,
                            "prato_servido": prato_texto,
                            "quantidade_servida": int(quantidade_servida)
                        }
                        supabase.table("distribuicao").insert(dados).execute()
                        st.success(
                            f"✅ Registradas **{int(quantidade_servida)}** refeições no **{tipo_refeicao}** ({titulo_card}) em {data_distribuicao}!"
                        )
                    except Exception as e:
                        st.error(f"❌ Erro ao salvar: {e}")
            else:
                st.warning(f"⚠️ Não há cardápios cadastrados para **{filtro_periodo}**. Altere o filtro ou cadastre no Grupo 3.")
        else:
            st.warning("⚠️ Nenhum cardápio cadastrado ainda. Peça ao Grupo 3 para cadastrar um cardápio primeiro.")

    # Busca atualizada da distribuição (já inclui o que acabou de ser salvo)
    try:
        dados_dist = supabase.table("distribuicao").select("*").order("data_distribuicao", desc=True).execute().data or []
    except Exception as e:
        st.error(f"❌ Erro ao carregar distribuição: {e}")
        dados_dist = []

    # --- ABA 2: CONSULTA (READ) ---
    with aba_consultar:
        st.subheader("Histórico de Refeições Servidas")
        if dados_dist:
            col_f1, col_f2 = st.columns([1, 2])
            with col_f1:
                filtro_tipo = st.selectbox("Filtrar por período:", ["Todos"] + TIPOS_REFEICAO, key="dist_cons_tipo")
            with col_f2:
                termo_busca = st.text_input("🔎 Filtrar por data ou prato:", placeholder="Ex: 2026-11 ou Frango")

            df = pd.DataFrame(dados_dist)
            for col in ["tipo_refeicao", "prato_servido"]:
                if col not in df.columns:
                    df[col] = "-"
                df[col] = df[col].fillna("-")

            if filtro_tipo != "Todos":
                df = df[df["tipo_refeicao"] == filtro_tipo]

            if termo_busca:
                filtro_data = df["data_distribuicao"].str.contains(termo_busca, case=False, na=False)
                filtro_prato = df["prato_servido"].str.contains(termo_busca, case=False, na=False)
                df = df[filtro_data | filtro_prato]

            st.metric("Total de Refeições (no filtro atual)", int(df["quantidade_servida"].sum()))

            tabela = df[["id", "data_distribuicao", "tipo_refeicao", "prato_servido", "quantidade_servida"]].copy()
            tabela.columns = ["ID", "Data", "Período", "Cardápio Servido", "Quantidade Servida"]
            st.dataframe(tabela, use_container_width=True, hide_index=True)
        else:
            st.info("Nenhum registro de distribuição encontrado.")

    # --- ABA 3: ALTERAÇÃO E EXCLUSÃO (UPDATE / DELETE) ---
    with aba_gerenciar:
        st.subheader("Alterar ou Excluir Registro")
        if dados_dist:
            opcoes_dist = {
                f"#{item['id']} | {item['data_distribuicao']} | {item.get('tipo_refeicao') or 'Sem período'} - {item['quantidade_servida']} refeições": item
                for item in dados_dist
            }
            escolha = st.selectbox("Selecione o registro:", list(opcoes_dist.keys()))
            item_atual = opcoes_dist[escolha]
            id_sel = item_atual["id"]

            try:
                data_atual = datetime.strptime(item_atual["data_distribuicao"], "%Y-%m-%d").date()
            except Exception:
                data_atual = datetime.now().date()

            tipo_atual = item_atual.get("tipo_refeicao")
            idx_tipo = TIPOS_REFEICAO.index(tipo_atual) if tipo_atual in TIPOS_REFEICAO else 0

            col1, col2 = st.columns([2, 1])

            with col1:
                st.markdown("**Editar Lançamento**")
                nova_data = st.date_input("Nova data:", value=data_atual, key=f"dist_ed_data_{id_sel}")
                novo_tipo = st.selectbox("Período da refeição:", TIPOS_REFEICAO, index=idx_tipo, key=f"dist_ed_tipo_{id_sel}")

                # Permite manter o cardápio atual ou trocar por outro cadastrado
                prato_atual = item_atual.get("prato_servido") or "Sem cardápio vinculado"
                opcoes_ed_card = {f"Manter atual ({prato_atual})": None}
                for c in dados_cardapio:
                    opcoes_ed_card[formatar_cardapio(c)] = c

                escolha_novo_card = st.selectbox(
                    "Cardápio vinculado:",
                    list(opcoes_ed_card.keys()),
                    key=f"dist_ed_card_{id_sel}"
                )
                novo_card_obj = opcoes_ed_card[escolha_novo_card]

                nova_qtd = st.number_input(
                    "Nova quantidade servida:",
                    min_value=0,
                    step=1,
                    value=int(item_atual["quantidade_servida"]),
                    key=f"dist_ed_qtd_{id_sel}"
                )

                if st.button("✏️ Salvar Alterações", key=f"dist_btn_upd_{id_sel}"):
                    payload = {
                        "data_distribuicao": str(nova_data),
                        "tipo_refeicao": novo_tipo,
                        "quantidade_servida": int(nova_qtd)
                    }
                    if novo_card_obj is not None:
                        t_card = novo_card_obj.get("titulo") or "Sem título"
                        d_card = novo_card_obj.get("descricao_prato") or ""
                        payload["cardapio_id"] = novo_card_obj["id"]
                        payload["prato_servido"] = f"{t_card} - {d_card}"

                    try:
                        supabase.table("distribuicao").update(payload).eq("id", id_sel).execute()
                        st.success("✅ Registro atualizado!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Erro ao atualizar: {e}")

            with col2:
                st.markdown("**Zona de Exclusão**")
                st.write("Remove este lançamento permanentemente.")
                if st.button("🗑️ Excluir Registro", type="primary", key=f"dist_btn_del_{id_sel}"):
                    try:
                        supabase.table("distribuicao").delete().eq("id", id_sel).execute()
                        st.warning("⚠️ Registro excluído!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Erro ao excluir: {e}")
        else:
            st.info("Não há registros de distribuição para alterar ou excluir.")