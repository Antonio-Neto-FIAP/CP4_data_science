from dash import html
import dash_bootstrap_components as dbc

footer = html.Footer(
    dbc.Container(
        html.P(
            f"© Todos os direitos reservados.",
            className="text-center text-muted small mb-0 py-3"
        ), 
        fluid=False
    ),
    className="mt-auto border-top"
)