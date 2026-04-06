import pandas as pd
import plotly.graph_objects as go


def build_figure(df: pd.DataFrame, ticker_name: str) -> go.Figure:
    colors = df["direction"].map({True: "#26a69a", False: "#ef5350"})

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=df.index,
        y=df["Volume"],
        name="Volume",
        marker_color=colors,
        hovertemplate="<b>%{x|%d/%m/%Y}</b><br>Volume: %{y:,.0f}<extra></extra>",
    ))

    if "ma20_volume" in df.columns:
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df["ma20_volume"],
            name="MM20 Volume",
            line=dict(color="#ff9800", width=1.5),
            hovertemplate="MM20 Vol: %{y:,.0f}<extra></extra>",
        ))

    fig.update_layout(
        title=f"Volume Negociado — {ticker_name} (2025)",
        xaxis_title="Data",
        yaxis_title="Volume",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        plot_bgcolor="#1e1e2e",
        paper_bgcolor="#1e1e2e",
        font=dict(color="#cdd6f4"),
        xaxis=dict(gridcolor="#313244"),
        yaxis=dict(gridcolor="#313244"),
    )
    return fig
