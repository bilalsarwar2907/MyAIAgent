# Project Ideas & Notes

## Idea 15 — Financial Data Dehydration (Context Window Optimisation)
**Source:** GitHub Trending Repos video (Alibaba Page Agent) — Session 10
**Status:** ⏸ Deferred — implement when Analyst Agent is being refined post-validation

### The Concept
Alibaba's Page Agent uses "DOM Dehydration" — stripping raw HTML/web page content down to only the meaningful text nodes before passing it to an AI model. No redundant tags, no empty whitespace, no formatting noise. The model only sees clean, labelled data.

### Why It's Relevant
When the Analyst Agent reads raw financial data (news feeds, SEC filings, earnings tables), it currently receives the full noisy payload. This wastes tokens and increases cost per analysis run. The fix: a lightweight text-stripper layer that cleans the data before it reaches Claude.

### What To Build
A pre-processing function that sits between the data source and the Analyst Agent:
- Strips HTML tags, whitespace, and formatting characters
- Extracts only labelled financial fields (ticker, revenue, EPS, RSI, date)
- Outputs a clean JSON array — not a wall of text
- Passes that array to Claude instead of the raw page

### Expected Benefit
- Lower token usage per analysis call → lower API cost
- Faster response (less content to process)
- More reliable extraction (structured input = structured output)

### When To Implement
After the paper trading validation phase, when refining the Analyst Agent for efficiency. Not a priority while the screener and execution layer are still being validated.

---

## Idea 14 — S-Tier Architecture Principles (Design Reference)
**Source:** Multi-agent architecture talks (Mark Andrews, Stephan Deng, Olivia Moore) — Session 10
**Status:** ⏸ Logged as design philosophy — informs how we build, not what we build next

### Three Principles That Apply Directly

**1. S-Tier High-Agency Design (Mark Andrews)**
The winning pattern: agent observes → researches → decides → presents a single Accept/Reject card to the human. No prompt box, no back-and-forth. The human only touches it at the last mile.

Relevance: This is already the architecture. Screener finds the candidate → analysis validates it → `alpaca_trader.py` is ready to execute → human confirms before the order fires. We are already S-Tier by this definition. Reinforce it, don't drift from it.

**2. Machine Legibility Over Visual UI (Stephan Deng)**
As agents become the primary consumers of software output, clean structured data beats pretty dashboards. JSON outputs, strict log formats, and unambiguous field names matter more than UI polish.

Relevance: Do not invest time in front-end cosmetics. Invest in clean JSON trade logs, structured screener output, and unambiguous signal naming. The v2 UI redesign (Idea backlog) stays deferred — machine-readable backends first.

**3. Compliance & Audit Tracking (Olivia Moore)**
Agents outperform humans in rule-adherence because they don't break risk limits emotionally. The value is in mathematically enforced thresholds — maximum stop-losses, fixed position sizing, no exceptions.

Relevance: Directly reinforces the Frozen Rulebook. The system's edge (if it has one) comes from never bending the rules mid-trade. This also connects to Idea 10 (Shadow Account) — the audit log is only valuable if the rules were never silently changed.

### Summary
These three principles together say: **build a strict, auditable, machine-readable backend with a single human approval gate — and stop there.** That's the architecture. We already have it. Don't add complexity.

---

## Idea 13 — VC-Aligned Startup Paths (Strategic Reference)
**Source:** Venture Capital Playbook video — Session 10
**Status:** ⏸ Logged for long-term direction — no action now

### The Framework
YC and a16z publish "Requests for Startups" — pre-validated problem statements they actively want to fund. Two of their 2026 requests map directly onto skills being built here.

### Path A — YC: "AI-Native Hedge Fund"
YC wants to fund multi-agent systems that act as primary analysts — not AI bolted onto old architectures, but systems built from scratch where agents programmatically parse unstructured corporate data to find market advantages.

**Gap to close:** The current system trades retail indicators (RSI). To be funding-worthy under this thesis it would need to show autonomous parsing of raw corporate filings, earnings call transcripts, or alternative data via custom tool calling.

### Path B — YC & a16z: "Enterprise Orchestration Layer"
VCs are moving away from chatbots toward coordinated multi-agent systems that manage entire corporate departments. The orchestration pattern (analyst agent → risk agent → execution agent) being built here is the same pattern they want to fund applied to B2B operations.

**This is the same as Idea 11 (B2B Automation)** — this video confirms VC money is actively looking for exactly that.

### The VC Playbook (if ever pursued)
1. Pick one problem from an official RFS list
2. Validate on Crunchbase — find funded adjacent companies to prove commercial viability
3. Build MVP fast (days, not months) using AI-accelerated tools
4. Launch on Product Hunt/Twitter, get one paying business user, then pitch the exact VC whose wishlist you built from

### When To Revisit
After the paper trading validation phase produces a verdict. Use this as a decision framework for what to build next — not a distraction from the current validation work.

---

## Idea 12 — Live Production VPS Deployment
**Source:** Algorithmic Trading Infrastructure video — Session 10
**Status:** ⏸ Deferred — only relevant when switching to live real-money trading

### What It Is
Moving `alpaca_trader.py` from running on a local laptop to a dedicated cloud server (VPS) that runs 24/7. Ensures the bot never goes offline due to sleep, Wi-Fi drops, or forced updates while real money is exposed to the market.

### Why Latency Doesn't Matter Yet
During paper trading, Alpaca simulates fills programmatically — there is no physical matching queue competing against HFT firms. A home laptop is perfectly adequate for this phase.

### When It Becomes Critical
The moment real money is deployed. If the script crashes mid-position, the trade stays open with no exit logic running.

### The Right Setup (When We Get There)
- **Not** QuantVPS or ForexVPS — those are optimised for Futures/Forex platforms (NinjaTrader, MT5)
- **Target:** Lightweight Linux VPS in **US-East (Virginia/New York)** — Alpaca's live API servers run on AWS US-East, so this minimises latency for our actual broker
- **Provider options:** AWS EC2, DigitalOcean, or Vultr — all have US-East regions and are beginner-friendly
- **Cost:** ~$5–10/month when needed

### When To Revisit
After 20–30 closed paper trades confirm the strategy deserves real money.

---

## Idea 11 — B2B Agentic Automation (Strategic Pivot Option)
**Source:** Eric Schmidt interview on Agentic AI — Session 10
**Status:** ⏸ Logged for future consideration — not a current priority

### The Insight
Eric Schmidt's argument: the highest-value opportunity in AI right now is not building foundation models or agent frameworks — it's building specialized agents that automate specific, messy operational workflows for businesses (logistics, invoicing, compliance, multi-step data processing). These are wide-open markets where medium and local businesses will pay for reliable automation.

### Why It's Relevant
The agentic engineering skills being built here — connecting data feeds, weighing conditions, running tools autonomously, structured output parsing — are exactly the skills Schmidt describes. The trading bot is one vehicle for those skills. B2B automation is another.

### The Two Vehicles
| Vehicle | Market | Competition | Barrier |
|---------|--------|-------------|---------|
| Quantitative trading | Financial markets | Wall Street + HFT firms with proprietary data | Very high |
| B2B operational automation | Local/medium businesses | Low — most haven't automated yet | Low |

### What This Means Practically
Nothing changes now. This is a strategic lens — if the trading validation phase concludes that RSI-based paper trading doesn't produce a reliable edge, the same codebase and skills pivot naturally into building a paid B2B automation product.

### When To Revisit
After the paper trading validation phase (20–30 closed trades). If the strategy verdict is negative, B2B automation becomes the logical next application of the same engineering foundation.

---

## Idea 10 — Shadow Account Diagnostics
**Source:** Vibe-Trading framework (HKUDS), shared by Bilal — Session 10
**Status:** ⏸ Deferred — implement after 5–10 closed trades

### What It Is
An independent evaluation agent that sits behind the execution layer. After each trade closes, it reviews the entry conditions, exit price, and outcome — and critiques what went wrong (or right). Inspired by the "Shadow Account" concept in the Vibe-Trading framework.

### How We'll Build It
No framework install needed. A structured Claude prompt fed with:
- Entry signal (RSI value, slope, sector, B&H return at time of entry)
- Exit price and reason (target hit / stop hit / thesis broken)
- Final P&L

Claude outputs: what the signal suggested, what actually happened, and what the execution logic should learn.

### When To Implement
After 5–10 closed paper trades are logged. Run it as a batch review — feed all closed trades at once and ask for patterns across the set.

---

## Idea 9 — Alpha Zoo (Pre-Built Quantitative Factors)
**Source:** Vibe-Trading framework (HKUDS), shared by Bilal — Session 10
**Status:** ⏸ Deferred — revisit after Track A/B validation phase

### What It Is
Vibe-Trading's open-source Alpha Zoo contains 460+ pre-coded quantitative alpha factors across 5 families (momentum, mean-reversion, fundamentals, market microstructure, etc.). These are the same mathematical formulas used in academic and institutional quant research.

### Why It's Relevant
If Track A and Track B results show RSI alone isn't enough, the Alpha Zoo gives us a library of proven alternative factors to test — without having to write the math from scratch. We copy the relevant formula, feed it to the screener, and run it as a new experiment.

### When To Implement
After the current RSI validation phase produces a verdict. If RSI works → keep it. If RSI doesn't work consistently → Alpha Zoo is the logical next place to look for a better signal.

---

## Idea 8 — Strategy Decay Kill-Switch
**Source:** Session 09 design decisions
**Status:** ⏸ Deferred — build into Analytics tab after trades close

### What It Is
An automatic monitor that tracks whether the RSI strategy's win rate is degrading over time as more trades close. If the strategy was working early but stops working later, the kill-switch flags it — preventing the mistake of continuing to trade a strategy that has already stopped working.

### Logic
- After every 5 closed trades, recalculate rolling win rate
- If win rate drops below a threshold (e.g. <40% over last 10 trades), surface a warning in the Analytics tab
- Separate kill-switch for Track A and Track B — one degrading doesn't contaminate the other

### When To Implement
Build into Analytics tab once 10+ closed trades exist. No point monitoring decay with fewer than 10 data points.

---

## Idea 7 — LLM System Prompt Refinement + JSON Structured Output
**Source:** Video summary shared by Bilal
**Status:** ⏸ Deferred — implement after EQT trade closes and baseline is established

### The Core Insight
Right now TradingAgents outputs a long written report → you read it → you manually run `buy_limit()`.
The upgrade: force TradingAgents to output a strict JSON payload that `alpaca_trader.py` parses and executes automatically. No human in the loop.

### Target JSON Schema (Swing Trade Agent output)
```json
{
  "ticker": "EQT",
  "strategy": "RSI oversold + balance sheet recovery",
  "entry_price": 49.00,
  "target_price": 56.00,
  "stop_loss": 47.94,
  "risk_reward_ratio": 3.5,
  "position_size_pct": 2.0,
  "action": "BUY_LIMIT"
}
```

### The 7 Agent Roles (from video → your system)
1. **Macro-Analyst Agent** — identifies target sectors (Energy, AI infrastructure)
2. **Fundamental Analysis Agent** — pulls P/E, FCF, Debt-to-Equity via API, calculates intrinsic value
3. **Technical Analysis Agent** — OHLCV analysis, 2:1 risk-reward output as JSON
4. **Event-Driven Agent** — monitors earnings calendar, triggers 2 weeks prior
5. **Portfolio Manager Agent** — rebalancing script, adjusts weights by exposure
6. **Scheduler Agent** — cron job, runs every Sunday to prepare weekly watchlist
7. **Data Aggregator** — populates watchlist state file with high-conviction tickers

### What This Unlocks
- TradingAgents report → parsed JSON → `alpaca_trader.py` places order automatically
- Full autonomous loop: screen → analyze → decide → execute → track
- Removes the manual step of reading the report and running the script

### When To Implement
After 5–10 closed paper trades confirm the analysis quality is good enough to trust for automation.

---



## Idea 6 — Kronos + Multi-Agent Trading Desk
**Source:** Video summary shared by Bilal
**Status:** ⏸ Deferred — revisit after 5–10 closed paper trades

### What It Is
A fully autonomous trading desk combining:
- **Kronos** (`shiyu-coder/Kronos`) — open-source foundation model trained on 12B candlesticks across 45 exchanges. Predicts next 10 candles from OHLCV data. Fundamentally different from LLM analysis — it does numerical time-series forecasting, not text reasoning.
- **Multi-agent desk** — Analyst → Oracle (Kronos) → Quant → Master Agent (risk/deliberation)
- **Discord integration** — signals posted automatically when setup passes the Master Agent

### Why We're Not Installing It Yet
Current stack (TradingAgents + Vibe-Trading + Alpaca) is already a complete closed loop:
Analysis → Backtesting → Simulated Execution

Adding Kronos now = complexity before baseline. Need 5–10 closed paper trades first to know if LLM analysis alone is profitable. If yes, system is validated. If no, Kronos's forecasting layer becomes the logical next upgrade.

### When To Revisit
- After 5–10 EQT/other paper trades close (hit target or stop)
- If TradingAgents analysis is consistently right → keep system, don't add Kronos
- If TradingAgents analysis is inconsistent → add Kronos as forecasting layer on top

---



## Idea 1 — Claude as a Simple Finance Agent for Everyday Investors
**Source:** Instagram reel by @charlies.money
**Link:** https://www.instagram.com/reel/DarJTKnNjR3/

### Core Concept
Use Claude AI as a conversational finance assistant that everyday (non-technical) investors can actually use — no complex dashboards, no 12 tabs, just natural language.

### Why this matters for this project
The current MyAIAgent platform is technically built but too complex for real users. The reel shows a simpler, more accessible approach: let Claude do the heavy lifting through conversation, not UI.

### To Implement (Separately)
- Set up Claude with finance-focused MCP tools/agents
- Simple chat interface — user asks questions in plain English
- Claude fetches data, runs analysis, and explains it conversationally
- Target user: everyday investor, not a developer

### Status
⬜ Not started — available via Claude Pro plugins (no code needed)

---

## Idea 2 — Claude + TradingView via MCP (Auto Strategy Builder)
**Source:** Video summary shared by Bilal

### Core Concept
Connect Claude to TradingView using MCP so Claude can automatically write Pine Script, backtest strategies on live charts, and optimize them in a loop — without any manual coding.

### Workflow
1. Install TradingView MCP from GitHub (`lewisWJackson/tradingview-mcp-jackson`)
2. Connect Claude to TradingView Desktop via MCP config
3. Give Claude a strategy prompt (ticker, timeframe, RSI rules, capital)
4. Claude writes Pine Script → runs backtest → generates HTML report
5. Infinite loop: Claude tweaks variables and re-tests until goals are met

### Why this matters for this project
Bilal's BacktestEngine.cs does backtesting manually in C#. This approach offloads all of that to TradingView (professional charting + data) with Claude automating the Pine Script writing and optimization. Much more powerful and visual.

### Key Difference from Current App
Current app: custom C# backtest engine, Yahoo Finance data, manual RSI logic
This idea: TradingView's engine (institutional quality), Claude writes/optimizes the code automatically

### Status
✅ Done — TradingView MCP connected, tested with TSLA chart switch

---

## Idea 3 — Vibe-Trading (Open-Source AI Hedge Fund)
**Source:** Video summary shared by Bilal
**Repo:** HKUDS/Vibe-Trading (Hong Kong University, open-source)

### Core Concept
A fully local, free AI hedge fund system. You type a strategy in plain English and a team of specialized AI agents handles everything: research, coding, backtesting, and risk assessment — no manual work.

### Key Features
- Multi-agent team: researcher → coder → backtester → risk assessor
- 18 live data sources (stocks, crypto, forex)
- Monte Carlo stress testing before risking capital
- Broker habit audit — upload your real trade history, AI finds what's losing you money
- 400+ pre-built quantitative strategies (alphas)
- 15,000+ developer community
- Runs completely free on your laptop

### Why this matters for this project
This is essentially a more powerful version of what Bilal's app tries to do. Key difference: multi-agent architecture means each task has a specialist. The broker habit audit is unique — it could analyze Bilal's paper trades to find patterns.

### Status
✅ Done — installed, running at http://127.0.0.1:8000, first backtest completed

### First Backtest Result — EQT.US RSI Strategy (2015–2026)
- Total Return: -0.68% (strategy lost money)
- Annual Return: -9.51%
- Max Drawdown: -101% (catastrophic)
- Win Rate: 61.89%
- Benchmark (Buy & Hold): +18.04%
- Verdict: RSI alone fails on EQT — confirms session doc findings

### Startup Command (must set env vars first)
```cmd
cd C:\Users\biges\Vibe-Trading
set LANGCHAIN_PROVIDER=openrouter
set OPENROUTER_API_KEY=sk-or-YOUR_KEY
set LANGCHAIN_MODEL_NAME=openrouter/free
set OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
C:\Users\biges\AppData\Local\Python\pythoncore-3.14-64\Scripts\vibe-trading.exe serve
```

---

## Idea 5 — Congressional Trade Mirroring + Alpaca Execution Layer
**Source:** Video summary shared by Bilal
**Status:** ✅ Done — Alpaca connected, first paper trade placed

### What We Built
- Created free Alpaca paper trading account ($100,000 simulated balance)
- Installed `alpaca-py` Python SDK
- Built `alpaca_trader.py` — reusable script with buy/sell/positions/balance functions
- **Placed Trade #1:** Limit BUY 10 x EQT @ $49.00 (backed by TradingAgents research)
- Order ID: `1194d9d7-3dc7-4d9f-a5f9-2e0ff77bb468`

### What Alpaca Gives You
- Paper trading: real market prices, fake money — zero risk
- `alpaca_trader.py` functions: `check_balance()`, `list_positions()`, `buy_limit()`, `buy_market()`, `sell_market()`, `close_position()`
- To run: `python "C:\Users\biges\Claude\Projects\MyAIAgent — Stock Trading Bot\alpaca_trader.py"`

### Congressional Trade Mirroring (the video's main idea)
- Logic: politicians must disclose trades publicly — copy top performers
- Data source: capitaltrades.com (free)
- Limitation: disclosures delayed up to 45 days — by the time you see it, the move has happened
- Verdict: interesting but unreliable for real edge. Alpaca integration is the real value.

### The Complete 3-Layer Architecture (now fully connected)
**OpenBB** (data) → **TradingAgents** (analysis) → **alpaca_trader.py** (execution) → **Alpaca paper account** (tracking)

### Exit Rules for EQT Paper Trade
- Target hit ($56+): run `sell_market("EQT", 10)`
- Stop hit ($47.94): run `close_position("EQT")` immediately
- Q2 earnings disappoint (FCF < $1B or debt reverses): exit regardless of price

---

## Idea 4 — The 3-Layer AI Trading Bot Architecture
**Source:** Video uploaded by Bilal, summarized by Gemini
**Relevance:** Directly continues the Vibe-Trading theme — explains the architecture behind systems like it

### Core Concept
A complete AI trading bot requires 3 layers working together. Missing any one layer = failure.

### The 3 Layers
1. **Analyst Layer — TradingAgents** (GitHub: `TradingAgents`)
   - Multi-agent LLM framework for market analysis, news processing, strategy generation
   - The "brain" — agents that think and decide

2. **Agentic Framework — Paperclip** (GitHub: 71k+ stars)
   - Orchestrator/manager that coordinates all agents
   - Makes sure agents work in the right order and hand off correctly

3. **Data Layer — OpenBB** (GitHub: `OpenBB`)
   - Free real-time and historical financial data platform
   - Feeds all agents with the data they need to make decisions

### Key Insight
Paper trade first with all 3 layers before touching real money — test until risk = 0.

### Relevance to Your Project
Your current app has pieces of all 3 layers but they're mixed together in one `Program.cs`. This architecture shows why it feels messy — **each layer should be separate and specialised.**

### Status
✅ TradingAgents — installed and first run completed (EQT, July 15, 2026)
⬜ OpenBB — not yet installed (next step)
❌ Paperclip — skipped (redundant; TradingAgents already includes LangGraph orchestration)

### First Real Run — EQT Analysis (July 15, 2026)
**Final verdict:** BUY (Overweight) — all 3 analysts agreed on direction, debated only sizing
- Entry: ~$49.00 | Stop: $47.94 | Target: $56 → $56–60
- Position size: 2% of portfolio (staged — add only after dual confirmation)
- Add tranche 2 when: MACD bullish cross + Bollinger midline reclaim ($51.30) on volume AND Q2 FCF > $1.0–1.2B
- Bull case: Debt down 29% YoY, 13% FCF yield, 9.45x P/E, AI/data center + LNG demand
- Bear case: Natural gas prices weakening, death cross on chart, Q2 earnings a coin flip

### Key Insight from This Session
TradingAgents is **genuinely useful for decision support** — it produces institutional-quality research in ~15 minutes. It is NOT a replacement for judgment:
- It tells you what to consider, not what to do
- Use it BEFORE entering a paper trade to understand the full bull/bear picture
- RSI < 30 finds the candidate → TradingAgents validates whether it's worth trading
- Still need paper trading validation (20–30 closed trades) before real money

### What We Decided
- **For learning:** continue building the custom app
- **For earning:** use TradingAgents reports to inform paper trades in the custom app
- **Architecture:** 3 layers working together — TradingAgents (analyst) + custom app (tracker) + OpenBB (data, next step)
- **Real money:** only after 20–30 closed paper trades show positive results
