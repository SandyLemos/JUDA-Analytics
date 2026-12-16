import os
import re
import pandas as pd
import streamlit as st
import plotly.express as px

# ============================================================
# 1. CONFIGURAÇÃO DA PÁGINA
# ============================================================

st.set_page_config(
    page_title="JurisData Analytics",
    page_icon="⚖️",
    layout="wide",
)

# Paleta inspirada no Escavador
AMARELO = "#F5D76E"
AMARELO_CLARO = "#FFF5CF"
PRETO = "#171717"
CINZA = "#666666"
FUNDO = "#FAF9F6"
BRANCO = "#FFFFFF"
BORDA = "#E8E4D9"

# ============================================================
# 2. ESTILO VISUAL
# ============================================================

st.markdown(
    f"""
<style>

/* Fundo geral */
.stApp {{
    background-color: {FUNDO};
    color: {PRETO};
}}

/* Área de conteúdo */
.block-container {{
    padding-top: 1rem !important;
    padding-bottom: 3rem !important;
    max-width: 1450px;
}}

/* Cabeçalho principal */
.jurisdata-header {{
    display: flex;
    align-items: center;
    gap: 12px;
    margin-top: 3rem;
    margin-bottom: 1.5rem;
    padding: 12px 0;
}}

/* Responsividade do cabeçalho */
@media (max-width: 768px) {{
    .jurisdata-header {{
        margin-top: 2rem;
    }}
}}

/* Títulos */
h1, h2, h3 {{
    color: {PRETO} !important;
    font-weight: 750 !important;
    letter-spacing: -0.5px;
}}

/* Texto */
p, label, span {{
    color: #444444;
}}

/* Barra lateral */
section[data-testid="stSidebar"] {{
    background-color: {AMARELO};
}}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label {{
    color: {PRETO} !important;
}}

/* Botões */
.stButton > button {{
    background-color: {PRETO};
    color: {AMARELO};
    border: none;
    border-radius: 8px;
    font-weight: 600;
}}

/* Cartões KPI */
.kpi-card {{
    background-color: {BRANCO};
    border: 1px solid {BORDA};
    border-top: 4px solid {AMARELO};
    border-radius: 12px;
    padding: 20px;
    min-height: 125px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.035);
}}

.kpi-label {{
    color: {CINZA};
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 12px;
}}

.kpi-value {{
    color: {PRETO};
    font-size: 29px;
    font-weight: 800;
    line-height: 1.2;
}}

.kpi-description {{
    color: #777777;
    font-size: 11px;
    margin-top: 8px;
}}

/* Badges */
.badge {{
    display: inline-block;
    padding: 5px 11px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 700;
    margin-right: 5px;
    margin-bottom: 5px;
}}

.badge-yellow {{
    background-color: {AMARELO};
    color: {PRETO};
}}

.badge-black {{
    background-color: {PRETO};
    color: {BRANCO};
}}

.badge-light {{
    background-color: {AMARELO_CLARO};
    color: #66521A;
    border: 1px solid #EBD58B;
}}

/* Separadores */
hr {{
    border-color: {BORDA};
}}

/* Tabelas */
[data-testid="stDataFrame"] {{
    border: 1px solid {BORDA};
    border-radius: 10px;
}}

/* Expanders */
[data-testid="stExpander"] {{
    background-color: {BRANCO};
    border: 1px solid {BORDA};
    border-radius: 10px;
}}

</style>
""",
    unsafe_allow_html=True,
)


# ============================================================
# 3. CABEÇALHO
# ============================================================

st.markdown(
    """
<div class="jurisdata-header">
<div style="
background: #F5D76E;
color: #171717;
width: 48px;
height: 48px;
border-radius: 12px;
display: flex;
align-items: center;
justify-content: center;
font-size: 25px;
flex-shrink: 0;">
⚖️
</div>

<div>
<div style="
color: #171717;
font-size: 29px;
font-weight: 800;
letter-spacing: -1px;">
JurisData Analytics
</div>

<div style="
color: #777777;
font-size: 13px;">
Inteligência e análise de dados judiciais
</div>
</div>
</div>
""".strip(),
    unsafe_allow_html=True,
)

st.markdown(
    """
<span class="badge badge-yellow">DATA ANALYTICS</span>
<span class="badge badge-black">TJBA</span>
<span class="badge badge-light">DATAJUD / CNJ</span>
""",
    unsafe_allow_html=True,
)

st.markdown("""
Explore informações processuais públicas, identifique padrões
e acompanhe a distribuição dos processos judiciais.
""")

st.divider()


# ============================================================
# 4. CARREGAMENTO DOS DADOS
# ============================================================

CAMINHO_PROCESSOS = "dados/processos_tjba.csv"
CAMINHO_ASSUNTOS = "dados/assuntos_tjba.csv"


@st.cache_data
def carregar_dados(caminho_processos, caminho_assuntos):

    processos = pd.read_csv(caminho_processos, dtype={"numero_processo": "string"})

    assuntos = pd.read_csv(caminho_assuntos, dtype={"numero_processo": "string"})

    return processos, assuntos


# ============================================================
# 5. LIMPEZA E PADRONIZAÇÃO
# ============================================================


def limpar_texto(valor):

    if pd.isna(valor):
        return pd.NA

    texto = str(valor)
    texto = re.sub(r"\s+", " ", texto).strip()

    return texto if texto else pd.NA


def padronizar_rotulo(valor):

    texto = limpar_texto(valor)

    if pd.isna(texto):
        return pd.NA

    correcoes = {
        "IPTU/ Imposto Predial e Territorial Urbano": "IPTU / Imposto Predial e Territorial Urbano"
    }

    return correcoes.get(texto, texto)


def preparar_dados(processos, assuntos):

    processos = processos.copy()
    assuntos = assuntos.copy()

    colunas_processos = [
        "numero_processo",
        "tribunal",
        "data_ajuizamento",
        "classe_codigo",
        "classe_nome",
    ]

    colunas_assuntos = ["numero_processo", "assunto"]

    for coluna in colunas_processos:
        if coluna not in processos.columns:
            raise ValueError(f"Coluna ausente na tabela de processos: {coluna}")

    for coluna in colunas_assuntos:
        if coluna not in assuntos.columns:
            raise ValueError(f"Coluna ausente na tabela de assuntos: {coluna}")

    # Limpeza dos identificadores
    processos["numero_processo"] = (
        processos["numero_processo"].astype("string").str.strip()
    )

    assuntos["numero_processo"] = (
        assuntos["numero_processo"].astype("string").str.strip()
    )

    # Padronização dos rótulos
    for coluna in ["tribunal", "classe_nome"]:
        processos[coluna] = processos[coluna].apply(padronizar_rotulo)

    assuntos["assunto"] = assuntos["assunto"].apply(padronizar_rotulo)

    # Conversão de datas
    processos["data_ajuizamento"] = pd.to_datetime(
        processos["data_ajuizamento"], errors="coerce"
    )

    # Padronização dos códigos
    processos["classe_codigo"] = processos["classe_codigo"].astype("string").str.strip()

    # Remoção de registros inválidos
    processos = processos.dropna(subset=["numero_processo"])

    assuntos = assuntos.dropna(subset=["numero_processo", "assunto"])

    # Remoção de duplicidades
    assuntos = assuntos.drop_duplicates(subset=["numero_processo", "assunto"])

    processos = processos.drop_duplicates(subset=["numero_processo"])

    # Manter somente assuntos associados aos processos existentes
    assuntos = assuntos[assuntos["numero_processo"].isin(processos["numero_processo"])]

    # Extração do ano
    processos["ano_ajuizamento"] = processos["data_ajuizamento"].dt.year

    return processos, assuntos


# ============================================================
# 6. LEITURA DOS ARQUIVOS
# ============================================================

if not os.path.exists(CAMINHO_PROCESSOS) or not os.path.exists(CAMINHO_ASSUNTOS):

    st.error("Não foi possível localizar os arquivos CSV. " "Verifique a pasta dados.")

    st.stop()


try:

    df_processos, df_assuntos = carregar_dados(CAMINHO_PROCESSOS, CAMINHO_ASSUNTOS)

    df_processos, df_assuntos = preparar_dados(df_processos, df_assuntos)

except Exception as erro:

    st.error(f"Erro ao carregar os dados: {erro}")
    st.stop()


# ============================================================
# 7. FILTROS LATERAIS
# ============================================================

st.sidebar.markdown(
    """
<div style="font-size:22px; font-weight:800; color:#171717;">
    ⚙️ Explorar dados
</div>

<div style="font-size:12px; color:#51451F;">
    Personalize sua análise
</div>
""",
    unsafe_allow_html=True,
)

st.sidebar.divider()

# Filtro por período
st.sidebar.markdown("**PERÍODO DE AJUIZAMENTO**")

anos_disponiveis = (
    df_processos["ano_ajuizamento"].dropna().astype(int).sort_values().unique()
)

if len(anos_disponiveis) > 1:

    intervalo_anos = st.sidebar.slider(
        "Selecione o intervalo",
        min_value=int(anos_disponiveis.min()),
        max_value=int(anos_disponiveis.max()),
        value=(int(anos_disponiveis.min()), int(anos_disponiveis.max())),
    )

elif len(anos_disponiveis) == 1:

    intervalo_anos = (int(anos_disponiveis[0]), int(anos_disponiveis[0]))

    st.sidebar.caption(f"Ano disponível: {anos_disponiveis[0]}")

else:

    intervalo_anos = None


# Filtro por classe
st.sidebar.divider()
st.sidebar.markdown("**CLASSE PROCESSUAL**")

classes_disponiveis = sorted(df_processos["classe_nome"].dropna().unique())

classes_selecionadas = st.sidebar.multiselect(
    "Filtrar por classe", options=classes_disponiveis, default=classes_disponiveis
)


# Filtro por assunto
st.sidebar.divider()
st.sidebar.markdown("**ASSUNTOS JURÍDICOS**")

assuntos_disponiveis = sorted(df_assuntos["assunto"].dropna().unique())

assuntos_selecionados = st.sidebar.multiselect(
    "Filtrar por assunto", options=assuntos_disponiveis, default=assuntos_disponiveis
)


# Limite de assuntos no gráfico
st.sidebar.divider()

quantidade_disponivel = len(assuntos_disponiveis)

if quantidade_disponivel > 0:

    limite_assuntos = st.sidebar.slider(
        "Quantidade de assuntos no gráfico",
        min_value=1,
        max_value=min(20, quantidade_disponivel),
        value=min(10, quantidade_disponivel),
    )

else:

    limite_assuntos = 1


st.sidebar.divider()

st.sidebar.caption("Fonte: API Pública DataJud / Conselho Nacional de Justiça.")


# ============================================================
# 8. APLICAÇÃO DOS FILTROS
# ============================================================

df_filtrado = df_processos.copy()

# Filtro temporal
if intervalo_anos is not None:

    df_filtrado = df_filtrado[
        df_filtrado["ano_ajuizamento"].between(intervalo_anos[0], intervalo_anos[1])
    ]

# Filtro por classe
if classes_selecionadas:

    df_filtrado = df_filtrado[df_filtrado["classe_nome"].isin(classes_selecionadas)]

# Filtro por assunto
df_assuntos_filtrado = df_assuntos.copy()

if assuntos_selecionados:

    df_assuntos_filtrado = df_assuntos_filtrado[
        df_assuntos_filtrado["assunto"].isin(assuntos_selecionados)
    ]

    ids_com_assuntos = set(df_assuntos_filtrado["numero_processo"])

    ids_filtrados = set(df_filtrado["numero_processo"])

    ids_finais = ids_filtrados.intersection(ids_com_assuntos)

    df_filtrado = df_filtrado[df_filtrado["numero_processo"].isin(ids_finais)]

# Manter apenas assuntos dos processos filtrados
df_assuntos_filtrado = df_assuntos_filtrado[
    df_assuntos_filtrado["numero_processo"].isin(df_filtrado["numero_processo"])
]


# ============================================================
# 9. INDICADORES PRINCIPAIS
# ============================================================

st.markdown("## Visão geral")

st.markdown(
    """
<span class="badge badge-yellow">INDICADORES</span>
<span class="badge badge-light">BASE FILTRADA</span>
""",
    unsafe_allow_html=True,
)

total_processos = df_filtrado["numero_processo"].nunique()

total_associacoes = len(df_assuntos_filtrado)

total_classes = df_filtrado["classe_nome"].nunique()

total_assuntos = df_assuntos_filtrado["assunto"].nunique()


# Classificação exploratória das classes
classes_texto = df_filtrado["classe_nome"].fillna("").str.lower()

mascara_execucao = classes_texto.str.contains(
    r"execu[cç][aã]o|cumprimento de senten[cç]a", regex=True
)

mascara_civel = classes_texto.str.contains(
    r"c[ií]vel|procedimento comum|monit[oó]ria|juizado especial", regex=True
)


# Identificação exploratória de processos relacionados
# à Fazenda Pública e a assuntos tributários.
ids_fazenda_classe = set(
    df_filtrado.loc[
        classes_texto.str.contains(
            r"fazenda p[uú]blica|execu[cç][aã]o fiscal", regex=True
        ),
        "numero_processo",
    ]
)

assuntos_fazenda = df_assuntos_filtrado[
    df_assuntos_filtrado["assunto"].str.contains(
        r"iptu|tribut|fazenda p[uú]blica|imposto|taxa|"
        r"servidor p[uú]blico|funcionalismo",
        case=False,
        regex=True,
        na=False,
    )
]

ids_fazenda_assunto = set(assuntos_fazenda["numero_processo"])

ids_fazenda = ids_fazenda_classe.union(ids_fazenda_assunto).intersection(
    set(df_filtrado["numero_processo"])
)


# Cálculo dos indicadores
qtd_civel = df_filtrado.loc[mascara_civel, "numero_processo"].nunique()

qtd_execucao = df_filtrado.loc[mascara_execucao, "numero_processo"].nunique()

qtd_fazenda = len(ids_fazenda)

percentual_civel = qtd_civel / total_processos * 100 if total_processos else 0

percentual_execucao = qtd_execucao / total_processos * 100 if total_processos else 0

percentual_fazenda = qtd_fazenda / total_processos * 100 if total_processos else 0


# Informações temporais
anos_validos = df_filtrado["ano_ajuizamento"].dropna()

ano_modal = int(anos_validos.mode().iloc[0]) if not anos_validos.empty else "N/D"

ano_min = int(anos_validos.min()) if not anos_validos.empty else "N/D"

ano_max = int(anos_validos.max()) if not anos_validos.empty else "N/D"


# Função para exibir cartões KPI
def exibir_kpi(coluna, titulo, valor, descricao):

    coluna.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{titulo}</div>
            <div class="kpi-value">{valor}</div>
            <div class="kpi-description">{descricao}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# Primeira linha de indicadores
col1, col2, col3, col4 = st.columns(4)

exibir_kpi(
    col1,
    "TOTAL DE PROCESSOS",
    f"{total_processos:,}".replace(",", "."),
    "Processos únicos na seleção",
)

exibir_kpi(
    col2,
    "PERFIL CÍVEL",
    f"{percentual_civel:.1f}%",
    f"{qtd_civel} processos identificados",
)

exibir_kpi(
    col3,
    "EXECUÇÃO / CUMPRIMENTO",
    f"{percentual_execucao:.1f}%",
    f"{qtd_execucao} processos identificados",
)

exibir_kpi(
    col4,
    "FAZENDA PÚBLICA / TRIBUTOS",
    f"{percentual_fazenda:.1f}%",
    f"{qtd_fazenda} processos identificados",
)


# Segunda linha de indicadores
st.write("")

col5, col6, col7 = st.columns(3)

col5.metric("Associações de assuntos", total_associacoes)

col6.metric("Classes processuais", total_classes)

col7.metric("Assuntos identificados", total_assuntos)


st.caption(
    f"Ano mais frequente: {ano_modal} | " f"Período observado: {ano_min} a {ano_max}"
)


if total_processos < 30:

    st.warning(
        "Atenção: a seleção possui menos de 30 processos. "
        "Interprete os resultados com cautela."
    )


st.info(
    "Os indicadores de perfil cível, execução e Fazenda Pública "
    "utilizam regras de identificação por palavras-chave. "
    "As categorias podem se sobrepor e não representam "
    "uma classificação jurídica validada."
)


# ============================================================
# 10. ASSUNTOS JURÍDICOS
# ============================================================

st.divider()

st.markdown("## Assuntos jurídicos")

st.markdown(
    """
<span class="badge badge-yellow">ANÁLISE TEMÁTICA</span>
<span class="badge badge-black">RANKING</span>
""",
    unsafe_allow_html=True,
)

st.caption("Frequência de associações entre processos e assuntos jurídicos.")

if not df_assuntos_filtrado.empty:

    frequencia_assuntos = (
        df_assuntos_filtrado["assunto"]
        .value_counts()
        .head(limite_assuntos)
        .sort_values()
        .reset_index()
    )

    frequencia_assuntos.columns = ["Assunto", "Quantidade"]

    fig_assuntos = px.bar(
        frequencia_assuntos,
        x="Quantidade",
        y="Assunto",
        orientation="h",
        text="Quantidade",
        color_discrete_sequence=[AMARELO],
    )

    fig_assuntos.update_traces(
        textposition="outside", marker_line_color=PRETO, marker_line_width=0.5
    )

    fig_assuntos.update_layout(
        height=520,
        plot_bgcolor=BRANCO,
        paper_bgcolor=BRANCO,
        font=dict(family="Arial", color=PRETO, size=12),
        xaxis_title="Quantidade de associações",
        yaxis_title="",
        margin=dict(l=15, r=40, t=25, b=40),
        xaxis=dict(showgrid=True, gridcolor="#EEEEEE", zeroline=False),
        yaxis=dict(showgrid=False),
    )

    st.plotly_chart(fig_assuntos, use_container_width=True)

else:

    st.info("Não há assuntos para os filtros selecionados.")


# ============================================================
# 11. CLASSES PROCESSUAIS
# ============================================================

st.divider()

st.markdown("## Classes processuais")

st.markdown(
    """
<span class="badge badge-yellow">CLASSIFICAÇÃO</span>
<span class="badge badge-light">PROCESSOS</span>
""",
    unsafe_allow_html=True,
)

st.caption("Distribuição dos processos de acordo com sua classe processual.")

if not df_filtrado.empty:

    frequencia_classes = (
        df_filtrado.groupby("classe_nome")["numero_processo"]
        .nunique()
        .sort_values(ascending=False)
        .head(10)
        .sort_values()
        .reset_index()
    )

    frequencia_classes.columns = ["Classe processual", "Quantidade"]

    fig_classes = px.bar(
        frequencia_classes,
        x="Quantidade",
        y="Classe processual",
        orientation="h",
        text="Quantidade",
        color_discrete_sequence=[PRETO],
    )

    fig_classes.update_traces(textposition="outside")

    fig_classes.update_layout(
        height=520,
        plot_bgcolor=BRANCO,
        paper_bgcolor=BRANCO,
        font=dict(family="Arial", color=PRETO, size=12),
        xaxis_title="Número de processos",
        yaxis_title="",
        margin=dict(l=15, r=40, t=25, b=40),
        xaxis=dict(showgrid=True, gridcolor="#EEEEEE", zeroline=False),
        yaxis=dict(showgrid=False),
    )

    st.plotly_chart(fig_classes, use_container_width=True)

else:

    st.info("Não há classes para os filtros selecionados.")


# ============================================================
# 12. DISTRIBUIÇÃO TEMPORAL
# ============================================================

st.divider()

st.markdown("## Distribuição temporal")

st.markdown(
    """
<span class="badge badge-yellow">SÉRIE HISTÓRICA</span>
<span class="badge badge-black">AJUIZAMENTO</span>
""",
    unsafe_allow_html=True,
)

st.caption("Quantidade de processos agrupados pelo ano de ajuizamento.")

if not df_filtrado.empty:

    distribuicao_anos = (
        df_filtrado.groupby("ano_ajuizamento")["numero_processo"]
        .nunique()
        .reset_index(name="Quantidade")
        .dropna(subset=["ano_ajuizamento"])
    )

    distribuicao_anos["ano_ajuizamento"] = (
        distribuicao_anos["ano_ajuizamento"].astype(int).astype(str)
    )

    fig_anos = px.bar(
        distribuicao_anos,
        x="ano_ajuizamento",
        y="Quantidade",
        text="Quantidade",
        color_discrete_sequence=[AMARELO],
    )

    fig_anos.update_traces(
        textposition="outside", marker_line_color=PRETO, marker_line_width=0.5
    )

    fig_anos.update_layout(
        height=400,
        plot_bgcolor=BRANCO,
        paper_bgcolor=BRANCO,
        font=dict(family="Arial", color=PRETO, size=12),
        xaxis_title="Ano de ajuizamento",
        yaxis_title="Número de processos",
        margin=dict(l=15, r=30, t=25, b=40),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor="#EEEEEE", zeroline=False),
    )

    st.plotly_chart(fig_anos, use_container_width=True)

else:

    st.info("Não há dados temporais para os filtros selecionados.")


# ============================================================
# 13. DETALHAMENTO DOS PROCESSOS
# ============================================================

st.divider()

st.markdown("## Detalhamento dos processos")

st.markdown(
    """
<span class="badge badge-black">CONSULTA</span>
<span class="badge badge-light">DADOS FILTRADOS</span>
""",
    unsafe_allow_html=True,
)

st.caption("Visualize os registros que compõem os indicadores e gráficos.")

colunas_exibicao = [
    "numero_processo",
    "tribunal",
    "data_ajuizamento",
    "classe_codigo",
    "classe_nome",
]

if not df_filtrado.empty:

    tabela = df_filtrado[colunas_exibicao].copy()

    tabela["data_ajuizamento"] = (
        tabela["data_ajuizamento"].dt.strftime("%d/%m/%Y").fillna("Não informada")
    )

    st.dataframe(tabela, use_container_width=True, hide_index=True, height=350)

else:

    st.info("Nenhum processo encontrado com os filtros selecionados.")


# ============================================================
# 14. RODAPÉ
# ============================================================

st.divider()

st.markdown(
    """
<div style="
    background:#171717;
    color:#FFFFFF;
    border-radius:12px;
    padding:20px 24px;
    margin-top:10px;">

<div style="
color:#F5D76E;
font-size:17px;
font-weight:800;">
⚖️ JurisData Analytics
</div>

<div style="
color:#DDDDDD;
font-size:12px;
margin-top:8px;">
Projeto de análise exploratória e visualização
de dados judiciais públicos.
 </div>
 
<div style="
color:#AAAAAA;
font-size:11px;
margin-top:12px;">
Fonte: API Pública DataJud — Conselho Nacional de Justiça (CNJ).
</div>

</div>
""",
    unsafe_allow_html=True,
)

st.caption(
    "Os resultados representam exclusivamente os registros "
    "disponíveis na extração utilizada. Não representam o "
    "universo completo de processos do TJBA."
)
