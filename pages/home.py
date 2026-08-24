import dash
from dash import html
import dash_bootstrap_components as dbc

dash.register_page(__name__, path='/', name='Quem sou eu', order=0)

layout = dbc.Container(
    dbc.Row(
        [
            dbc.Col(
                html.Div(
                    [
                        html.Img(src="assets/images/foto.png", className="profile-photo mb-3"),
                        html.Span("Engenheiro de Software", className="badge-role mb-4"),
                        html.Div(
                            [
                                html.A(
                                    [html.I(className="bi bi-linkedin me-2"), "LinkedIn"],
                                    href="https://www.linkedin.com/in/antonio-neto-2231b7357/",
                                    target="_blank",
                                    className="social-btn linkedin-btn",
                                ),
                                html.A(
                                    [html.I(className="devicon-github-original me-2"), "GitHub"],
                                    href="https://github.com/AntonioNeto18",
                                    target="_blank",
                                    className="social-btn github-btn",
                                ),
                            ],
                            className="d-flex gap-3",
                        ),
                    ],
                    className="d-flex flex-column align-items-center text-center",
                ),
                xs=12, md=5,
                className="d-flex justify-content-center mb-5 mb-md-0",
            ),
            dbc.Col(
                html.Div(
                    [
                        html.H1("Olá, eu sou o Antônio! 👋", className="display-5 fw-bold mb-3"),
                        html.P(
                            "Estudante de Engenharia de Software na FIAP, apaixonado por transformar problemas reais em soluções digitais. Trabalho principalmente com Java, Python e JavaScript, sempre buscando escrever código limpo e criar interfaces que unam boa experiência de uso e performance.",
                            className="lead text-muted",
                        ),
                    ],
                    className="px-md-4",
                ),
                xs=12, md=7,
                className="d-flex flex-column justify-content-center",
            ),
        ],
        className="align-items-center",
        style={"minHeight": "calc(100vh - 150px)"},
    ),
    className="py-5",
)