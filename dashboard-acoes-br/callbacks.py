from dash import Input, Output, html
import dash_bootstrap_components as dbc
import pandas as pd

from data.fetcher import fetch_all
from data.processor import process, filter_period
from charts import price_chart, volume_chart, returns_chart, comparison_chart

# Carrega e processa todos os dados na inicialização
_raw = fetch_all()
_data: dict[str, pd.DataFrame] = {name: process(df) for name, df in _raw.items()}

COLORS = {"PETR4": "#009c3b", "ITUB4": "#003087", "VALE3": "#c8a951"}
NAMES = {"PETR4": "Petrobrás", "ITUB4": "Itaú", "VALE3": "Vale"}


def _parse_period(period_value: str) -> tuple[str, str]:
    parts = period_value.split("|")
    return parts[0], parts[1]


def register_callbacks(app):

    @app.callback(
        Output("price-chart", "figure"),
        Output("volume-chart", "figure"),
        Output("returns-chart", "figure"),
        Output("comparison-chart", "figure"),
        Output("metrics-row", "children"),
        Input("period-dropdown", "value"),
        Input("ticker-checklist", "value"),
        Input("single-ticker-dropdown", "value"),
        Input("chart-mode", "value"),
    )
    def update_all(period_value, selected_tickers, single_ticker, chart_mode):
        start, end = _parse_period(period_value)

        # Filtra o período para todos os tickers
        filtered: dict[str, pd.DataFrame] = {}
        for name, df in _data.items():
            filtered[name] = filter_period(df, start, end)

        # Gráficos individuais (ação selecionada)
        df_single = filtered.get(single_ticker, pd.DataFrame())
        if df_single.empty:
            import plotly.graph_objects as go
            empty = go.Figure()
            empty.update_layout(
                paper_bgcolor="#1e1e2e",
                plot_bgcolor="#1e1e2e",
                font=dict(color="#cdd6f4"),
                title="Sem dados disponíveis para o período",
            )
            fig_price = empty
            fig_volume = empty
        else:
            fig_price = price_chart.build_figure(df_single, single_ticker, mode=chart_mode)
            fig_volume = volume_chart.build_figure(df_single, single_ticker)

        # Gráficos comparativos
        selected = selected_tickers or []
        fig_returns = returns_chart.build_figure(filtered, selected)
        fig_comparison = comparison_chart.build_figure(filtered, selected)

        # Cards de métricas
        metric_cards = _build_metric_cards(filtered)

        return fig_price, fig_volume, fig_returns, fig_comparison, metric_cards


def _build_metric_cards(filtered: dict[str, pd.DataFrame]):
    cards = []
    for name, df in filtered.items():
        if df.empty:
            continue
        price_current = df["Close"].iloc[-1]
        price_start = df["Close"].iloc[0]
        ret = (price_current / price_start - 1) * 100
        price_max = df["High"].max()
        price_min = df["Low"].min()
        color = COLORS.get(name, "#636efa")
        ret_color = "#26a69a" if ret >= 0 else "#ef5350"
        ret_sign = "+" if ret >= 0 else ""

        card = dbc.Col([
            html.Div(style={
                "backgroundColor": "#1e1e2e",
                "border": f"2px solid {color}",
                "borderRadius": "8px",
                "padding": "14px 18px",
                "marginBottom": "16px",
            }, children=[
                html.Div(NAMES.get(name, name), style={"color": "#a6adc8", "fontSize": "12px", "fontWeight": "600", "textTransform": "uppercase", "letterSpacing": "1px"}),
                html.Div(name, style={"color": color, "fontSize": "14px", "fontWeight": "700", "marginBottom": "8px"}),
                html.Div(f"R$ {price_current:.2f}", style={"color": "#cdd6f4", "fontSize": "22px", "fontWeight": "700"}),
                html.Div(f"{ret_sign}{ret:.2f}% no período", style={"color": ret_color, "fontSize": "13px", "marginTop": "4px"}),
                html.Hr(style={"borderColor": "#313244", "margin": "10px 0"}),
                dbc.Row([
                    dbc.Col([
                        html.Div("Máx.", style={"color": "#a6adc8", "fontSize": "11px"}),
                        html.Div(f"R$ {price_max:.2f}", style={"color": "#26a69a", "fontSize": "13px", "fontWeight": "600"}),
                    ]),
                    dbc.Col([
                        html.Div("Mín.", style={"color": "#a6adc8", "fontSize": "11px"}),
                        html.Div(f"R$ {price_min:.2f}", style={"color": "#ef5350", "fontSize": "13px", "fontWeight": "600"}),
                    ]),
                ]),
            ]),
        ], md=4)
        cards.append(card)
    return cards
