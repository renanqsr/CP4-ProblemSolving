# Checkpoint DPS API

Entrega academica para o Checkpoint 4 de Differentiated Problem Solving: limites, desempenho de APIs e Streamlit.

## Arquivos

- checkpoint.ipynb: notebook principal, relatorio tecnico e fonte de geracao da aplicacao.
- app.py: aplicacao Streamlit gerada pelo notebook.
- requirements.txt: dependencias necessarias.

## Instalar dependencias

```bash
pip install -r requirements.txt
```

## Executar o notebook

Abra o arquivo `checkpoint.ipynb` no Jupyter e execute `Run All`. Para executar por terminal:

```bash
jupyter nbconvert --execute --to notebook --inplace checkpoint.ipynb
```

## Executar o Streamlit

```bash
streamlit run app.py
```

## Observacao

O contexto JOVI e usado apenas como contextualizacao academica. Os dados de carga e latencia sao os fornecidos pelo enunciado da atividade e nao representam medicoes comprovadas da infraestrutura real da JOVI.

## Integrantes (1ESPV)

* **Renan Queiroz** - RM569077

* **Pedro Marques** - RM569307

* **Enzo Alves** - RM569665

* **Evandro Marcondes** - RM572473

* **Raphael de Oliveira** - RM571065
