import dash
from dash import html
import dash_bootstrap_components as dbc

dash.register_page(__name__, path='/skills', name='Skills', order=2)

HARD_SKILLS = [
    {"skill": "HTML",        "icone": "devicon-html5-plain",          "nivel": 100},
    {"skill": "CSS",         "icone": "devicon-css3-plain",           "nivel": 100},
    {"skill": "JavaScript",  "icone": "devicon-javascript-plain",     "nivel": 100},
    {"skill": "React",       "icone": "devicon-react-original",       "nivel": 90},
    {"skill": "NodeJs",      "icone": "devicon-nodejs-plain",         "nivel": 100},
    {"skill": "Tailwind",    "icone": "devicon-tailwindcss-plain",    "nivel": 100},
    {"skill": "Python",      "icone": "devicon-python-plain",         "nivel": 80},
    {"skill": "Java",        "icone": "devicon-java-plain",           "nivel": 80},
    {"skill": "Spring Boot", "icone": "devicon-spring-plain",         "nivel": 75},
]

SOFT_SKILLS = [
    {"skill": "Comunicação", "icone": "bi-chat-dots-fill"},
    {"skill": "Trabalho em equipe", "icone": "bi-people-fill"},
    {"skill": "Resolução de problemas", "icone": "bi-lightbulb-fill"},
    {"skill": "Proatividade", "icone": "bi-lightning-charge-fill"},
]

# Devicon cobre logos de linguagens/frameworks/ferramentas. Para o que não
# existe lá (ex: "API Rest", que não é uma marca/ferramenta específica),
# mantemos um ícone do Bootstrap Icons como fallback.
TECNOLOGIAS = [
    {"skill": "Git", "icone": "devicon-git-plain"},
    {"skill": "Docker", "icone": "devicon-docker-plain"},
    {"skill": "VS Code", "icone": "devicon-vscode-plain"},
    {"skill": "Linux", "icone": "devicon-linux-plain"},
    {"skill": "PostgreSQL", "icone": "devicon-postgresql-plain"},
    {"skill": "API Rest", "icone": "bi-plug-fill"},
]


def icon_classes(icone):
    """Resolve a classe do ícone: Devicon (com cor da marca) ou Bootstrap Icons."""
    if icone.startswith("devicon-"):
        return f"{icone} colored"
    return f"bi {icone}"


def section_title(icon, text):
    return html.Div(
        [
            html.I(className=f"bi {icon} me-2"),
            html.Span(text),
        ],
        className="section-title",
    )


def hard_skill_card(item):
    return dbc.Col(
        dbc.Card(
            dbc.CardBody(
                [
                    html.Div(
                        [
                            html.I(className=f"{icon_classes(item['icone'])} skill-icon me-2"),
                            html.Span(item["skill"], className="fw-semibold flex-grow-1"),
                            html.Span(f"{item['nivel']}%", className="text-info small fw-semibold"),
                        ],
                        className="d-flex align-items-center mb-2",
                    ),
                    dbc.Progress(value=item["nivel"], color="success", style={"height": "8px"}),
                ]
            ),
            className="qual-card h-100",
        ),
        xs=12, md=6,
        className="mb-3",
    )


def chip_card(item):
    return dbc.Col(
        dbc.Card(
            dbc.CardBody(
                html.Div(
                    [
                        html.I(className=f"{icon_classes(item['icone'])} skill-icon-lg mb-2"),
                        html.Div(item["skill"], className="fw-semibold"),
                    ],
                    className="d-flex flex-column align-items-center text-center",
                )
            ),
            className="qual-card h-100",
        ),
        xs=6, sm=4, md=3,
        className="mb-3",
    )


layout = dbc.Container(
    [
        html.H1("Skills", className="mb-2"),
        html.P(
            "Minhas hard skills, soft skills e tecnologias.",
            className="lead text-muted mb-5",
        ),

        section_title("bi-cpu-fill", "Hard skills"),
        dbc.Row([hard_skill_card(item) for item in HARD_SKILLS], className="mb-5"),

        section_title("bi-people-fill", "Soft skills"),
        dbc.Row([chip_card(item) for item in SOFT_SKILLS], justify="center", className="mb-5"),

        section_title("bi-tools", "Tecnologias"),
        dbc.Row([chip_card(item) for item in TECNOLOGIAS], justify="center", className="mb-5"),
    ],
    className="py-5",
)
