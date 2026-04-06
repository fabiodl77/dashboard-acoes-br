import pandas as pd
import plotly.graph_objects as go

COLORS = {
    "PETR4": "#009c3b",
    "ITUB4": "#003087",
    "VALE3": "#c8a951",
}


def build_figure(df: pd.DataFrame, ticker_name: str, mode: str = "line") -> go.Figure:
    fig = go.Figure()

    if mode == "candlestick":
        fig.add_trace(go.Candlestick(
            x=df.index,
            open=df["Open"],
            high=df["High"],
            low=df["Low"],
            close=df["Close"],
            name=ticker_name,
            increasing_line_color="#26a69a",
            decreasing_line_color="#ef5350",
        ))
    else:
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df["Close"],
            name=ticker_name,
            line=dict(color=COLORS.get(ticker_name, "#636efa"), width=2),
            hovertemplate="<b>%{x|%d/%m/%Y}</b><br>Fechamento: R$ %{y:.2f}<extra></extra>",
        ))

    if "ma20" in df.columns:
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df["ma20"],
            name="MM20",
            line=dict(color="#ff9800", width=1.5, dash="dot"),
            hovertemplate="MM20: R$ %{y:.2f}<extra></extra>",
        ))

    if "ma50" in df.columns:
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df["ma50"],
            name="MM50",
            line=dict(color="#e91e63", width=1.5, dash="dash"),
            hovertemplate="MM50: R$ %{y:.2f}<extra></extra>",
        ))

    fig.update_layout(
        title=f"Preço Histórico — {ticker_name} (2025)",
        xaxis_title="Data",
        yaxis_title="Preço (R$)",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        plot_bgcolor="#1e1e2e",
        paper_bgcolor="#1e1e2e",
        font=dict(color="#cdd6f4"),
        xaxis=dict(gridcolor="#313244", showgrid=True),
        yaxis=dict(gridcolor="#313244", showgrid=True),
        xaxis_rangeslider_visible=(mode == "candlestick"),
    )
    return fig
