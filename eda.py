import os
import pandas as pd
import matplotlib.pyplot as plt

# ============================================================
# 1. CARREGAMENTO DOS DADOS
# ============================================================

df_processos = pd.read_csv(
    "dados/processos_tjba.csv", dtype={"numero_processo": "string"}
)

df_assuntos = pd.read_csv(
    "dados/assuntos_tjba.csv", dtype={"numero_processo": "string"}
)

# Converter a coluna de datas
df_processos["data_ajuizamento"] = pd.to_datetime(
    df_processos["data_ajuizamento"], errors="coerce"
)

print("\n========== ANÁLISE EXPLORATÓRIA ==========")

print("\nQuantidade de processos:", len(df_processos))
print("Quantidade de associações de assuntos:", len(df_assuntos))

# Criar pasta para armazenar os gráficos
os.makedirs("graficos", exist_ok=True)


# ============================================================
# 2. FREQUÊNCIA DAS CLASSES PROCESSUAIS
# ============================================================

print("\n========== CLASSES PROCESSUAIS ==========")

frequencia_classes = df_processos["classe_nome"].value_counts()

print(frequencia_classes)

# Gráfico das 10 classes mais frequentes
plt.figure(figsize=(12, 6))

frequencia_classes.head(10).sort_values().plot(kind="barh")

plt.title("10 Classes Processuais Mais Frequentes - TJBA")
plt.xlabel("Quantidade de processos")
plt.ylabel("Classe processual")
plt.tight_layout()

plt.savefig("graficos/classes_processuais.png")
plt.show()


# ============================================================
# 3. FREQUÊNCIA DOS ASSUNTOS JURÍDICOS
# ============================================================

print("\n========== ASSUNTOS JURÍDICOS ==========")

frequencia_assuntos = (
    df_assuntos["assunto"].dropna().replace("", pd.NA).dropna().value_counts()
)

print(frequencia_assuntos)

# Gráfico dos 10 assuntos mais frequentes
plt.figure(figsize=(12, 6))

frequencia_assuntos.head(10).sort_values().plot(kind="barh")

plt.title("10 Assuntos Jurídicos Mais Frequentes - TJBA")
plt.xlabel("Quantidade de ocorrências")
plt.ylabel("Assunto")
plt.tight_layout()

plt.savefig("graficos/assuntos_juridicos.png")
plt.show()


# ============================================================
# 4. DISTRIBUIÇÃO TEMPORAL DOS PROCESSOS
# ============================================================

print("\n========== DISTRIBUIÇÃO TEMPORAL ==========")

df_processos["ano_ajuizamento"] = df_processos["data_ajuizamento"].dt.year

frequencia_anos = df_processos["ano_ajuizamento"].value_counts().sort_index()

print(frequencia_anos)

# Gráfico de distribuição por ano
plt.figure(figsize=(10, 5))

frequencia_anos.plot(kind="bar")

plt.title("Distribuição de Processos por Ano de Ajuizamento")
plt.xlabel("Ano")
plt.ylabel("Quantidade de processos")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("graficos/distribuicao_temporal.png")
plt.show()


# ============================================================
# 5. RESUMO DA ANÁLISE
# ============================================================

print("\n========== RESUMO DA EDA ==========")

print("Classe mais frequente:", frequencia_classes.index[0])

print("Assunto mais frequente:", frequencia_assuntos.index[0])

print("Ano com mais processos:", frequencia_anos.idxmax())

print("\nGráficos salvos na pasta 'graficos'.")

print("\nAnálise exploratória concluída!")
