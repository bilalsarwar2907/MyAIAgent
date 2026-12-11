# Tools Tracker — What's Installed & How to Use Each

---

## Tool 1 — Anthropic Finance Plugins (Claude Pro)
**Status:** ✅ Installed
**Where:** Claude Desktop App → Plugins section
**Cost:** Included in Claude Pro subscription

### What you have:
- **Equity Research** — 15 slash commands, full analyst workspace
- **Financial Analysis** — DCF, comps, 3-statement models
- **Market Researcher** — sector views, peer comparisons
- **Earnings Reviewer** — reads earnings calls, updates models

### How to use:
1. Open Claude Desktop → start a **regular chat** (NOT Cowork)
2. Type slash commands:
   - `/morning-note AAPL` — morning market note on any stock
   - `/screen for energy stocks with RSI under 30` — stock screen
   - `/earnings TSLA` — earnings analysis
   - `/thesis EQT` — investment thesis
   - `/sector energy` — sector overview

---

## Tool 2 — TradingView MCP (Claude Code + TradingView Desktop)
**Status:** ✅ Installed & Connected
**Where:** Claude Code (Code tab in desktop app)
**Repo:** `C:\Users\biges\tradingview-mcp-jackson`

### What you have:
- Claude Code connected live to TradingView Desktop
- 81 tools: read RSI, write Pine Script, run backtests, draw levels, alerts
- Tested: switched TSLA to 1H chart automatically

### How to use:
1. Launch TradingView in debug mode:
   ```cmd
   "C:\Program Files\WindowsApps\TradingView.Desktop_3.3.0.7992_x64__n534cwy3pjxzj\TradingView.exe" -ArgumentList "--remote-debugging-port=9222"
   ```
   (Run in PowerShell as Admin)
2. Open Claude Desktop → **Code tab** → select folder `C:\Users\biges\tradingview-mcp-jackson`
3. Ask Claude Code things like:
   - "Write a Pine Script RSI strategy: buy RSI < 30, sell RSI > 60 on EQT, backtest 2015-2026"
   - "Switch chart to AAPL daily and read the RSI value"
   - "Run morning_brief and give me session bias"
   - "Optimize my RSI strategy until win rate exceeds 55%"

---

## Tool 3 — Vibe-Trading (Local AI Hedge Fund)
**Status:** ✅ Installed & Running
**Where:** `C:\Users\biges\Vibe-Trading` → browser at http://127.0.0.1:8000
**Repo:** https://github.com/HKUDS/Vibe-Trading

### What you have:
- Multi-agent backtesting: researcher → coder → backtester → risk assessor
- 18 free data sources, 400+ pre-built strategies, Monte Carlo stress testing
- Web UI at http://127.0.0.1:8000
- First backtest done: EQT RSI strategy = -0.68% vs +18% B&H

### How to start (every time):
```cmd
cd C:\Users\biges\Vibe-Trading
set LANGCHAIN_PROVIDER=openrouter
set OPENROUTER_API_KEY=sk-or-YOUR_KEY
set LANGCHAIN_MODEL_NAME=openrouter/free
set OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
C:\Users\biges\AppData\Local\Python\pythoncore-3.14-64\Scripts\vibe-trading.exe serve
```
Then open http://127.0.0.1:8000

### How to use:
- Click **Start Research** → describe strategy in plain English
- Example: "Backtest RSI < 30 buy, RSI > 60 sell on EQT.US from 2015 to today"
- Upload broker trade history CSV → AI audits your habits
- Explore Alpha Zoo → 400+ pre-built quantitative strategies

---

## Tool 4 — TradingAgents (AI Trading Firm)
**Status:** ✅ Installed & First Run Completed
**Where:** `C:\Users\biges\TradingAgents`
**Repo:** https://github.com/TauricResearch/TradingAgents
**Cost:** Requires Anthropic API credits (separate from Claude Pro) — ~$0.10–0.50 per full run

### What you have:
A full AI trading firm running on your laptop with 9 agents working in sequence:
- **Fundamentals Analyst** — reads company financials, finds intrinsic value
- **Sentiment Analyst** — scans social media & public mood
- **News Analyst** — monitors global news & macro events
- **Market Analyst** — technical analysis (RSI, MACD, Bollinger Bands, volume)
- **Bull Researcher** — argues the case for buying
- **Bear Researcher** — argues the case against
- **Neutral/Conservative Analysts** — mediate the debate
- **Trader Agent** — reads all reports, proposes trade
- **Portfolio Manager** — final BUY/SELL/HOLD with position sizing

### How to start (every time):
```powershell
$env:ANTHROPIC_API_KEY="sk-ant-YOUR_KEY_HERE"
C:\Users\biges\AppData\Local\Python\pythoncore-3.14-64\Scripts\tradingagents.exe
```

### How to use:
- CLI asks: ticker → date → analysts → LLM provider → models → effort
- Recommended settings: All 4 analysts, Anthropic, Claude Sonnet 5 (quick) + Claude Fable 5 (deep), High effort
- Full run takes ~10–15 minutes
- Output: complete written report per agent + final portfolio manager decision

### First Run Results — EQT (July 15, 2026):
- **Final verdict:** BUY — Overweight
- **Entry price:** ~$49.00
- **Stop loss:** $47.94 (verified 52-week low — hard exit if broken)
- **Position size:** 2% of portfolio (staged, not full conviction)
- **Price target:** $56 first, then $56–60
- **Add more only when:** MACD bullish cross + Bollinger midline reclaim ($51.30) on volume AND Q2 FCF > $1.0–1.2B with continued debt reduction
- **Key bull case:** Debt down 29% YoY, 13% FCF yield, 9.45x P/E, AI/LNG demand tailwind
- **Key bear case:** Natural gas prices weakening (52% odds of hitting $2.80 low), death cross on chart, Q2 earnings uncertainty

### ⚠️ Important — Installation fix:
After cloning, delete stale `cli` package and reinstall as editable:
```powershell
Remove-Item -Recurse -Force "C:\Users\biges\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\cli"
cd C:\Users\biges\TradingAgents
C:\Users\biges\AppData\Local\Python\pythoncore-3.14-64\python.exe -m pip install -e . --break-system-packages
```

### What TradingAgents gives you vs other tools:
| Tool | What it answers |
|------|----------------|
| Vibe-Trading | Did this RSI strategy work historically? |
| TradingAgents | Should I buy this specific stock TODAY? |
| Your custom app | Track the paper trade after you decide |

---

## Tool 5 — Alpaca Paper Trading (alpaca_trader.py)
**Status:** ✅ Installed & First Trade Placed
**Script:** `C:\Users\biges\Claude\Projects\MyAIAgent — Stock Trading Bot\alpaca_trader.py`
**Account:** https://app.alpaca.markets (paper trading, $100,000 balance)

### What you have:
- Full Python API wrapper for Alpaca paper trading
- Balance, positions, orders, buy/sell/close functions
- Trade #1 live: Limit BUY 10 x EQT @ $49.00

### How to run:
```powershell
C:\Users\biges\AppData\Local\Python\pythoncore-3.14-64\python.exe "C:\Users\biges\Claude\Projects\MyAIAgent — Stock Trading Bot\alpaca_trader.py"
```

### Key functions:
| Function | What it does |
|----------|-------------|
| `check_balance()` | Portfolio value, cash, buying power, P&L |
| `list_positions()` | All open positions with P&L |
| `list_orders()` | Last 10 orders |
| `buy_limit("EQT", 10, 49.00)` | Limit buy order |
| `buy_market("EQT", 10)` | Market buy order |
| `sell_market("EQT", 10)` | Market sell order |
| `close_position("EQT")` | Close entire position |

### EQT Trade #1 exit rules:
- **Target ($56+):** `sell_market("EQT", 10)`
- **Stop ($47.94):** `close_position("EQT")`

---

## Tool 6 — OpenBB (NOT YET INSTALLED)
**Status:** ⬜ Planned
**Repo:** https://github.com/OpenBB-finance/OpenBB

### What you will get:
Free professional-grade financial data in Python — replaces Yahoo Finance.
- Historical price data, fundamentals, news, options chains, SEC filings
- Works as data feed for TradingAgents and your own scripts

### How to install:
```cmd
pip install openbb
```

### How to use:
```python
from openbb import obb
# Get historical prices
df = obb.equity.price.historical("EQT").to_dataframe()
# Get fundamentals
obb.equity.fundamental.income("EQT")
# Get news
obb.news.company("EQT")
```

---

## Summary Table

| Tool | Status | Purpose | Access |
|------|--------|---------|--------|
| Claude Finance Plugins | ✅ Done | Research & analysis | Claude chat → slash commands |
| TradingView MCP | ✅ Done | Pine Script & backtesting | Claude Code + TradingView Desktop |
| Vibe-Trading | ✅ Done | Strategy backtesting & audit | http://127.0.0.1:8000 |
| TradingAgents | ✅ Done | Full AI trading firm | CLI terminal |
| Alpaca Paper Trading | ✅ Done | Execute & track paper trades | alpaca_trader.py |
| OpenBB | ⬜ Planned | Professional data layer | Python |
