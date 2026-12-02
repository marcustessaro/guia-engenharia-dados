# Plano de estudos: DBA → Engenheiro de Dados (Grafos e Graph RAG)

Plano de **24 semanas** (cerca de 6 meses, 12h por semana) para sair de DBA e chegar a um portfólio de engenharia de dados com **Graph RAG em Neo4j e MongoDB**. Só recursos gratuitos, e quase tudo roda localmente.

### 👉 [Abrir o painel interativo](https://marcustessaro.github.io/guia-engenharia-dados/)

O painel tem checklist por semana, gráfico de planejado × realizado, horas de estudo, mapa de atividade, competências, marcos e conquistas. O progresso fica salvo no navegador e pode ser exportado e importado.

> **Regra de ouro:** cada semana termina com uma entrega pequena no GitHub. Na semana 24, esse histórico é o portfólio.

## Fases

| Fase | Semanas | Conteúdo |
|---|---|---|
| 1 · Base | 1–9 | Python, Git, pandas, Parquet, DuckDB, Neo4j/Cypher, MongoDB, dbt (modelo estrela), Airflow |
| 2 · RAG e Graph RAG | 10–17 | LLM local (Ollama + Nemotron), embeddings, saída estruturada, RAG e avaliação, busca vetorial, certificação Neo4j, grafos de conhecimento, resolução de entidades |
| 3 · Projeto de portfólio | 18–24 | Assistente de DBA: ingestão → MongoDB + Neo4j → Airflow → retrieval híbrido + Streamlit → avaliação → publicação |

## Marcos

- [ ] Semana 1: Neo4j e MongoDB rodando em Docker; contas criadas
- [ ] Semana 3: SQL Server → Parquet, consultado com DuckDB
- [ ] Semana 6: pipeline SQL Server → Neo4j no GitHub
- [ ] Semana 8: modelo estrela em dbt, com testes
- [ ] Semana 9: pipeline da fase 1 orquestrado no Airflow
- [ ] Semana 11: primeiro RAG com LLM local e conjunto de perguntas de teste
- [ ] Semana 13: Neo4j Certified Professional
- [ ] Semana 16: Graph RAG com entidades deduplicadas, medido contra o RAG simples
- [ ] Semana 21: pipeline do projeto orquestrado no Airflow
- [ ] Semana 24: projeto publicado e currículo reposicionado para engenharia de dados

## Principais recursos

| Tema | Recurso | Idioma |
|---|---|---|
| Python | [Curso em Vídeo · Python](https://www.youtube.com/watch?v=S9uPNppGsGo&list=PLHz_AreHm4dlKP6QQCekuIPky1CiwmdI6) | PT |
| Python para dados | [Asimov · Python para dados](https://hub.asimov.academy/curso/python-para-dados/) | PT |
| Git | [Curso em Vídeo · Git e GitHub](https://www.cursoemvideo.com/curso/curso-de-git-e-github/) | PT |
| Neo4j | [GraphAcademy · Workshop (pt-br)](https://graphacademy.neo4j.com/courses/pt-br-workshop-fundamentals/) e [catálogo completo](https://graphacademy.neo4j.com/categories) | PT / EN |
| MongoDB | [Cursa](https://cursa.app/pt/curso-gratuito/aprenda-sobre-banco-de-dados-mongodb-bgia), [Hora de Codar](https://horadecodar.com.br/2021/09/12/curso-de-mongodb-gratuito-aprenda-o-basico-de-nosql/), [MongoDB University](https://learn.mongodb.com/courses/vector-search-fundamentals) | PT / EN |
| dbt | [dbt Learn · dbt Fundamentals](https://learn.getdbt.com) | EN |
| Airflow | [Astronomer Academy](https://academy.astronomer.io/) | EN |
| Graph RAG | [DeepLearning.AI · Knowledge Graphs for RAG](https://www.deeplearning.ai/short-courses/knowledge-graphs-rag), [GraphAcademy · GraphRAG for Python](https://graphacademy.neo4j.com/courses/genai-graphrag-python/) | EN |

A lista completa, semana a semana, fica no [painel interativo](https://marcustessaro.github.io/guia-engenharia-dados/).

## Exemplos

A pasta [`exemplos/`](exemplos/) tem scripts para praticar:

- `teste_bibliotecas.py`: confere se o ambiente Python está funcionando
- `exemplo_sqlserver.py`: lê dados do SQL Server com pandas e gera um gráfico (ponto de partida da semana 3)
- `exemplo_pyspark.py`: Spark local com agregações (trilha complementar)

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```
