# SIA — System Architecture

## Overview

O **SIA (Sistema de Inteligência Acadêmica)** é um projeto de análise de dados desenvolvido para transformar os resultados das avaliações institucionais realizadas pelos alunos em dashboards analíticos para apoio à tomada de decisão da diretoria.

Os dados são exportados da plataforma de avaliação institucional em formato **CSV**, tratados por um pipeline de dados em **Python**, e posteriormente utilizados em **Power BI** para geração de visualizações analíticas.

---

# Architecture Overview

Fluxo geral do sistema:

```
Avaliação Institucional (Plataforma)
            ↓
      Exportação CSV
            ↓
      Pipeline ETL (Python / Pandas)
            ↓
      Dataset Tratado
            ↓
        Power BI
            ↓
Dashboard Analítico (SIA)
            ↓
Tomada de decisão da diretoria
```

---

# Data Pipeline

A pipeline de dados do SIA segue as seguintes etapas:

### 1. Data Ingestion

Recebimento dos arquivos CSV exportados da plataforma de avaliação institucional.

Local de armazenamento:

```
data/raw/
```

Os dados nessa etapa são considerados **dados brutos (raw data)** e não devem sofrer alterações.

---

### 2. Data Processing (ETL)

Os dados são processados utilizando **Python + Pandas**, onde são realizadas operações como:

* limpeza de dados
* padronização de colunas
* conversão das respostas da escala Likert
* remoção de valores inválidos
* preparação do dataset para análise

Script responsável:

```
scripts/etl_avaliacao.py
```

---

### 3. Processed Dataset

Após o tratamento, os dados são exportados para:

```
data/processed/
```

Esses dados são utilizados diretamente pelo Power BI.

---

# Data Model

As respostas dos questionários utilizam uma **escala Likert de 5 níveis**.

| Código | Resposta            | Valor Numérico |
| ------ | ------------------- | -------------- |
| A1     | Discordo totalmente | 1              |
| A2     | Discordo            | 2              |
| A3     | Indiferente         | 3              |
| A4     | Concordo            | 4              |
| A5     | Concordo totalmente | 5              |

A conversão para valores numéricos permite análises estatísticas como:

* média por disciplina
* média por docente
* distribuição de respostas
* tendências de avaliação

---

# Dashboard Layer

Os dados processados são consumidos pelo **Power BI**, onde são construídos dashboards analíticos contendo indicadores como:

* média de avaliação por disciplina
* média de avaliação por docente
* distribuição das respostas
* análise por pergunta do questionário
* indicadores de qualidade acadêmica

Essas visualizações permitem que a diretoria identifique rapidamente padrões e problemas no processo de ensino.

---

# Project Structure

Estrutura atual do projeto:

```
sia/
    data/
        raw/
        processed/

    scripts/
        etl_avaliacao.py

    dashboard/
        sia_dashboard.pbix

    docs/
        ARCHITECTURE.md
```

---

# Future Improvements

Possíveis evoluções do projeto:

* automatização do pipeline de ETL
* integração com banco de dados analítico
* atualização automática dos dashboards
* criação de indicadores institucionais históricos
* construção de um data warehouse acadêmico

---

# Technology Stack

Tecnologias utilizadas no projeto:

* **Python**
* **Pandas**
* **Power BI**
* **Git**

---

# Project Name

**SIA — Sistema de Inteligência Acadêmica**

Projeto desenvolvido para apoiar análises institucionais a partir de dados de avaliação acadêmica.
