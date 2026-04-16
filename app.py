import streamlit as st
import pandas as pd
import os

# --- CONFIGURAÇÃO E PERSISTÊNCIA ---
ARQUIVO_ESTOQUE = "estoque_parse3d.csv"

def carregar_dados():
    if os.path.exists(ARQUIVO_ESTOQUE):
        return pd.read_csv(ARQUIVO_ESTOQUE)
    else:
        df_inicial = pd.DataFrame([
            {"Produto": "Suporte Articulado 3D", "Categoria": "Impressão 3D", "Qtd": 5, "Preço (R$)": 45.00},
            {"Produto": "Fone Bluetooth Importado", "Categoria": "Importados", "Qtd": 3, "Preço (R$)": 89.90}
        ])
        df_inicial.to_csv(ARQUIVO_ESTOQUE, index=False)
        return df_inicial

def salvar_dados(df):
    df.to_csv(ARQUIVO_ESTOQUE, index=False)

if 'estoque' not in st.session_state:
    st.session_state.estoque = carregar_dados()

# --- INTERFACE ---
st.set_page_config(page_title="Parse 3D - Gestão", page_icon="📦", layout="wide")

st.title("📦 Sistema de Gestão Parse 3D")

# Abas para organizar a interface
tab_estoque, tab_admin = st.tabs(["📋 Visualizar Estoque", "⚙️ Painel de Controle"])

# --- ABA 1: VISUALIZAÇÃO ---
with tab_estoque:
    col_busca, col_filtro = st.columns([2, 1])
    with col_busca:
        busca = st.text_input("🔍 Buscar por nome...")
    with col_filtro:
        categorias = ["Todas"] + sorted(st.session_state.estoque['Categoria'].unique().tolist())
        cat_filtro = st.selectbox("📁 Categoria", categorias)

    df_exibicao = st.session_state.estoque.copy()
    if busca:
        df_exibicao = df_exibicao[df_exibicao['Produto'].str.contains(busca, case=False)]
    if cat_filtro != "Todas":
        df_exibicao = df_exibicao[df_exibicao['Categoria'] == cat_filtro]

    st.table(df_exibicao.style.format({"Preço (R$)": "R$ {:.2f}"}))

# --- ABA 2: ADMINISTRAÇÃO (C.U.D) ---
with tab_admin:
    st.subheader("Gerenciar Produtos")
    
    # OPÇÃO 1: ADICIONAR NOVO
    with st.expander("➕ Cadastrar Novo Item"):
        with st.form("form_novo"):
            c1, c2, c3, c4 = st.columns([3, 2, 1, 1])
            nome_n = c1.text_input("Nome")
            cat_n = c2.selectbox("Categoria", ["Impressão 3D", "Importados", "Insumos", "Outros"])
            qtd_n = c3.number_input("Qtd", min_value=0, step=1)
            prc_n = c4.number_input("Preço", min_value=0.0, format="%.2f")
            
            if st.form_submit_button("Salvar Novo Item"):
                if nome_n:
                    novo = {"Produto": nome_n, "Categoria": cat_n, "Qtd": int(qtd_n), "Preço (R$)": prc_n}
                    st.session_state.estoque = pd.concat([st.session_state.estoque, pd.DataFrame([novo])], ignore_index=True)
                    salvar_dados(st.session_state.estoque)
                    st.success("Item adicionado!")
                    st.rerun()

    st.markdown("---")
    
    # OPÇÃO 2: EDITAR OU EXCLUIR EXISTENTE
    st.write("### 📝 Editar ou Remover Itens")
    if not st.session_state.estoque.empty:
        # Seleciona o item pelo nome
        lista_produtos = st.session_state.estoque['Produto'].tolist()
        produto_sel = st.selectbox("Selecione o produto para alterar", lista_produtos)
        
        # Localiza os dados atuais do produto selecionado
        idx = st.session_state.estoque[st.session_state.estoque['Produto'] == produto_sel].index[0]
        dados_atuais = st.session_state.estoque.iloc[idx]

        with st.form("form_edicao"):
            col_e1, col_e2, col_e3, col_e4 = st.columns([3, 2, 1, 1])
            
            novo_nome = col_e1.text_input("Nome", value=dados_atuais['Produto'])
            nova_cat = col_e2.selectbox("Categoria", ["Impressão 3D", "Importados", "Insumos", "Outros"], 
                                       index=["Impressão 3D", "Importados", "Insumos", "Outros"].index(dados_atuais['Categoria']))
            nova_qtd = col_e3.number_input("Qtd", min_value=0, step=1, value=int(dados_atuais['Qtd']))
            novo_prc = col_e4.number_input("Preço", min_value=0.0, format="%.2f", value=float(dados_atuais['Preço (R$)']))

            btn_update, btn_delete, _ = st.columns([1, 1, 2])
            
            if btn_update.form_submit_button("💾 Salvar Alterações"):
                st.session_state.estoque.at[idx, 'Produto'] = novo_nome
                st.session_state.estoque.at[idx, 'Categoria'] = nova_cat
                st.session_state.estoque.at[idx, 'Qtd'] = nova_qtd
                st.session_state.estoque.at[idx, 'Preço (R$)'] = novo_prc
                salvar_dados(st.session_state.estoque)
                st.success("Alterações salvas!")
                st.rerun()

            if btn_delete.form_submit_button("🗑️ Excluir Produto"):
                st.session_state.estoque = st.session_state.estoque.drop(idx).reset_index(drop=True)
                salvar_dados(st.session_state.estoque)
                st.warning(f"'{produto_sel}' removido.")
                st.rerun()
    else:
        st.info("O estoque está vazio.")

st.sidebar.caption("📍 Parse 3D - Maranguape")