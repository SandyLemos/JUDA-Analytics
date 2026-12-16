import os
import pandas as pd
import requests
from dotenv import load_dotenv

# ============================================================
# 1. CONFIGURAÇÃO E AUTENTICAÇÃO
# ============================================================

load_dotenv()

api_key = os.getenv("DATAJUD_API_KEY")

if not api_key:
    raise RuntimeError("Chave da API não encontrada. Verifique o arquivo .env.")

url = "https://api-publica.datajud.cnj.jus.br/api_publica_tjba/_search"

headers = {"Authorization": f"APIKey {api_key}", "Content-Type": "application/json"}

# Solicitar até 25 registros
payload = {
    "size": 50,
    "query": {"match_all": {}},
    "_source": ["numeroProcesso", "dataAjuizamento", "classe", "assuntos", "tribunal"],
}


try:

    # ========================================================
    # 2. REQUISIÇÃO À API
    # ========================================================

    response = requests.post(url, headers=headers, json=payload, timeout=90)

    print("Status HTTP:", response.status_code)

    response.raise_for_status()

    data = response.json()

    registros = data.get("hits", {}).get("hits", [])

    if not registros:
        raise RuntimeError("A API não retornou registros.")

    print("\nRegistros recebidos:", len(registros))

    # ========================================================
    # 3. EXTRAÇÃO E NORMALIZAÇÃO DOS DADOS
    # ========================================================

    dados = []

    for registro in registros:

        processo = registro.get("_source", {})

        classe = processo.get("classe") or {}
        assuntos = processo.get("assuntos") or []

        dados.append(
            {
                "numero_processo": processo.get("numeroProcesso"),
                "tribunal": processo.get("tribunal"),
                "data_ajuizamento": processo.get("dataAjuizamento"),
                "classe_codigo": classe.get("codigo"),
                "classe_nome": classe.get("nome"),
                "assuntos": [
                    assunto.get("nome")
                    for assunto in assuntos
                    if isinstance(assunto, dict) and assunto.get("nome")
                ],
            }
        )

    # ========================================================
    # 4. CRIAÇÃO E TRANSFORMAÇÃO DO DATAFRAME
    # ========================================================

    df = pd.DataFrame(dados)

    # Converter a data de ajuizamento
    df["data_ajuizamento"] = pd.to_datetime(
        df["data_ajuizamento"], format="%Y%m%d%H%M%S", errors="coerce"
    )

    print("\nDataFrame criado com sucesso!")

    # ========================================================
    # 5. VALIDAÇÃO DOS IDENTIFICADORES
    # ========================================================

    print("\n--- VALIDAÇÃO DOS IDENTIFICADORES ---")

    print("Identificadores ausentes:", df["numero_processo"].isna().sum())

    print("Identificadores duplicados:", df["numero_processo"].duplicated().sum())

    # ========================================================
    # 6. ANÁLISE DA QUALIDADE DOS DADOS
    # ========================================================

    print("\n--- QUALIDADE DOS DADOS ---")

    print("\nQuantidade de registros:", len(df))

    print("\nValores ausentes por coluna:")
    print(df.isnull().sum())

    print("\nDatas inválidas:")
    print(df["data_ajuizamento"].isna().sum())

    # Criar cópia para verificar duplicações exatas
    df_verificacao = df.copy()

    # Converter listas de assuntos em tuplas
    # para permitir a comparação das linhas
    df_verificacao["assuntos"] = df_verificacao["assuntos"].apply(
        lambda lista: tuple(lista) if isinstance(lista, list) else lista
    )

    duplicados = df_verificacao[df_verificacao.duplicated(keep=False)]

    print("\nRegistros duplicados:")
    print(duplicados)

    print("\nQuantidade de duplicações exatas:", df_verificacao.duplicated().sum())

    print("\nTipos das colunas:")
    print(df.dtypes)

    print("\nResumo estatístico:")
    print(df.describe(include="all"))

    print("\nPrimeiras linhas:")
    print(df.head())

    print("\nInformações do DataFrame:")
    df.info()

    # ========================================================
    # 7. PREPARAÇÃO DAS TABELAS PARA ARMAZENAMENTO
    # ========================================================

    # Preservar uma versão original dos assuntos
    df_processos = df.copy()

    # Transformar a lista de assuntos em texto
    # para facilitar a leitura do CSV de processos
    df_processos["assuntos"] = df_processos["assuntos"].apply(
        lambda lista: " | ".join(lista) if isinstance(lista, list) else ""
    )

    # Criar uma tabela com um assunto por linha
    df_assuntos = df.explode("assuntos").rename(columns={"assuntos": "assunto"})

    # Renomear coluna vazia de assunto, se necessário
    df_assuntos["assunto"] = df_assuntos["assunto"].fillna("")

    # ========================================================
    # 8. EXPORTAÇÃO DOS ARQUIVOS CSV
    # ========================================================

    # Criar a pasta caso ainda não exista
    os.makedirs("dados", exist_ok=True)

    df_processos.to_csv(
        "dados/processos_tjba.csv",
        index=False,
        encoding="utf-8-sig",
        date_format="%Y-%m-%d",
    )

    df_assuntos.to_csv(
        "dados/assuntos_tjba.csv",
        index=False,
        encoding="utf-8-sig",
        date_format="%Y-%m-%d",
    )

    print("\n--- ARMAZENAMENTO CONCLUÍDO ---")

    print("Arquivo processos_tjba.csv salvo.")
    print("Arquivo assuntos_tjba.csv salvo.")

    print("Quantidade de processos:", len(df_processos))
    print("Quantidade de associações de assuntos:", len(df_assuntos))

    # ========================================================
    # 9. FINALIZAÇÃO
    # ========================================================

    print("\nConexão com a API realizada com sucesso!")
    print("Extração, tratamento e armazenamento concluídos!")


# ============================================================
# 10. TRATAMENTO DE ERROS
# ============================================================

except requests.exceptions.HTTPError as erro:

    print("\nErro HTTP:", erro)
    print("Resposta:", response.text[:500])


except requests.exceptions.RequestException as erro:

    print("\nErro na conexão:", erro)


except ValueError:

    print("\nA API retornou uma resposta que não é JSON válido.")
