from collections import Counter
from datetime import date

import dash
from dash import dcc, html
import dash_bootstrap_components as dbc
import plotly.graph_objects as go

import statistics

from utils.vagas import (
    NAO_INFORMADO,
    estatisticas_salario,
    filtrar_vagas,
    intervalo_datas,
    load_vagas,
    opcoes_dropdown,
    opcoes_stack,
    wilson_ci,
)

dash.register_page(__name__, path='/analise', name='Análise', order=3)

VAGAS = load_vagas()
TOTAL_VAGAS = len(VAGAS)
SIM_TOTAL = sum(1 for v in VAGAS if v["interesse"])
NAO_TOTAL = TOTAL_VAGAS - SIM_TOTAL
COM_DATA = sum(1 for v in VAGAS if v["data"] is not None)
COM_SALARIO = sum(1 for v in VAGAS if v["salario_raw"] and v["salario_raw"] != NAO_INFORMADO)
DATA_MIN, DATA_MAX = intervalo_datas(VAGAS)

OPCOES_ORIGEM = opcoes_dropdown(VAGAS, "origem")
OPCOES_FORMATO = opcoes_dropdown(VAGAS, "formato")
OPCOES_CIDADE = opcoes_dropdown(VAGAS, "cidade")
OPCOES_SENIORIDADE = opcoes_dropdown(VAGAS, "senioridade")
OPCOES_STACK = opcoes_stack(VAGAS)

SIM_COLOR = "#00bc8c"
NAO_COLOR = "#e74c3c"
SALARIO_COLOR = "#3498db"


def _fmt_moeda(valor):
    return f"R$ {valor:,.0f}".replace(",", ".")

TEMPLATE_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#dee2e6"),
    margin=dict(l=10, r=10, t=50, b=10),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    height=380,
)


# ---------------------------------------------------------------------------
# Estatísticas para a conclusão (calculadas sobre a base completa, sem filtro)
# ---------------------------------------------------------------------------

def _taxa(vagas_subset):
    n = len(vagas_subset)
    sim = sum(1 for v in vagas_subset if v["interesse"])
    return sim, n, (sim / n * 100 if n else 0.0)


def _taxa_por(campo, valor):
    return _taxa([v for v in VAGAS if v[campo] == valor])


def _taxa_por_stack(tech):
    return _taxa([v for v in VAGAS if tech in v["stack"]])


IC_BAIXO, IC_ALTO = wilson_ci(SIM_TOTAL, TOTAL_VAGAS)
PCT_SIM = SIM_TOTAL / TOTAL_VAGAS * 100 if TOTAL_VAGAS else 0.0

SIM_REMOTO, N_REMOTO, PCT_REMOTO = _taxa_por("formato", "Remoto")
SIM_HIBRIDO, N_HIBRIDO, PCT_HIBRIDO = _taxa_por("formato", "Híbrido")
SIM_PRESENCIAL, N_PRESENCIAL, PCT_PRESENCIAL = _taxa_por("formato", "Presencial")

SIM_INDEED, N_INDEED, PCT_INDEED = _taxa_por("origem", "Indeed")

SIM_PHP, N_PHP, PCT_PHP = _taxa_por_stack("PHP")
SIM_NODE, N_NODE, PCT_NODE = _taxa_por_stack("Node.js")
SIM_PYTHON, N_PYTHON, PCT_PYTHON = _taxa_por_stack("Python")
SIM_PG, N_PG, PCT_PG = _taxa_por_stack("PostgreSQL")

_MOTIVOS_TOTAL = Counter(m for v in VAGAS for m in v["motivo"])
MOTIVO_TOP, MOTIVO_TOP_QTD = _MOTIVOS_TOTAL.most_common(1)[0] if _MOTIVOS_TOTAL else ("—", 0)


# ---------------------------------------------------------------------------
# Componentes
# ---------------------------------------------------------------------------

def section_title(icon, text):
    return html.Div(
        [
            html.I(className=f"bi {icon} me-2"),
            html.Span(text),
        ],
        className="section-title",
    )


def kpi_card(icon, value_id, label, color=None):
    return dbc.Col(
        dbc.Card(
            dbc.CardBody(
                [
                    html.I(className=f"bi {icon} kpi-icon mb-2", style={"color": color} if color else {}),
                    html.Div(id=value_id, className="kpi-value"),
                    html.Div(label, className="kpi-label"),
                ],
                className="text-center",
            ),
            className="qual-card h-100",
        ),
        xs=6, md=3,
        className="mb-3",
    )


filtros = dbc.Card(
    dbc.CardBody(
        [
            section_title("bi-funnel-fill", "Filtros"),
            dbc.Row(
                [
                    dbc.Col(
                        [
                            html.Label("Origem da vaga", className="filter-label"),
                            dcc.Dropdown(id="filtro-origem", options=OPCOES_ORIGEM, multi=True, placeholder="Todas"),
                        ],
                        xs=12, md=6, lg=4, className="mb-3",
                    ),
                    dbc.Col(
                        [
                            html.Label("Formato", className="filter-label"),
                            dcc.Dropdown(id="filtro-formato", options=OPCOES_FORMATO, multi=True, placeholder="Todos"),
                        ],
                        xs=12, md=6, lg=4, className="mb-3",
                    ),
                    dbc.Col(
                        [
                            html.Label("Localização", className="filter-label"),
                            dcc.Dropdown(id="filtro-cidade", options=OPCOES_CIDADE, multi=True, placeholder="Todas"),
                        ],
                        xs=12, md=6, lg=4, className="mb-3",
                    ),
                    dbc.Col(
                        [
                            html.Label("Senioridade", className="filter-label"),
                            dcc.Dropdown(id="filtro-senioridade", options=OPCOES_SENIORIDADE, multi=True, placeholder="Todas"),
                        ],
                        xs=12, md=6, lg=4, className="mb-3",
                    ),
                    dbc.Col(
                        [
                            html.Label("Stack / Tecnologia", className="filter-label"),
                            dcc.Dropdown(id="filtro-stack", options=OPCOES_STACK, multi=True, placeholder="Todas"),
                        ],
                        xs=12, md=6, lg=4, className="mb-3",
                    ),
                    dbc.Col(
                        [
                            html.Label("Período (data de abertura)", className="filter-label"),
                            dcc.DatePickerRange(
                                id="filtro-data",
                                min_date_allowed=DATA_MIN,
                                max_date_allowed=DATA_MAX,
                                start_date=DATA_MIN,
                                end_date=DATA_MAX,
                                display_format="DD/MM/YYYY",
                            ),
                        ],
                        xs=12, md=6, lg=4, className="mb-3",
                    ),
                ]
            ),
            html.Div(
                f"Apenas {COM_DATA} de {TOTAL_VAGAS} vagas têm data de abertura registrada — "
                "ao estreitar o período, vagas sem data ficam de fora.",
                className="text-muted small mb-3",
            ),
            dbc.Button(
                [html.I(className="bi bi-x-circle me-1"), "Limpar filtros"],
                id="btn-limpar-filtros",
                color="secondary",
                outline=True,
                size="sm",
            ),
        ]
    ),
    className="qual-card mb-4",
)

kpis = dbc.Row(
    [
        kpi_card("bi-briefcase-fill", "kpi-total", "Vagas analisadas"),
        kpi_card("bi-hand-thumbs-up-fill", "kpi-sim", "Tive interesse", color=SIM_COLOR),
        kpi_card("bi-hand-thumbs-down-fill", "kpi-nao", "Não tive interesse", color=NAO_COLOR),
        kpi_card("bi-graph-up", "kpi-ic", "Taxa de interesse (IC 95%)"),
    ],
    className="mb-4",
)

graficos = html.Div(
    [
        section_title("bi-bar-chart-fill", "Visão geral"),
        dbc.Row(
            [
                dbc.Col(dcc.Graph(id="grafico-interesse", config={"displayModeBar": False}), xs=12, lg=5, className="mb-3"),
                dbc.Col(dcc.Graph(id="grafico-formato", config={"displayModeBar": False}), xs=12, lg=7, className="mb-3"),
            ]
        ),
        dbc.Row(
            [
                dbc.Col(dcc.Graph(id="grafico-origem", config={"displayModeBar": False}), xs=12, lg=6, className="mb-3"),
                dbc.Col(dcc.Graph(id="grafico-stack", config={"displayModeBar": False}), xs=12, lg=6, className="mb-3"),
            ]
        ),
        dbc.Row(
            [
                dbc.Col(dcc.Graph(id="grafico-motivos", config={"displayModeBar": False}), xs=12, className="mb-3"),
            ]
        ),
    ],
    className="mb-5",
)

salario_kpis = dbc.Row(
    [
        kpi_card("bi-cash-stack", "kpi-sal-media", "Salário médio", color=SALARIO_COLOR),
        kpi_card("bi-bar-chart-line", "kpi-sal-mediana", "Salário mediano", color=SALARIO_COLOR),
        kpi_card("bi-arrows-expand", "kpi-sal-faixa", "Faixa (mín–máx)", color=SALARIO_COLOR),
        kpi_card("bi-clipboard-data", "kpi-sal-n", "Vagas com salário informado"),
    ],
    className="mb-3",
)

salario_secao = html.Div(
    [
        section_title("bi-cash-coin", "Faixa salarial"),
        html.Div(
            f"Apenas {COM_SALARIO} de {TOTAL_VAGAS} vagas informam salário — os números e o boxplot abaixo "
            "servem como referência, não como amostra estatisticamente robusta.",
            className="text-muted small mb-3",
        ),
        salario_kpis,
        dbc.Row(
            [
                dbc.Col(dcc.Graph(id="grafico-salario", config={"displayModeBar": False}), xs=12, className="mb-3"),
            ]
        ),
    ],
    className="mb-5",
)

conclusao = dbc.Card(
    dbc.CardBody(
        [
            section_title("bi-lightbulb-fill", "Conclusão do estudo"),
            html.P(
                f"Das {TOTAL_VAGAS} vagas de Backend Júnior/Estágio que avaliei, tive interesse em {SIM_TOTAL} "
                f"({PCT_SIM:.1f}%). Como a amostra ainda é pequena, o intervalo de confiança de 95% para essa taxa "
                f"é largo — entre {IC_BAIXO * 100:.1f}% e {IC_ALTO * 100:.1f}% —, então esse percentual deve ser "
                "lido como uma tendência, não um número definitivo."
            ),
            html.Ul(
                [
                    html.Li([
                        html.Strong("Formato é o que mais pesa: "),
                        f"vagas remotas têm {PCT_REMOTO:.0f}% de taxa de interesse ({SIM_REMOTO}/{N_REMOTO}), "
                        f"contra {PCT_HIBRIDO:.0f}% no híbrido ({SIM_HIBRIDO}/{N_HIBRIDO}) e apenas "
                        f"{PCT_PRESENCIAL:.0f}% no presencial ({SIM_PRESENCIAL}/{N_PRESENCIAL}).",
                    ]),
                    html.Li([
                        html.Strong("Indeed é o melhor canal: "),
                        f"concentra {N_INDEED} das {TOTAL_VAGAS} vagas coletadas e tem taxa de interesse de "
                        f"{PCT_INDEED:.0f}% ({SIM_INDEED}/{N_INDEED}), acima da média geral.",
                    ]),
                    html.Li([
                        html.Strong("Stack tem sinal forte: "),
                        f"vagas com PHP têm taxa de interesse baixíssima ({PCT_PHP:.0f}%, {SIM_PHP}/{N_PHP}), "
                        f"enquanto Node.js ({PCT_NODE:.0f}%, {SIM_NODE}/{N_NODE}), Python "
                        f"({PCT_PYTHON:.0f}%, {SIM_PYTHON}/{N_PYTHON}) e PostgreSQL "
                        f"({PCT_PG:.0f}%, {SIM_PG}/{N_PG}) aparecem bem mais entre as vagas de interesse.",
                    ]),
                    html.Li([
                        html.Strong(f"{MOTIVO_TOP} é o critério mais decisivo: "),
                        f"foi citado {MOTIVO_TOP_QTD} vezes como motivo — tanto para atrair quanto para descartar "
                        "vagas —, mais do que qualquer outro fator.",
                    ]),
                    html.Li([
                        html.Strong("Salário ainda é um ponto cego: "),
                        f"só {COM_SALARIO} das {TOTAL_VAGAS} vagas informam o valor, o que não é suficiente para "
                        "tirar conclusões sobre faixa salarial.",
                    ]),
                ],
                className="mb-0",
            ),
        ]
    ),
    className="qual-card",
)

layout = dbc.Container(
    [
        html.H1("Estudo de Mercado — Vagas Backend Jr/Estágio", className="mb-2"),
        html.P(
            f"Análise de {TOTAL_VAGAS} vagas de Backend Júnior/Estágio que avaliei, coletadas em diferentes "
            "plataformas de emprego. Use os filtros abaixo para explorar por origem, formato, localização, "
            "senioridade, stack e período.",
            className="lead text-muted mb-4",
        ),
        filtros,
        kpis,
        graficos,
        salario_secao,
        conclusao,
    ],
    className="py-5",
)

def _fig_vazio(titulo):
    fig = go.Figure()
    fig.update_layout(
        **TEMPLATE_LAYOUT,
        title=titulo,
        annotations=[dict(text="Nenhuma vaga encontrada para este filtro", showarrow=False, font=dict(size=14))],
    )
    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False)
    return fig


def _fig_pizza_interesse(sim, nao):
    if sim + nao == 0:
        return _fig_vazio("Interesse nas vagas")
    fig = go.Figure(
        go.Pie(
            labels=["Tive interesse", "Não tive interesse"],
            values=[sim, nao],
            hole=0.5,
            marker=dict(colors=[SIM_COLOR, NAO_COLOR]),
            textinfo="value+percent",
        )
    )
    fig.update_layout(**TEMPLATE_LAYOUT, title="Interesse nas vagas")
    return fig


def _fig_grupo(vagas, campo, titulo_eixo):
    if not vagas:
        return _fig_vazio(f"Interesse por {titulo_eixo}")
    contagem_sim = Counter(v[campo] for v in vagas if v["interesse"])
    contagem_nao = Counter(v[campo] for v in vagas if not v["interesse"])
    categorias = sorted(
        set(v[campo] for v in vagas),
        key=lambda c: contagem_sim.get(c, 0) + contagem_nao.get(c, 0),
        reverse=True,
    )
    fig = go.Figure(
        [
            go.Bar(name="Tive interesse", x=categorias, y=[contagem_sim.get(c, 0) for c in categorias], marker_color=SIM_COLOR),
            go.Bar(name="Não tive interesse", x=categorias, y=[contagem_nao.get(c, 0) for c in categorias], marker_color=NAO_COLOR),
        ]
    )
    fig.update_layout(**TEMPLATE_LAYOUT, title=f"Interesse por {titulo_eixo}", barmode="group")
    return fig


def _fig_stack(vagas, top_n=8):
    if not vagas:
        return _fig_vazio("Tecnologias mais frequentes")
    contagem_total = Counter(tech for v in vagas for tech in v["stack"])
    top = [tech for tech, _ in contagem_total.most_common(top_n)]
    contagem_sim = Counter(tech for v in vagas if v["interesse"] for tech in v["stack"])
    contagem_nao = Counter(tech for v in vagas if not v["interesse"] for tech in v["stack"])
    fig = go.Figure(
        [
            go.Bar(name="Tive interesse", y=top, x=[contagem_sim.get(t, 0) for t in top], orientation="h", marker_color=SIM_COLOR),
            go.Bar(name="Não tive interesse", y=top, x=[contagem_nao.get(t, 0) for t in top], orientation="h", marker_color=NAO_COLOR),
        ]
    )
    fig.update_layout(**TEMPLATE_LAYOUT, title="Tecnologias mais frequentes", barmode="group", yaxis=dict(autorange="reversed"))
    return fig


def _fig_motivos(vagas):
    if not vagas:
        return _fig_vazio("Principais motivos citados")
    contagem_sim = Counter(m for v in vagas if v["interesse"] for m in v["motivo"])
    contagem_nao = Counter(m for v in vagas if not v["interesse"] for m in v["motivo"])
    categorias = sorted(
        set(contagem_sim) | set(contagem_nao),
        key=lambda c: contagem_sim.get(c, 0) + contagem_nao.get(c, 0),
        reverse=True,
    )
    fig = go.Figure(
        [
            go.Bar(name="Motivo de interesse", y=categorias, x=[contagem_sim.get(c, 0) for c in categorias], orientation="h", marker_color=SIM_COLOR),
            go.Bar(name="Motivo de desinteresse", y=categorias, x=[contagem_nao.get(c, 0) for c in categorias], orientation="h", marker_color=NAO_COLOR),
        ]
    )
    fig.update_layout(**TEMPLATE_LAYOUT, title="Principais motivos citados", barmode="group", yaxis=dict(autorange="reversed"))
    return fig


def _fig_salario(vagas):
    grupos = {}
    for v in vagas:
        if v["salario"] is not None:
            grupos.setdefault(v["senioridade"], []).append(v["salario"])

    if not grupos:
        return _fig_vazio("Distribuição salarial")

    categorias = sorted(grupos, key=lambda c: statistics.median(grupos[c]))
    fig = go.Figure(
        [
            go.Box(
                y=grupos[cat],
                name=cat,
                marker_color=SALARIO_COLOR,
                boxpoints="all",
                jitter=0.4,
                pointpos=0,
            )
            for cat in categorias
        ]
    )
    fig.update_layout(
        **TEMPLATE_LAYOUT,
        title="Distribuição salarial por senioridade",
        yaxis_title="Salário (R$)",
        showlegend=False,
    )
    return fig


# ---------------------------------------------------------------------------
# Callbacks
# ---------------------------------------------------------------------------

@dash.callback(
    dash.Output("kpi-total", "children"),
    dash.Output("kpi-sim", "children"),
    dash.Output("kpi-nao", "children"),
    dash.Output("kpi-ic", "children"),
    dash.Output("grafico-interesse", "figure"),
    dash.Output("grafico-formato", "figure"),
    dash.Output("grafico-origem", "figure"),
    dash.Output("grafico-stack", "figure"),
    dash.Output("grafico-motivos", "figure"),
    dash.Output("kpi-sal-media", "children"),
    dash.Output("kpi-sal-mediana", "children"),
    dash.Output("kpi-sal-faixa", "children"),
    dash.Output("kpi-sal-n", "children"),
    dash.Output("grafico-salario", "figure"),
    dash.Input("filtro-origem", "value"),
    dash.Input("filtro-formato", "value"),
    dash.Input("filtro-cidade", "value"),
    dash.Input("filtro-senioridade", "value"),
    dash.Input("filtro-stack", "value"),
    dash.Input("filtro-data", "start_date"),
    dash.Input("filtro-data", "end_date"),
)
def atualizar_dashboard(origem, formato, cidade, senioridade, stack, data_ini, data_fim):
    ini = date.fromisoformat(data_ini) if data_ini else None
    fim = date.fromisoformat(data_fim) if data_fim else None
    periodo_restrito = (ini, fim) != (DATA_MIN, DATA_MAX)

    filtradas = filtrar_vagas(
        VAGAS, origem, formato, cidade, senioridade, stack,
        data_ini=ini if periodo_restrito else None,
        data_fim=fim if periodo_restrito else None,
    )

    n = len(filtradas)
    sim = sum(1 for v in filtradas if v["interesse"])
    nao = n - sim

    if n == 0:
        kpi_total, kpi_sim, kpi_nao = "0", "0", "0"
        kpi_ic = "Sem dados para este filtro"
    else:
        pct_sim = sim / n * 100
        baixo, alto = wilson_ci(sim, n)
        kpi_total = str(n)
        kpi_sim = f"{sim} ({pct_sim:.0f}%)"
        kpi_nao = f"{nao} ({100 - pct_sim:.0f}%)"
        kpi_ic = f"{pct_sim:.1f}% (IC 95%: {baixo * 100:.1f}%–{alto * 100:.1f}%)"

    sal = estatisticas_salario(filtradas)
    if sal["n"] == 0:
        kpi_sal_media = kpi_sal_mediana = kpi_sal_faixa = "—"
    else:
        kpi_sal_media = _fmt_moeda(sal["media"])
        kpi_sal_mediana = _fmt_moeda(sal["mediana"])
        kpi_sal_faixa = f"{_fmt_moeda(sal['minimo'])} – {_fmt_moeda(sal['maximo'])}"
    kpi_sal_n = str(sal["n"])

    return (
        kpi_total, kpi_sim, kpi_nao, kpi_ic,
        _fig_pizza_interesse(sim, nao),
        _fig_grupo(filtradas, "formato", "Formato"),
        _fig_grupo(filtradas, "origem", "Origem da vaga"),
        _fig_stack(filtradas),
        _fig_motivos(filtradas),
        kpi_sal_media, kpi_sal_mediana, kpi_sal_faixa, kpi_sal_n,
        _fig_salario(filtradas),
    )


@dash.callback(
    dash.Output("filtro-origem", "value"),
    dash.Output("filtro-formato", "value"),
    dash.Output("filtro-cidade", "value"),
    dash.Output("filtro-senioridade", "value"),
    dash.Output("filtro-stack", "value"),
    dash.Output("filtro-data", "start_date"),
    dash.Output("filtro-data", "end_date"),
    dash.Input("btn-limpar-filtros", "n_clicks"),
    prevent_initial_call=True,
)
def limpar_filtros(n_clicks):
    return None, None, None, None, None, DATA_MIN, DATA_MAX
