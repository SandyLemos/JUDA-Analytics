## Dados utilizados e características da amostra

O projeto utiliza dados obtidos por meio da API Pública DataJud, disponibilizada pelo Conselho Nacional de Justiça (CNJ), com foco no Tribunal de Justiça do Estado da Bahia (TJBA).

A extração utilizada nesta versão retornou **50 registros de processos**, por meio de uma consulta `match_all` com o parâmetro `size=50`.

Os dados foram organizados em dois arquivos:

- `processos_tjba.csv`: contém 50 registros, com informações dos processos.
- `assuntos_tjba.csv`: contém 62 associações entre processos e assuntos jurídicos.

A base possui 50 processos distintos e 43 assuntos distintos. O período de ajuizamento dos processos vai de **25/05/2006 a 18/04/2024**.

### Limitações e cuidados de interpretação

- **Quantidade limitada:** os 50 registros não representam a totalidade dos processos do TJBA. As análises descrevem somente os dados obtidos nesta extração.
- **Ausência de amostragem aleatória:** a consulta utilizada não foi um procedimento estatístico de seleção aleatória. Portanto, não se deve afirmar que os registros representam proporcionalmente o universo de processos.
- **Possíveis limitações de cobertura:** a quantidade de registros retornados está condicionada aos parâmetros da consulta e à estratégia de extração utilizada.
- **Assuntos jurídicos:** um processo pode estar associado a mais de um assunto. Por isso, a quantidade de associações não equivale à quantidade de processos.
- **Classificações por palavras-chave:** alguns indicadores do dashboard utilizam correspondência textual nos nomes das classes e dos assuntos. Essas classificações são aproximações analíticas e não substituem uma classificação jurídica validada.
- **Inconsistência temporal aparente:** foi identificado um processo com data de ajuizamento em 26/09/2012 associado ao assunto COVID-19. A informação foi mantida para investigação, pois os dados disponíveis não permitem determinar quando essa associação foi incluída ou alterada.
- **Atualização dos dados:** uma nova execução da extração pode retornar registros diferentes e substituir os arquivos CSV locais. Os resultados e gráficos dependem da versão dos dados utilizada.

### Auditoria da qualidade

Na auditoria realizada sobre os arquivos locais, foram observados:

- 50 processos e 62 associações de assuntos;
- nenhum valor ausente nas colunas verificadas;
- nenhum identificador de processo duplicado;
- nenhuma associação duplicada de processo e assunto;
- nenhuma data inválida, ausente ou futura;
- nenhuma associação de assunto sem processo correspondente;
- nenhum processo sem associação de assunto.

Esses resultados indicam consistência estrutural nos arquivos analisados, mas não garantem que todos os dados estejam semanticamente corretos ou que representem integralmente a realidade processual.

**Importante:** os resultados apresentados pelo projeto devem ser interpretados como uma análise exploratória de um conjunto limitado de registros, e não como um retrato estatístico de todo o TJBA.