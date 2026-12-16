import pandas as pd
from pathlib import Path

# ============================================================
# 1. CONFIGURAÇÃO
# ============================================================

PASTA_DADOS = Path("dados")

ARQUIVO_PROCESSOS = PASTA_DADOS / "processos_tjba.csv"
ARQUIVO_ASSUNTOS = PASTA_DADOS / "assuntos_tjba.csv"

print("=" * 60)
print("AUDITORIA DE QUALIDADE DOS DADOS - JURISDATA ANALYTICS")
print("=" * 60)

# ============================================================
# 2. VERIFICAR E CARREGAR OS ARQUIVOS
# ============================================================

if not ARQUIVO_PROCESSOS.exists():
    raise FileNotFoundError(f"Arquivo não encontrado: {ARQUIVO_PROCESSOS}")

if not ARQUIVO_ASSUNTOS.exists():
    raise FileNotFoundError(f"Arquivo não encontrado: {ARQUIVO_ASSUNTOS}")

df_processos = pd.read_csv(ARQUIVO_PROCESSOS, dtype={"numero_processo": str})
df_assuntos = pd.read_csv(ARQUIVO_ASSUNTOS, dtype={"numero_processo": str})

print("\n--- 1. DIMENSÕES DOS ARQUIVOS ---")

print(f"Registros de processos: {len(df_processos)}")
print(f"Registros de assuntos: {len(df_assuntos)}")

# ============================================================
# 3. VERIFICAR COLUNAS
# ============================================================

colunas_processos = {
    "numero_processo",
    "tribunal",
    "data_ajuizamento",
    "classe_codigo",
    "classe_nome",
}

colunas_assuntos = {"numero_processo", "assunto"}

faltantes_processos = colunas_processos - set(df_processos.columns)
faltantes_assuntos = colunas_assuntos - set(df_assuntos.columns)

print("\n--- 2. ESTRUTURA DOS ARQUIVOS ---")

print("Colunas ausentes em processos:", faltantes_processos or "Nenhuma")
print("Colunas ausentes em assuntos:", faltantes_assuntos or "Nenhuma")

if faltantes_processos or faltantes_assuntos:
    raise ValueError("Estrutura dos CSVs diferente da esperada.")

# ============================================================
# 4. VERIFICAR VALORES AUSENTES
# ============================================================

print("\n--- 3. VALORES AUSENTES ---")

print("\nProcessos:")
print(df_processos.isna().sum())

print("\nAssuntos:")
print(df_assuntos.isna().sum())

# ============================================================
# 5. VERIFICAR DUPLICIDADES
# ============================================================

print("\n--- 4. REGISTROS DUPLICADOS ---")

duplicados_processos = df_processos.duplicated(subset=["numero_processo"]).sum()

duplicados_assuntos = df_assuntos.duplicated(
    subset=["numero_processo", "assunto"]
).sum()

print("Processos duplicados:", duplicados_processos)
print("Associações processo-assunto duplicadas:", duplicados_assuntos)

print("Processos únicos:", df_processos["numero_processo"].nunique())

print(
    "Associações únicas:",
    df_assuntos.drop_duplicates(subset=["numero_processo", "assunto"]).shape[0],
)

# ============================================================
# 6. VALIDAR DATAS
# ============================================================

print("\n--- 5. VALIDAÇÃO DAS DATAS ---")

datas_originais = df_processos["data_ajuizamento"]

datas_convertidas = pd.to_datetime(datas_originais, errors="coerce")

datas_invalidas = (datas_originais.notna() & datas_convertidas.isna()).sum()

datas_ausentes = datas_originais.isna().sum()

data_atual = pd.Timestamp.now().normalize()

datas_futuras = (datas_convertidas.notna() & (datas_convertidas > data_atual)).sum()

print("Datas inválidas:", datas_invalidas)
print("Datas ausentes:", datas_ausentes)
print("Datas futuras:", datas_futuras)

print("\nPeríodo dos processos:")

if datas_convertidas.notna().any():
    print("Data mais antiga:", datas_convertidas.min())
    print("Data mais recente:", datas_convertidas.max())
else:
    print("Nenhuma data válida encontrada.")

# ============================================================
# 7. VERIFICAR RELACIONAMENTO ENTRE AS TABELAS
# ============================================================

print("\n--- 6. INTEGRIDADE REFERENCIAL ---")

ids_processos = set(df_processos["numero_processo"].dropna())

ids_assuntos = set(df_assuntos["numero_processo"].dropna())

assuntos_sem_processo = ids_assuntos - ids_processos

processos_sem_assunto = ids_processos - ids_assuntos

print("Associações sem processo correspondente:", len(assuntos_sem_processo))

print("Processos sem assunto associado:", len(processos_sem_assunto))

# ============================================================
# 8. INVESTIGAR ASSUNTOS COM POSSÍVEL INCOMPATIBILIDADE TEMPORAL
# ============================================================

print("\n--- 7. POSSÍVEIS INCONSISTÊNCIAS TEMPORAIS ---")

base_temporal = df_assuntos.copy()

base_temporal["data_ajuizamento"] = pd.to_datetime(
    base_temporal["data_ajuizamento"], errors="coerce"
)

# Termos para investigação, não para exclusão automática.
termos_temporais = r"covid|coronavírus|pandemia"

suspeitos = base_temporal[
    base_temporal["assunto"]
    .astype(str)
    .str.contains(termos_temporais, case=False, na=False)
    & (base_temporal["data_ajuizamento"] < pd.Timestamp("2020-01-01"))
]

if suspeitos.empty:
    print("Nenhum registro encontrado com esses critérios.")
else:
    print("Registros que merecem investigação:")
    print(
        suspeitos[["numero_processo", "data_ajuizamento", "assunto"]].to_string(
            index=False
        )
    )

print("\nAtenção: esses registros são candidatos à investigação.")
print("A data de ajuizamento não comprova quando o assunto foi associado.")

# ============================================================
# 9. RESUMO FINAL
# ============================================================

print("\n" + "=" * 60)
print("RESUMO DA AUDITORIA")
print("=" * 60)

print("Total de processos:", len(df_processos))
print("Total de processos únicos:", df_processos["numero_processo"].nunique())
print("Total de associações:", len(df_assuntos))
print("Total de assuntos distintos:", df_assuntos["assunto"].nunique())
print("Duplicidades de processos:", duplicados_processos)
print("Duplicidades de associações:", duplicados_assuntos)
print("Datas inválidas:", datas_invalidas)
print("Datas futuras:", datas_futuras)
print("Associações sem processo:", len(assuntos_sem_processo))
print("Possíveis inconsistências temporais:", len(suspeitos))

print("\nAuditoria concluída. Os arquivos originais foram preservados.")
