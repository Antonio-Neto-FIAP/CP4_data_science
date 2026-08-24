import dash
from dash import Dash, html, page_container
import dash_bootstrap_components as dbc

import config

app = Dash(
    __name__,
    use_pages=True,
    external_stylesheets=[
        dbc.themes.DARKLY,
        "https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css",
        "https://cdn.jsdelivr.net/gh/devicons/devicon@latest/devicon.min.css",
        "https://cdn.jsdelivr.net/gh/AnnMarieW/dash-bootstrap-templates/dbc.min.css",
    ],
    title="Análise de Dados"
)

from components.header import header
from components.footer import footer

app.layout = html.Div(
    [
        header,
        html.Main(
            dbc.Container(page_container, fluid=False),
            className="flex-grow-1"
        ),
        footer
    ],
    className="d-flex flex-column min-vh-100"
)

server = app.server

if __name__ == "__main__":
    app.run(debug=config.DEBUG, host=config.HOST, port=config.PORT)