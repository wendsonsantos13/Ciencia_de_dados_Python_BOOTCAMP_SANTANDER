# 📘 ETL com Pandas — Pipeline em Python

## Imersão Ciência de Dados com Python

Este projeto apresenta uma implementação profissional de um pipeline ETL (Extract, Transform, Load) utilizando Pandas, manipulação de JSON, tratamento robusto de erros e simulação de carga (PUT) para um sistema externo.

O objetivo é processar um conjunto de usuários, enriquecer os dados e salvar os resultados finais em JSON e CSV.

## 📥 1. Extract — Extração dos Dados

A extração é realizada a partir do arquivo users_mock.json, utilizando um carregamento robusto com validação de existência, estrutura e erros de leitura.

```python
df = pd.read_json("users_mock.json", encoding="utf-8")
```

--------------------------------------------------------------------------------------------------------

**Nesta etapa:**

- Verificamos a existência do arquivo.

- Validamos o formato JSON.

- Convertimos o conteúdo para um DataFrame Pandas, permitindo manipulações eficientes e seguras.

--------------------------------------------------------------------------------------------------------

## 🔄 2. Transform — Transformação dos Dados

As transformações aplicadas foram desenvolvidas para serem seguras, consistentes e totalmente automatizadas.

**✔ Personalização do campo news**

Cada usuário recebe um bloco de notícias personalizado com base no nome:


```python
df["news"] = df.apply(lambda row: [{
    "id": row.name + 1,
    "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/investments.svg",
    "description": mensagem_personalizada
}], axis=1)

✔ Mensagens personalizadas
messages = {
    "Silvia": "Silvia, você está administrando muito bem suas finanças...",
    "Elaine": "Elaine, sua organização financeira está exemplar...",
    "Girlayne": "Girlayne, sua reserva está saudável..."
}
```

Usuários não presentes no dicionário recebem uma mensagem padrão.

--------------------------------------------------------------------------------------------------------

**✔ Robustez adicional**

- Usuários sem o campo "name" recebem um nome padrão.

- Cada news recebe ID único baseado no índice da linha.

- Erros de transformação interrompem o pipeline com mensagens claras.

--------------------------------------------------------------------------------------------------------

## 📤 3. Load — Carga dos Dados

Nesta etapa, o pipeline simula chamadas PUT para atualização dos usuários em um sistema externo.

**✔ Simulação de carga**
```python
def update_user(user):
    print(f"Atualizando usuário ID={user.get('id')} ...")
    return True
```

Cada usuário é atualizado e o status é exibido.

--------------------------------------------------------------------------------------------------------

**✔ Salvamento da versão final**

JSON final:

```python
df.to_json("user_mock_final.json", orient="records", force_ascii=False, indent=2)
```

CSV final:

```python
df.to_csv("user_mock_final.csv", index=False)
```

--------------------------------------------------------------------------------------------------------

**📦 Arquivos Gerados no Projeto**

`users_mock.json` — dados brutos (Extract)

`user_mock_transfo`rmed.json — dados enriquecidos (Transform)

`user_mock_final.json` — saída final em JSON (Load)

`user_mock_final.csv` — saída final em CSV (Load)

--------------------------------------------------------------------------------------------------------

**📁 Estrutura de Pastas Recomendada**

```pgsql
📂 etl-pandas/
│── users_mock.json
│── user_mock_transformed.json
│── user_mock_final.json
│── user_mock_final.csv
│── etl_pandas.py
```

--------------------------------------------------------------------------------------------------------

## 🧪 Como Executar

**1. Pré-requisitos**

Python 3.10+

Biblioteca Pandas instalada:

pip install pandas

--------------------------------------------------------------------------------------------------------

**2. Executar a ETL**
```bash
python etl_pandas.py 
```

Saídas esperadas:

Logs detalhados de cada etapa do pipeline

Prévia do JSON transformado

Arquivos finais gerados no diretório

--------------------------------------------------------------------------------------------------------

## 🔁 O que é um Pipeline ETL?

**E**— Extract
Dados são extraídos de uma fonte (arquivo, API, DB).

**T** — Transform
Aplicam-se melhorias, enriquecimentos, padronizações e cálculos.

**L** — Load
Dados finalizados são enviados ou gravados em destinos diferentes.

Neste projeto, o Load foi simulado, mas totalmente compatível com futuras integrações reais.

## 🧰 Tecnologias Utilizadas

- Python

- Pandas

- JSON

**Manipulação de arquivos**

**Simulação de API (PUT)**

## ⭐ Conclusão

**A versão com Pandas tornou o pipeline:**

- Mais rápido

- Mais flexível

- Mais seguro

- Mais fácil de evoluir

**Apesar da simulação de carga, o pipeline ETL segue fielmente as fases:**
**Extract → Transform → Load.**