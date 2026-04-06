from dash import dcc, html
import dash_bootstrap_components as dbc

TICKER_OPTIONS = [
    {"label": "Petrobrás (PETR4)", "value": "PETR4"},
    {"label": "Itaú (ITUB4)", "value": "ITUB4"},
    {"label": "Vale (VALE3)", "value": "VALE3"},
]

PERIOD_OPTIONS = [
    {"label": "Janeiro", "value": "2025-01-01|2025-01-31"},
    {"label": "Fevereiro", "value": "2025-02-01|2025-02-28"},
    {"label": "Março", "value": "2025-03-01|2025-03-31"},
    {"label": "Abril", "value": "2025-04-01|2025-04-30"},
    {"label": "Maio", "value": "2025-05-01|2025-05-31"},
    {"label": "Junho", "value": "2025-06-01|2025-06-30"},
    {"label": "Julho", "value": "2025-07-01|2025-07-31"},
    {"label": "Agosto", "value": "2025-08-01|2025-08-31"},
    {"label": "Setembro", "value": "2025-09-01|2025-09-30"},
    {"label": "Outubro", "value": "2025-10-01|2025-10-31"},
    {"label": "Novembro", "value": "2025-11-01|2025-11-30"},
    {"label": "Dezembro", "value": "2025-12-01|2025-12-31"},
    {"label": "1º Trimestre", "value": "2025-01-01|2025-03-31"},
    {"label": "2º Trimestre", "value": "2025-04-01|2025-06-30"},
    {"label": "3º Trimestre", "value": "2025-07-01|2025-09-30"},
    {"label": "4º Trimestre", "value": "2025-10-01|2025-12-31"},
    {"label": "Ano Completo (2025)", "value": "2025-01-01|2025-12-31"},
]

CHART_MODE_OPTIONS = [
    {"label": "Linha", "value": "line"},
    {"label": "Candlestick", "value": "candlestick"},
]

GRAPH_CONFIG = {"displayModeBar": True, "displaylogo": False, "locale": "pt-BR"}

DARK_BG = "#181825"
CARD_BG = "#1e1e2e"
BORDER = "#313244"
TEXT = "#cdd6f4"

CARD_STYLE = {
    "backgroundColor": CARD_BG,
    "border": f"1px solid {BORDER}",
    "borderRadius": "8px",
    "padding": "16px",
    "marginBottom": "16px",
}

layout = dbc.Container(
    fluid=True,
    style={"backgroundColor": DARK_BG, "minHeight": "100vh", "padding": "24px"},
    children=[
        # Header
        dbc.Row([
            dbc.Col([
                html.H2(
                    "Dashboard de Ações Brasileiras — 2025",
                    style={"color": TEXT, "fontWeight": "700", "marginBottom": "4px"},
                ),
                html.P(
                    "Petrobrás (PETR4) · Itaú (ITUB4) · Vale (VALE3)",
                    style={"color": "#a6adc8", "marginBottom": "0"},
                ),
            ])
        ], style={"marginBottom": "24px"}),

        # Controles
        dbc.Row([
            dbc.Col([
                html.Div(style=CARD_STYLE, children=[
                    dbc.Row([
                        dbc.Col([
                            html.Label("Período", style={"color": TEXT, "fontWeight": "600", "fontSize": "13px"}),
                            dcc.Dropdown(
                                id="period-dropdown",
                                options=PERIOD_OPTIONS,
                                value="2025-01-01|2025-12-31",
                                clearable=False,
                                style={"backgroundColor": "#313244", "color": TEXT, "border": "none"},
                                className="dark-dropdown",
                            ),
                        ], md=4),
                        dbc.Col([
                            html.Label("Ações (Gráficos Comparativos)", style={"color": TEXT, "fontWeight": "600", "fontSize": "13px"}),
                            dcc.Checklist(
                                id="ticker-checklist",
                                options=TICKER_OPTIONS,
                                value=["PETR4", "ITUB4", "VALE3"],
                                inline=True,
                                inputStyle={"marginRight": "6px", "marginLeft": "16px"},
                                labelStyle={"color": TEXT, "fontSize": "14px"},
                            ),
                        ], md=5),
                        dbc.Col([
                            html.Label("Ação Individual", style={"color": TEXT, "fontWeight": "600", "fontSize": "13px"}),
                            dcc.Dropdown(
                                id="single-ticker-dropdown",
                                options=TICKER_OPTIONS,
                                value="PETR4",
                                clearable=False,
                                style={"backgroundColor": "#313244", "border": "none"},
                                className="dark-dropdown",
                            ),
                        ], md=2),
                        dbc.Col([
                            html.Label("Tipo de Gráfico", style={"color": TEXT, "fontWeight": "600", "fontSize": "13px"}),
                            dcc.RadioItems(
                                id="chart-mode",
                                options=CHART_MODE_OPTIONS,
                                value="line",
                                inline=True,
                                inputStyle={"marginRight": "4px", "marginLeft": "12px"},
                                labelStyle={"color": TEXT, "fontSize": "14px"},
                            ),
                        ], md=1),
                    ]),
                ]),
            ])
        ]),

        # Cards de métricas
        dbc.Row(id="metrics-row", style={"marginBottom": "8px"}),

        # Gráfico de preço + volume
        dbc.Row([
            dbc.Col([
                html.Div(style=CARD_STYLE, children=[
                    dcc.Graph(id="price-chart", config=GRAPH_CONFIG, style={"height": "380px"}),
                ]),
            ], md=8),
            dbc.Col([
                html.Div(style=CARD_STYLE, children=[
                    dcc.Graph(id="volume-chart", config=GRAPH_CONFIG, style={"height": "380px"}),
                ]),
            ], md=4),
        ]),

        # Gráficos comparativos
        dbc.Row([
            dbc.Col([
                html.Div(style=CARD_STYLE, children=[
                    dcc.Graph(id="returns-chart", config=GRAPH_CONFIG, style={"height": "360px"}),
                ]),
            ], md=6),
            dbc.Col([
                html.Div(style=CARD_STYLE, children=[
                    dcc.Graph(id="comparison-chart", config=GRAPH_CONFIG, style={"height": "360px"}),
                ]),
            ], md=6),
        ]),

        html.P(
            "Dados: Yahoo Finance · Atualizado diariamente",
            style={"color": "#585b70", "fontSize": "11px", "textAlign": "center", "marginTop": "8px"},
        ),
    ],
)
