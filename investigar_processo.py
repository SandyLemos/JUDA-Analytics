import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("DATAJUD_API_KEY")

url = "https://api-publica.datajud.cnj.jus.br/api_publica_tjba/_search"

headers = {"Authorization": f"APIKey {API_KEY}", "Content-Type": "application/json"}

payload = {
    "query": {"match": {"numeroProcesso": "00004820320128050263"}},
    "_source": [
        "tribunal",
        "numeroProcesso",
        "dataAjuizamento",
        "classe",
        "assuntos",
        "dataHoraUltimaAtualizacao",
        "@timestamp",
    ],
}

response = requests.post(url, headers=headers, json=payload, timeout=90)

print("Status HTTP:", response.status_code)

if response.status_code == 200:
    dados = response.json()

    resultados = dados.get("hits", {}).get("hits", [])

    if resultados:
        registro = resultados[0]["_source"]

        print("\n--- DADOS DO PROCESSO ---")
        print(json.dumps(registro, indent=4, ensure_ascii=False))
    else:
        print("Processo não encontrado.")
else:
    print(response.text)
