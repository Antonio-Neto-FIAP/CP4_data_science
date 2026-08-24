from pydoc import html
import dash
import dash_bootstrap_components as dbc

def nav_links():
    """Gera links de navegação a partir das páginas registradas."""
    links = []
    for page in dash.page_registry.values():
        links.append(
            dbc.NavItem(
                dbc.NavLink(
                    page["name"],
                    href=page["relative_path"],
                    className="fw-bold",
                    active="exact"
                )
            )
        )
    return links

header = dbc.Navbar(
    dbc.Container(
        [
            dbc.NavbarBrand(
                "Antônio Neto",
                href="/",
                className="fw-bold"
            ),
            dbc.NavbarToggler(id="navbar-toggler", n_clicks=0),
            dbc.Collapse(
                dbc.Nav(nav_links(), navbar=True),
                id="navbar-collapse",
                navbar=True,
                is_open=False,
                style={"flexGrow": 1, "justifyContent": "flex-end", "display": "flex"},
            ),
        ],
        fluid=False,
        style={
            "display": "flex",
            "justifyContent": "space-between",
            "alignItems": "center",
            "width": "100%",
        },
    )
)

@dash.callback(
    dash.Output("navbar-collapse", "is_open"),
    dash.Input("navbar-toggler", "n_clicks"),
    dash.State("navbar-collapse", "is_open"),
    prevent_initial_call=True,
)
def toggle_navbar(n_clicks, is_open):
    return not is_open