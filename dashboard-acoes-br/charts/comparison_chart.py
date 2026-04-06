import pandas as pd
import plotly.graph_objects as go

COLORS = {
    "PETR4": "#009c3b",
    "ITUB4": "#003087",
    "VALE3": "#c8a951",
}


def build_figure(data: dict[str, pd.DataFrame], selected: list[str]) -> go.Figure:
    fig = go.Figure()

    fig.add_hline(y=100, line_dash="dash", line_color="#585b70", line_width=1,
                  annotation_text="Base 100", annotation_position="left")

    for name in selected:
        df = data.get(name)
        if df is None or df.empty:
            continue
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df["normalized"],
            name=name,
            line=dict(color=COLORS.get(name, "#636efa"), width=2.5),
            hovertemplate=f"<b>{name}</b> %{{x|%d/%m/%Y}}<br>Índice: %{{y:.1f}}<extra></extra>",
        ))

    fig.update_layout(
        title="Comparativo Normalizado — Base 100 em Jan/2025",
        xaxis_title="Data",
        yaxis_title="Índice (base 100)",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        plot_bgcolor="#1e1e2e",
        paper_bgcolor="#1e1e2e",
        font=dict(color="#cdd6f4"),
        xaxis=dict(gridcolor="#313244"),
        yaxis=dict(gridcolor="#313244"),
    )
    return fig
