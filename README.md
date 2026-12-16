# ⚖️ JurisData Analytics

**Análise exploratória e visualização de dados processuais do Tribunal de Justiça da Bahia (TJBA).**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Requests](https://img.shields.io/badge/Requests-2C3E50?style=for-the-badge&logo=python&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

![Status](https://img.shields.io/badge/Status-Análise%20Exploratória-F5D76E?style=flat-square&labelColor=171717)
![DataJud](https://img.shields.io/badge/Fonte-API%20Pública%20DataJud-171717?style=flat-square)
![Tribunal](https://img.shields.io/badge/Tribunal-TJBA-F5D76E?style=flat-square&labelColor=171717)

---

## 📌 Sobre o projeto

O **JurisData Analytics** é um projeto desenvolvido em Python com o objetivo de explorar, tratar, auditar e visualizar dados processuais disponibilizados pela API Pública DataJud, do Conselho Nacional de Justiça (CNJ).

A aplicação permite analisar informações como classes processuais, assuntos jurídicos e distribuição temporal dos processos, utilizando gráficos interativos e indicadores apresentados em um dashboard desenvolvido com Streamlit.

O projeto também contempla etapas de extração de dados, tratamento com Pandas, análise exploratória e auditoria de qualidade, buscando demonstrar como dados públicos podem ser transformados em informações úteis para análise.

## 🎯 Objetivos

- 🔎 Consumir dados da API Pública DataJud.
- 🗂️ Estruturar os registros em arquivos CSV.
- 🧹 Realizar tratamento e organização dos dados.
- 🔍 Verificar a qualidade e a consistência das informações.
- 📊 Explorar padrões relacionados às classes, aos assuntos e aos anos de ajuizamento.
- 📈 Apresentar os resultados por meio de um dashboard interativo.

![Data Collection](https://img.shields.io/badge/DATA%20COLLECTION-171717?style=flat-square&logo=databricks&logoColor=F5D76E)
![Data Cleaning](https://img.shields.io/badge/DATA%20CLEANING-171717?style=flat-square&logo=pandas&logoColor=F5D76E)
![Data Quality](https://img.shields.io/badge/DATA%20QUALITY-171717?style=flat-square&logo=checkmarx&logoColor=F5D76E)
![Data Visualization](https://img.shields.io/badge/DATA%20VISUALIZATION-171717?style=flat-square&logo=plotly&logoColor=F5D76E)

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação no projeto |
|---|---|
| 🐍 **Python** | Linguagem principal do projeto |
| 🌐 **Requests** | Comunicação com a API DataJud |
| 🐼 **Pandas** | Manipulação, tratamento e análise dos dados |
| 📊 **Streamlit** | Desenvolvimento da aplicação interativa |
| 📈 **Plotly** | Construção de visualizações interativas |
| 🔐 **Python-dotenv** | Carregamento de variáveis de ambiente |
| 🌱 **Git e GitHub** | Versionamento e organização do código |

## 📡 Origem dos dados

Os dados são obtidos por meio da API Pública DataJud, disponibilizada pelo Conselho Nacional de Justiça.

**Tribunal analisado:** Tribunal de Justiça do Estado da Bahia (TJBA).

**Endpoint utilizado:**

```text
https://api-publica.datajud.cnj.jus.br/api_publica_tjba/_search
```

A autenticação é realizada por meio de uma chave de API, enviada no cabeçalho HTTP da requisição.

A extração utilizada nesta versão empregou uma consulta `match_all` com `size=50`, retornando 50 registros de processos.

### 🗃️ Estrutura dos dados

O projeto utiliza dois arquivos CSV:

| Arquivo | Conteúdo |
|---|---|
| `processos_tjba.csv` | Registros dos processos e suas informações principais |
| `assuntos_tjba.csv` | Associações entre processos e assuntos jurídicos |

A separação permite trabalhar com os processos e suas associações de assuntos sem confundir a quantidade de processos com a quantidade de assuntos vinculados.

![API](https://img.shields.io/badge/API-DataJud-171717?style=flat-square&logo=fastapi&logoColor=F5D76E)
![CSV](https://img.shields.io/badge/FORMAT-CSV-171717?style=flat-square&logo=files&logoColor=F5D76E)
![JSON](https://img.shields.io/badge/RESPONSE-JSON-171717?style=flat-square&logo=json&logoColor=F5D76E)

## 📋 Características e limitações dos dados

A versão analisada contém:

- **50 processos distintos;**
- **62 associações entre processos e assuntos;**
- **43 assuntos jurídicos distintos;**
- **Período de ajuizamento:** 25/05/2006 a 18/04/2024.

A consulta utilizada não foi uma amostragem estatística aleatória. Portanto, os registros não devem ser considerados representativos de todos os processos do TJBA.

As classificações temáticas apresentadas no dashboard utilizam padrões de texto e palavras-chave. São aproximações para fins exploratórios, não classificações jurídicas oficialmente validadas.

Durante a auditoria, foi identificada uma associação temporal aparentemente inconsistente: um processo ajuizado em 2012 apresenta o assunto COVID-19. Não foi possível determinar, com os dados disponíveis, quando essa associação foi incluída no registro.

Os resultados devem ser interpretados considerando o tamanho, a origem e as limitações da base utilizada.

![Sample Analysis](https://img.shields.io/badge/SAMPLE-50%20RECORDS-F5D76E?style=flat-square&labelColor=171717)
![Data Audit](https://img.shields.io/badge/DATA%20AUDIT-Completed-171717?style=flat-square&logo=checkmarx&logoColor=F5D76E)

## 🏗️ Arquitetura e organização

```text
JUDA Analytics/
│
├── dados/
│   ├── processos_tjba.csv
│   └── assuntos_tjba.csv
│
├── docs/
│   ├── dados-e-limitacoes-da-analise.md
│   └── visao-estrategica-e-aprendizados.md
│
├── graficos/
│   ├── eda_n25/
│   │   ├── assuntos_juridicos_size25.png
│   │   ├── classes_processuais_size25.png
│   │   └── distribuicao_temporal_size25.png
│   │
│   ├── assuntos_juridicos.png
│   ├── classes_processuais.png
│   └── distribuicao_temporal.png
│
├── test_datajud.py
├── investigar_processo.py
├── auditoria_dados.py
├── eda.py
├── dashboard.py
│
├── .env
├── .gitignore
└── README.md
```

### 📂 Responsabilidade dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| `test_datajud.py` | Realizar a extração dos dados da API DataJud |
| `investigar_processo.py` | Consultar individualmente um processo para investigar informações específicas |
| `auditoria_dados.py` | Verificar a qualidade, integridade e consistência dos arquivos CSV |
| `eda.py` | Realizar análise exploratória e gerar gráficos |
| `dashboard.py` | Carregar os dados tratados e apresentar indicadores e visualizações interativas |

### 🔄 Fluxo de funcionamento

1. **Extração:** consulta à API Pública DataJud.
2. **Armazenamento:** organização dos registros em arquivos CSV.
3. **Auditoria:** verificação de valores ausentes, duplicidades, datas e integridade das associações.
4. **Análise exploratória:** identificação de frequências e distribuições.
5. **Visualização:** apresentação dos resultados no dashboard.

![Pipeline](https://img.shields.io/badge/01-EXTRACTION-171717?style=flat-square&labelColor=F5D76E)
![Processing](https://img.shields.io/badge/02-PROCESSING-171717?style=flat-square&labelColor=F5D76E)
![Validation](https://img.shields.io/badge/03-VALIDATION-171717?style=flat-square&labelColor=F5D76E)
![Analytics](https://img.shields.io/badge/04-ANALYTICS-171717?style=flat-square&labelColor=F5D76E)
![Dashboard](https://img.shields.io/badge/05-DASHBOARD-171717?style=flat-square&labelColor=F5D76E)

## 🚀 Instalação e execução

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
cd "JUDA Analytics"
```

### 2. Criar um ambiente virtual

No Windows:

```bash
python -m venv .venv
```

Ativar o ambiente virtual:

**PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Git Bash:**

```bash
source .venv/Scripts/activate
```

### 3. Instalar as dependências

```bash
python -m pip install requests pandas python-dotenv streamlit plotly matplotlib
```

### 4. Configurar a chave da API

Crie um arquivo `.env` na raiz do projeto:

```env
DATAJUD_API_KEY=sua_chave_aqui
```

Substitua o valor pelo token disponibilizado para acesso à API.

Não compartilhe esse arquivo nem publique sua chave de acesso.

### 5. Executar a extração

```bash
python test_datajud.py
```

A extração consulta a API e atualiza os arquivos CSV utilizados pelo projeto. Uma nova execução pode substituir os dados locais anteriores.

### 6. Executar a auditoria

```bash
python auditoria_dados.py
```

### 7. Executar a análise exploratória

```bash
python eda.py
```

### 8. Iniciar o dashboard

```bash
streamlit run dashboard.py
```

O Streamlit disponibilizará o endereço local da aplicação no terminal.

**Observação:** o dashboard utiliza os arquivos CSV já armazenados localmente. Sua execução não exige uma nova consulta à API.

## 🔐 Segurança

A chave de acesso à API é armazenada em uma variável de ambiente, carregada pelo Python por meio do arquivo `.env`.

O `.env` deve estar listado no `.gitignore` para evitar seu envio ao repositório.

Antes de publicar o projeto:

- Verificar se `.env` está ignorado pelo Git.
- Garantir que nenhuma chave foi escrita diretamente no código.
- Conferir se arquivos de configuração ou logs não contêm credenciais.
- Utilizar valores fictícios em exemplos de configuração.
- Não compartilhar tokens ou credenciais em capturas de tela.

![Security](https://img.shields.io/badge/SECURITY-Environment%20Variables-171717?style=flat-square&logo=letsencrypt&logoColor=F5D76E)
![Gitignore](https://img.shields.io/badge/GITIGNORE-Credentials%20Protected-171717?style=flat-square&logo=git&logoColor=F5D76E)

## 🧠 Aprendizados e desafios técnicos

Durante o desenvolvimento, foram trabalhados conceitos e práticas relacionados a:

- 🌐 Consumo de APIs REST e autenticação por chave.
- 📦 Tratamento de respostas JSON.
- 🗂️ Organização de dados relacionais em arquivos CSV.
- 🐼 Manipulação de dados com Pandas.
- 🔍 Identificação de valores ausentes e registros duplicados.
- 📅 Validação de datas e integridade entre tabelas.
- 📊 Análise exploratória de dados.
- 📈 Construção de indicadores e filtros interativos com Streamlit.
- 🎨 Visualização de dados com Plotly.
- 🕵️ Investigação de inconsistências nos dados de origem.
- 🔐 Utilização de variáveis de ambiente para proteger credenciais.

Entre os desafios encontrados estiveram instabilidades de conexão com a API, necessidade de investigar registros específicos e ajustes no tratamento de dados para evitar problemas em operações de junção entre DataFrames.

### 💡 Competências desenvolvidas

![Python Programming](https://img.shields.io/badge/PYTHON%20PROGRAMMING-171717?style=flat-square&logo=python&logoColor=F5D76E)
![Data Manipulation](https://img.shields.io/badge/DATA%20MANIPULATION-171717?style=flat-square&logo=pandas&logoColor=F5D76E)
![Exploratory Analysis](https://img.shields.io/badge/EXPLORATORY%20ANALYSIS-171717?style=flat-square&logo=databricks&logoColor=F5D76E)
![Dashboard Development](https://img.shields.io/badge/DASHBOARD%20DEVELOPMENT-171717?style=flat-square&logo=streamlit&logoColor=F5D76E)
![Data Quality](https://img.shields.io/badge/DATA%20QUALITY-171717?style=flat-square&logo=checkmarx&logoColor=F5D76E)
![API Integration](https://img.shields.io/badge/API%20INTEGRATION-171717?style=flat-square&logo=fastapi&logoColor=F5D76E)

## 🔭 Próximos passos

- [ ] Ampliar a quantidade de processos consultados.
- [ ] Avaliar estratégias de paginação para extrações maiores.
- [ ] Investigar inconsistências temporais e semânticas nos registros.
- [ ] Melhorar a classificação temática dos processos.
- [ ] Implementar testes automatizados para as etapas de tratamento.
- [ ] Documentar e versionar as diferentes extrações.
- [ ] Avaliar novas métricas e visualizações para o dashboard.

## 💭 Visão estratégica

O **JurisData Analytics** busca transformar dados públicos da Justiça em inteligência para compreender cenários, identificar padrões e apoiar decisões empresariais.

A partir da exploração dos dados processuais, surgiram possibilidades de investigação que ampliam o escopo inicial do projeto.

### 🔎 Perguntas que podem orientar novas análises

- Quais assuntos jurídicos aparecem com maior frequência na base analisada?
- Como a distribuição dos assuntos se modifica ao longo do tempo?
- Como os registros processuais se distribuem entre municípios e regiões da Bahia?
- É possível relacionar informações judiciais com indicadores econômicos e demográficos?
- Como dados judiciais agregados podem complementar estudos de mercado e análises estratégicas?
- Quais problemas recorrentes poderiam inspirar funcionalidades ou oportunidades de desenvolvimento de software?

### 🌱 Possibilidades de evolução

- **Inteligência territorial:** investigar a distribuição geográfica dos registros, incorporando informações municipais e indicadores do IBGE.
- **Análise temporal:** desenvolver estudos históricos para identificar mudanças na frequência de classes e assuntos processuais.
- **Integração de dados:** cruzar informações judiciais agregadas com dados econômicos, demográficos e territoriais.
- **API de indicadores:** disponibilizar informações processadas para consumo por outras aplicações.
- **Integração com Discord:** explorar um bot para compartilhar relatórios, indicadores e atualizações analíticas.

Essas possibilidades representam propostas futuras de investigação e desenvolvimento, não funcionalidades já implementadas.

Conheça as [propostas estratégicas e aprendizados](docs/visao-estrategica-e-aprendizados.md).

## 🏁 Considerações finais

O JurisData Analytics demonstra um fluxo de trabalho de análise de dados que começa na obtenção de informações por uma API pública e passa por armazenamento, tratamento, auditoria e visualização.

Mais do que apresentar gráficos, o projeto busca evidenciar a importância da qualidade dos dados, da rastreabilidade das etapas e da interpretação responsável dos resultados.

---

**JurisData Analytics — Inteligência para compreender cenários, identificar padrões e apoiar decisões empresariais.**