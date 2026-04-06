import dash
import dash_bootstrap_components as dbc

from layout import layout
from callbacks import register_callbacks

app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.DARKLY],
    title="Dashboard Ações BR 2025",
    suppress_callback_exceptions=True,
)

app.layout = layout
register_callbacks(app)

if __name__ == "__main__":
    print("Iniciando dashboard em http://localhost:8050")
    app.run(debug=False, host="0.0.0.0", port=8050)
