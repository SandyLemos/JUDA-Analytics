import pandas as pd

processos = pd.read_csv("dados/processos_tjba.csv")
assuntos = pd.read_csv("dados/assuntos_tjba.csv")

print("PROCESSOS")
print("Quantidade:", len(processos))
print("Identificadores únicos:", processos["numero_processo"].nunique())

print("\nASSUNTOS")
print("Quantidade:", len(assuntos))
print("Processos únicos:", assuntos["numero_processo"].nunique())

print("\nValores ausentes:")
print(processos.isnull().sum())

print("\nAssociações por processo:")
print(assuntos.groupby("numero_processo").size().sort_values(ascending=False).head())
