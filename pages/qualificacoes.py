import dash
from dash import html
import dash_bootstrap_components as dbc

dash.register_page(__name__, path='/qualificacoes', name='Qualificações', order=1)

FORMACAO = [
    {
        "curso": "Engenharia de software - Bacharelado",
        "instituicao": "FIAP",
        "periodo": "2025 — 2029",
        "descricao": "Formação com foco em desenvolvimento de software, arquitetura de sistemas e engenharia de soluções."
    },
]

CURSOS = [
    {
        "nome": "Learn to Program",
        "instituicao": "FIAP",
        "periodo": "2025",
        "carga_horaria": "60h",
        "link": "https://drive.google.com/file/d/1G2ypbNuj9wduZ3SJJaIwQQ3lIUDvWmCT/view?usp=sharing",
    },
    {
        "nome": "Java Development",
        "instituicao": "FIAP",
        "periodo": "2026",
        "carga_horaria": "60h",
        "link": "https://drive.google.com/file/d/1LMj9oDZ-5o98zfhLF1D-RMtmYGXM-sbP/view?usp=sharing",
    },
    {
        "nome": "Java - Listas e Coleções de dados",
        "instituicao": "ALURA",
        "periodo": "2026",
        "carga_horaria": "8h",
        "link": "https://drive.google.com/file/d/15CWLXAXqZaxJiYqtpN__RYyiDjgitP71/view?usp=sharing",
    },
    {
        "nome": "Java - Orientação a Objetos",
        "instituicao": "ALURA",
        "periodo": "2026",
        "carga_horaria": "10h",
        "link": "https://drive.google.com/file/d/127TtD2vtBEdHj3PVTKzRp6pATczaPMXk/view?usp=sharing",
    },
    {
        "nome": "Java - Consumo de API, gravando arquivos e lidando com erros",
        "instituicao": "ALURA",
        "periodo": "2026",
        "carga_horaria": "10h",
        "link": "https://drive.google.com/file/d/1OYc7l6dMtfKOaP4Dl8OXNgKJ9YOqb0ce/view?usp=sharing",
    },
    {
        "nome": "Java - Lambdas, streams e Spring Framework",
        "instituicao": "ALURA",
        "periodo": "2026",
        "carga_horaria": "14h",
        "link": "https://drive.google.com/file/d/1W__85P9gztCGk-L-1vJxtks1nIla2YGx/view?usp=sharing",
    },
    {
        "nome": "Java - Persistência de dados e consultas com Spring Data JPA",
        "instituicao": "ALURA",
        "periodo": "2026",
        "carga_horaria": "16h",
        "link": "https://drive.google.com/file/d/1s2C5L-nBCk5fyMJ58gX6VAAQzDGOO0Oh/view?usp=sharing",
    },
    {
        "nome": "Java - Criando sua primeira aplicação",
        "instituicao": "ALURA",
        "periodo": "2026",
        "carga_horaria": "8h",
        "link": "https://drive.google.com/file/d/10A67-etJPxfoQxKvPhZX69aL9ojPXCmG/view?usp=sharing",
    }
]

EXPERIENCIAS = [
    {
        "titulo": "Landing Page para fotógrafo",
        "tipo": "Freelance",
        "periodo": "2025",
        "descricao": "Projeto de uma landing page simples, com design moderno e responsivo, feito com HTML, CSS e JavaScript, com o objetivo de divulgar o trabalho do fotografo Diego Almeida.",
        "link": "https://landing-page-fotografo.vercel.app/"
    },
    {
        "titulo": "Desafio Backend Itaú",
        "tipo": "Acadêmico",
        "periodo": "2026",
        "descricao": "API REST desenvolvida em Java com Spring Boot para registro de transações financeiras e cálculo de estatísticas em tempo real, considerando apenas os últimos 60 segundos, seguindo as regras do desafio técnico do Itaú.",
        "link": "https://github.com/AntonioNeto18/Desafio-itau-java"
    },
    {
        "titulo": "Lista de Tarefas",
        "tipo": "Acadêmico",
        "periodo": "2026",
        "descricao": "Aplicação full stack de lista de tarefas desenvolvida para estudos, utilizando React no frontend e Java com Spring Boot no backend. Permite criar, listar, editar, concluir e excluir tarefas, com toda a aplicação containerizada usando Docker.",
        "link": "https://github.com/AntonioNeto18/todo-list"
    },
    {
        "titulo": "Gerenciamento de Produtos",
        "tipo": "Acadêmico",
        "periodo": "2026",
        "descricao": "Aplicação full stack de gerenciamento de produtos desenvolvida para estudos, utilizando React no frontend e Java com Spring Boot no backend. A API REST permite criar, listar produtos ativos, buscar por ID, atualizar e realizar remoção lógica (soft delete), com validações de regras de negócio e execução via Docker.",
        "link": "https://github.com/AntonioNeto18/gerenciamento-de-produtos-java"
    },
    {
        "titulo": "Dashboard de Produtividade de Obras",
        "tipo": "Acadêmico",
        "periodo": "2026",
        "descricao": "Dashboard interativo desenvolvido em Python com Streamlit para análise de produtividade em obras. A aplicação permite explorar dados de mão de obra, calcular métricas como média, mediana e dispersão do índice de produtividade (ip_d), além de visualizar gráficos como boxplots e comparações entre obras e grupos, auxiliando na identificação de padrões, estabilidade e eficiência operacional.",
        "link": "https://dashboardobras-lbpmnhui3szlkwhw49gkzg.streamlit.app/"
    }
]


def section_title(icon, text):
    return html.Div(
        [
            html.I(className=f"bi {icon} me-2"),
            html.Span(text),
        ],
        className="section-title",
    )


def formacao_card(item):
    return dbc.Card(
        dbc.CardBody(
            [
                html.H5(item["curso"], className="card-title mb-1"),
                html.Div(item["instituicao"], className="text-info fw-semibold mb-1"),
                html.Div(item["periodo"], className="text-muted small mb-2"),
                html.P(item["descricao"], className="mb-0 text-muted"),
            ]
        ),
        className="qual-card mb-3",
    )


def curso_card(item):
    return dbc.Col(
        dbc.Card(
            dbc.CardBody(
                [
                    html.H6(item["nome"], className="card-title mb-1"),
                    html.Div(item["instituicao"], className="text-info small mb-1"),
                    html.Div(
                        [
                            html.Span(item["periodo"], className="text-muted small me-3"),
                            html.Span(item["carga_horaria"], className="text-muted small"),
                        ],
                        className="mb-2",
                    ),
                    html.A(
                        [html.I(className="bi bi-patch-check-fill me-1"), "Ver certificado"],
                        href=item["link"],
                        target="_blank",
                        className="small",
                    ) if item.get("link") else None,
                ]
            ),
            className="qual-card h-100",
        ),
        xs=12, md=6,
        className="mb-3",
    )


def experiencia_card(item):
    return dbc.Card(
        dbc.CardBody(
            [
                html.H5(item["titulo"], className="card-title mb-1"),
                html.Div(item["tipo"], className="text-info fw-semibold mb-1"),
                html.Div(item["periodo"], className="text-muted small mb-2"),
                html.P(item["descricao"], className="mb-0 text-muted"),
                html.A(
                    [html.I(className="bi bi-link-45deg me-1"), "Acessar Projeto"],
                    href=item["link"],
                    target="_blank",
                    className="small",
                ) if item.get("link") else None,
            ]
        ),
        className="qual-card mb-3",
    )


layout = dbc.Container(
    [
        html.H1("Qualificações", className="mb-2"),
        html.P(
            "Minha formação acadêmica, cursos e experiências.",
            className="lead text-muted mb-5",
        ),

        section_title("bi-mortarboard-fill", "Formação Acadêmica"),
        html.Div([formacao_card(item) for item in FORMACAO], className="mb-5"),

        section_title("bi-journal-bookmark-fill", "Cursos"),
        dbc.Row([curso_card(item) for item in CURSOS], className="mb-5"),

        section_title("bi-mortarboard", "Experiências"),
        html.Div([experiencia_card(item) for item in EXPERIENCIAS], className="mb-5"),
    ],
    className="py-5",
)
