import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

CAPACIDADE_REQ_S = 50.0
NUMERADOR_MODELO = 1000.0
SLA_REFERENCIA_MS = 200.0


def calcular_latencia(carga_req_s: float):
    """Calcula T(x)=1000/(50-x) apenas no dominio operacional 0 <= x < 50."""
    if carga_req_s < 0:
        return None
    if carga_req_s >= CAPACIDADE_REQ_S:
        return None
    return NUMERADOR_MODELO / (CAPACIDADE_REQ_S - carga_req_s)


def classificar_operacao(carga_req_s: float) -> str:
    if carga_req_s >= CAPACIDADE_REQ_S:
        return "Fora do dominio operacional"
    if carga_req_s < 40:
        return "Normal"
    if carga_req_s < 45:
        return "Atencao"
    if np.isclose(carga_req_s, 45.0):
        return "Referencia"
    return "Critico"


def mensagem_decisao(carga_req_s: float, latencia_ms):
    status = classificar_operacao(carga_req_s)
    if status == "Fora do dominio operacional":
        return "A carga atingiu ou ultrapassou a fronteira operacional do modelo; a latencia nao deve ser calculada como valor fisico valido."
    if status == "Normal":
        return "Operacao confortavel: a carga esta abaixo de 40 req/s e distante da saturacao estimada."
    if status == "Atencao":
        return "Aproximando-se da referencia: a latencia cresce de forma nao linear e exige monitoramento."
    if status == "Referencia":
        return "A carga coincide com o limite de latencia de referencia adotado para a analise."
    return "Referencia excedida: a carga esta na regiao critica e pequenas variacoes podem elevar muito a latencia."


def criar_grafico(carga_selecionada: float, latencia_selecionada):
    cargas = np.linspace(0, 49.9, 500)
    latencias = NUMERADOR_MODELO / (CAPACIDADE_REQ_S - cargas)
    dados_observados = pd.DataFrame({
        "carga_req_s": [10, 20, 30, 35, 40, 45, 48],
        "latencia_observada_ms": [25, 33, 50, 67, 100, 200, 500],
    })

    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.plot(cargas, latencias, label="Modelo T(x)=1000/(50-x)", color="#1f77b4", linewidth=2)
    ax.scatter(
        dados_observados["carga_req_s"],
        dados_observados["latencia_observada_ms"],
        label="Pontos observados",
        color="#111111",
        s=45,
        zorder=3,
    )
    ax.axvspan(45, 50, color="#d62728", alpha=0.12, label="Regiao critica")
    ax.axvline(CAPACIDADE_REQ_S, color="#d62728", linestyle="--", linewidth=2, label="Assintota x=50")
    ax.axhline(SLA_REFERENCIA_MS, color="#ff7f0e", linestyle="--", linewidth=2, label="SLA de referencia 200 ms")

    if latencia_selecionada is not None:
        ax.scatter([carga_selecionada], [latencia_selecionada], color="#2ca02c", s=90, zorder=4, label="Carga selecionada")

    ax.set_title("Tempo de resposta da API em funcao da carga")
    ax.set_xlabel("Carga da API (req/s)")
    ax.set_ylabel("Tempo medio de resposta (ms)")
    ax.set_xlim(0, 50.5)
    ax.set_ylim(0, 1200)
    ax.grid(True, alpha=0.25)
    ax.legend(loc="upper left")
    return fig


st.set_page_config(page_title="Analise de Capacidade da API", layout="wide")
st.title("Analise de Capacidade e Latencia da API")
st.write(
    "Aplicacao academica para explorar o modelo T(x)=1000/(50-x), em que x representa "
    "a carga da API em requisicoes por segundo e T(x) representa a latencia media prevista em milissegundos."
)
st.info("SLA de referencia adotado: 200 ms. Esta e uma referencia academica para analise, nao um SLA comprovado da empresa.")

carga = st.slider(
    "Carga da API (req/s)",
    min_value=0.0,
    max_value=55.0,
    value=40.0,
    step=0.1,
    help="Valores iguais ou superiores a 50 req/s ficam fora do dominio operacional do modelo.",
)

latencia = calcular_latencia(carga)
status = classificar_operacao(carga)

col1, col2, col3 = st.columns(3)
col1.metric("Carga escolhida", f"{carga:.1f} req/s")
col2.metric("Tempo previsto", "Nao calculado" if latencia is None else f"{latencia:,.2f} ms")
col3.metric("Status operacional", status)

st.write(mensagem_decisao(carga, latencia))

if latencia is None:
    st.warning("A entrada atingiu ou ultrapassou 50 req/s. O modelo nao calcula latencia operacional valida nesse ponto.")
elif latencia > SLA_REFERENCIA_MS:
    st.error("A latencia prevista excede o limite de referencia adotado para a analise.")
elif np.isclose(latencia, SLA_REFERENCIA_MS):
    st.warning("A latencia prevista coincide com o limite de referencia adotado.")
else:
    st.success("A latencia prevista esta abaixo do limite de referencia adotado.")

st.pyplot(criar_grafico(carga, latencia), use_container_width=True)

with st.expander("Contexto academico e limitacoes"):
    st.write(
        "Para contextualizacao academica com o Challenge JOVI, considera-se uma API hipotetica "
        "pertencente a um ecossistema digital associado a solucao. Os dados de capacidade e latencia "
        "sao os fornecidos pelo enunciado da atividade e nao representam medicoes comprovadas da infraestrutura real da JOVI."
    )
    st.write(
        "O modelo usa apenas carga em req/s e latencia media. Uma decisao real exigiria p95/p99, CPU, memoria, I/O, rede, "
        "taxa de erro, banco de dados, payload e chamadas externas."
    )

