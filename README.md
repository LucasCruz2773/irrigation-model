# Análise de Irrigação Agrícola

Projeto de análise e predição de área irrigada a partir das horas de irrigação, utilizando regressão linear e uma API REST para servir o modelo treinado.

## Sobre o projeto

O repositório contém:

- **Análise exploratória** dos dados de irrigação (EDA)
- **Modelo de regressão linear** (scikit-learn) para prever área irrigada com base nas horas de irrigação
- **API REST** (FastAPI) que expõe o modelo via endpoint `/predict`

## Estrutura do projeto

```
agricultural-irrigation-analysis/
├── agricultural_irrigation.ipynb   # Notebook com EDA, treino e export do modelo
├── api_irrigation.py               # API FastAPI para predição
├── irrigation_model.pkl            # Modelo treinado (gerado pelo notebook)
├── datasets/
│   └── irrigation_data.csv         # Dados de horas x área irrigada
├── Pipfile / Pipfile.lock          # Dependências (Pipenv)
└── README.md
```

## Dataset

- **Arquivo:** `datasets/irrigation_data.csv`
- **Colunas:**
  - **Horas de Irrigação** — horas de irrigação
  - **Área Irrigada** — área irrigada correspondente
  - **Área Irrigada por Ângulo** — área irrigada por ângulo
- **Registros:** 299 linhas

## Pré-requisitos

- Python 3.11
- Pipenv (recomendado) ou pip

## Instalação

```bash
# Clone o repositório (se ainda não tiver)
git clone <url-do-repositorio>
cd agricultural-irrigation-analysis

# Instale as dependências com Pipenv
pipenv install
```

## Como usar

### 1. Treinar o modelo (opcional)

Abra o notebook `agricultural_irrigation.ipynb` e execute todas as células. Isso irá:

- Carregar e explorar os dados
- Treinar o modelo de regressão linear
- Salvar o modelo em `irrigation_model.pkl`

**Importante:** a API espera o arquivo `irrigation_model.pkl` na raiz do projeto. Se não existir, execute o notebook primeiro.

### 2. Subir a API

```bash
pipenv run uvicorn api_irrigation:app --reload
```

A API estará disponível em `http://127.0.0.1:8000`. Documentação interativa: `http://127.0.0.1:8000/docs`.

### 3. Fazer uma predição

**Endpoint:** `POST /predict`

**Body (JSON):**

```json
{
  "irrigation_hours": 10
}
```

**Exemplo com curl:**

```bash
curl -X POST "http://127.0.0.1:8000/predict" -H "Content-Type: application/json" -d "{\"irrigation_hours\": 10}"
```

**Resposta exemplo:**

```json
{
  "area_irrigated": [666]
}
```

## Tecnologias

- **Python 3.11**
- **scikit-learn** — modelo de regressão linear
- **pandas** — manipulação de dados
- **FastAPI** — API REST
- **uvicorn** — servidor ASGI
- **Pydantic** — validação do body da requisição
- **joblib** — serialização do modelo
- **matplotlib / seaborn** — visualizações no notebook
- **scipy / statsmodels** — análises estatísticas no notebook

## Licença

Este projeto é de uso educacional (Trilha IA / Rocketseat).
