# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

**Dashboard de Ações Brasileiras 2025** — a Plotly Dash web app displaying stock data for PETR4, ITUB4, and VALE3 fetched from Yahoo Finance via `yfinance`.

The app lives in `dashboard-acoes-br/`.

## Running the app

```bash
cd dashboard-acoes-br
pip install -r requirements.txt
python app.py
# Opens at http://localhost:8050
```

## Architecture

The app is split into four layers:

1. **`app.py`** — entry point; wires layout and callbacks into a Dash app with the DARKLY Bootstrap theme.

2. **`layout.py`** — defines the full UI tree (dropdowns, checklist, radio buttons, graph placeholders). Contains `TICKER_OPTIONS`, `PERIOD_OPTIONS`, `CHART_MODE_OPTIONS`, and all inline style constants (dark palette: `DARK_BG`, `CARD_BG`, `BORDER`, `TEXT`).

3. **`callbacks.py`** — registers a single Dash callback (`update_all`) triggered by any control change. On module load it fetches and processes all ticker data into `_data` (module-level cache). The callback filters by period and dispatches to chart builders; also builds metric cards inline via `_build_metric_cards`.

4. **`data/`**
   - `fetcher.py` — downloads OHLCV data from Yahoo Finance (`.SA` suffix for Brazilian tickers) for the full year 2025. Caches each ticker as a CSV in `data/cache/`; cache is valid for the current calendar day.
   - `processor.py` — enriches raw OHLCV DataFrames with derived columns: `pct_change`, `cumulative_return`, `normalized` (base 100), `ma20`, `ma50`, `ma20_volume`, `direction`. `filter_period()` re-computes `cumulative_return` and `normalized` relative to the filtered window start.

5. **`charts/`** — one module per chart, each exposing `build_figure(...)`:
   - `price_chart.py` — line or candlestick with MA20/MA50 overlays.
   - `volume_chart.py` — bar chart with MA20 volume overlay.
   - `returns_chart.py` — cumulative return comparison across selected tickers.
   - `comparison_chart.py` — normalized price (base 100) comparison.

## GitHub Repository

The project is hosted at **https://github.com/fabiodl77/dashboard-acoes-br**.

### Auto-push on every commit

A `post-commit` git hook (`.git/hooks/post-commit`) automatically runs `git push origin master` after every commit, keeping GitHub in sync. The hook requires GitHub CLI (`gh`) to be authenticated (`gh auth status`).

To restore the hook after cloning or if it's missing:

```bash
cat > .git/hooks/post-commit << 'EOF'
#!/bin/bash
export PATH="$PATH:/c/Program Files/GitHub CLI"
echo "Pushing to GitHub..."
git push origin master 2>&1
EOF
chmod +x .git/hooks/post-commit
```

### When making changes to the project

Claude Code should always commit changes after completing a task and the hook will push automatically. Workflow:

```bash
git add <files>
git commit -m "description"   # push to GitHub happens automatically via post-commit hook
```

## Key conventions

- Tickers are keyed by short name (`"PETR4"`, `"ITUB4"`, `"VALE3"`) throughout; Yahoo Finance codes (`.SA` suffix) are only used inside `fetcher.py`.
- Period dropdown values use `"YYYY-MM-DD|YYYY-MM-DD"` format, split by `|` in `callbacks._parse_period`.
- All chart modules use the same dark theme colors (`plot_bgcolor="#1e1e2e"`, `paper_bgcolor="#1e1e2e"`, font `#cdd6f4`).
- To add a new ticker: update `TICKERS` in `data/fetcher.py`, `TICKER_OPTIONS` in `layout.py`, and `COLORS`/`NAMES` in `callbacks.py`.
