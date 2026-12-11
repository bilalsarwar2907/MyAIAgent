# MyAIAgent — Stock Trading Bot
## Project Roadmap (Authoritative — Single Source of Truth)

**Last Updated:** 2026-08-20 | **Session:** 13
**Owner:** Bilal Sarwar | bilalsarwar2907@gmail.com

---

## PROJECT STATE

| Field | Value |
|---|---|
| **Current Phase** | Paper Trading Validation |
| **Current Objective** | Accumulate 20–30 closed trades (Track A + B) to validate the RSI strategy |
| **Current Verified Step** | ✅ Session 13 complete — Compare tab, Watchlist tab, Analyze fix, backend timeout fixed |
| **Next Verified Step** | Read trading_output.txt at session start; check IBM/INTC RSI; implement D-16 UI additions when ready |
| **Last Updated** | 2026-08-20 (Session 13) |
| **Active Risks** | Only 1 closed trade — slow signal generation may extend validation timeline. INTC P&L -$50.50 and declining. GitHub push still pending (Sessions 12 + 13). |
| **Last Session** | Session 13 — 2026-08-19/20 — UI polish (Compare/Watchlist tabs redesign), Analyze button fix, backend timeout fix |

---

## DECISION REGISTRY

| ID | Date | Decision | Reason | Status | Session |
|---|---|---|---|---|---|
| D-01 | 2026-06 | Use Yahoo Finance v8 for all historical data | Free, no API key, no rate cap | Active | 1 |
| D-02 | 2026-06 | Use Alpha Vantage for live prices only | 25/day free tier — reserve for live chat tools | Active | 1 |
| D-03 | 2026-06 | Locked files: BacktestEngine.cs, HistoricalDataService.cs, TechnicalIndicators.cs, Strategies.cs, ResearchService.cs | Never modify without explicit confirmation + full 59-stock re-backtest | Active | 2 |
| D-04 | 2026-06 | RSI fails on strong-trend stocks (>300% 10y B&H) — Finding #1 | 0/22 confirmed across two decades of backtesting | Active | 2 |
| D-05 | 2026-06 | Volatility tab removed from nav | Evidence moved to Findings tab — volatility not a reliable predictor | Active | 5 |
| D-06 | 2026-07 | Full paper trading reset — clean slate | Start cycle fresh, cancel EQT GTC, close IBM at +$30 | Superseded by D-08 | 9 |
| D-07 | 2026-07 | TradingAgents reserved for deep dives only (~$7/run) | Too expensive for routine screening — Claude Finance Plugins cover 90% at zero cost | Active | 8 |
| D-08 | 2026-07 | Two-track system (Track A + Track B) | Keeps original RSI < 30 experiment clean; Track B (RSI 30–40) enables faster learning | Active | 9 |
| D-09 | 2026-07 | RSI slope filter added | Prevents buying a falling knife — RSI must be turning up before signalling | Active | 9 |
| D-10 | 2026-07 | No new features until 20–30 closed trades | Philosophy: validate ideas, not add features | Active | 9 |
| D-11 | 2026-08 | Project folder (Claude\Projects) is the edit location; running app is C:\Users\biges\MyAIAgent | Must copy changed files to running location after edits | Active | 11 |
| D-12 | 2026-08 | All backend .cs files confirmed content-identical between project folder and running location | Size differences were CRLF line endings only — no real code divergence | Active | 11 |
| D-13 | 2026-08 | ScreenerService.cs (dual-track version) synced to running location | Was the only genuine code gap — frontend had dual-track UI but backend lacked it | Active | 11 |
| D-14 | 2026-08 | Agentic AI behavior is in-scope during validation phase | Not a new strategy — same Frozen Rulebook rules, enforced proactively by the AI | Active | 12 |
| D-15 | 2026-08 | Full v2 UI redesign remains frozen | Needs 20–30 trade outcomes before redesign | Active | 12 |
| D-16 | 2026-08 | Two UI additions approved (frozen for future session): live position RSI card + today's result card | Reduce friction without redesigning | Frozen — implement when ready | 12 |
| D-17 | 2026-08 | daily_agent.py writes to trading_output.txt (single file, always current) | Replaces run_status_check.bat output — one file Claude reads at session start | Active | 12 |
| D-18 | 2026-08 | Notification Option A (Windows toast) — active. Option B (Telegram) — frozen | Toast fires on: EXIT TRIGGERED, ENTRY SIGNAL, EXIT APPROACHING, EXPERIMENTAL. Silent otherwise. | Active | 12 |
| D-19 | 2026-08 | Analyze fast-path bypass implemented in Program.cs | DecideTool() Ollama call was causing 5-min timeout — regex extracts symbol directly | Active | 13 |
| D-20 | 2026-08 | expand-chat custom DOM event added | Analyze button now auto-expands chat column so response is always visible | Active | 13 |

---

## FROZEN RULEBOOK v1.0
*Do not change during the validation period.*

1. Stock appears in Screener
2. RSI < 30 at entry (Track A) — or RSI 30–40 (Track B, experimental, kept separate)
3. 10y B&H return < 300%
4. Sector = Energy or another validated sector (Track A only)
5. RSI slope must be positive (turning up) at entry
6. Enter paper trade via alpaca_trader.py, log a one-sentence note
7. Exit when RSI > 60
8. Record result — never adjust thresholds mid-trial

---

## VALIDATED FINDINGS (do not contradict without new evidence)

| # | Finding | Status |
|---|---|---|
| 1 | RSI fails on strong-trend stocks (>300% 10y B&H return) — 0/22 across two decades | ✅ Confirmed |
| 2 | Weak-trend RSI advantage | ❌ Rejected — was regime-specific |
| 3 | Sector classification — Energy partially held up; Airlines did not | ⚠️ Partial |
| 4 | Volatility not a reliable predictor of RSI effectiveness | ❌ Rejected |

---

## CURRENT PLATFORM STATE

| Component | Status | Location |
|---|---|---|
| Backend (ASP.NET Core) | Running on port 60363 | C:\Users\biges\MyAIAgent\ |
| Frontend (Vue 3 + Vite) | Running on port 5173 | C:\Users\biges\MyAIAgent\frontend\chat-ui\ |
| Screener | ✅ 4-state pipeline live | ScreenerService.cs + ScreenerPanel.vue |
| Paper Portfolio | ✅ Alpaca connected | alpaca_trader.py (in BOTH folders) |
| All 12 tabs | ✅ Built and audited | Volatility tab removed from nav |
| daily_agent.py | ✅ Runs screener + checks exits + writes report + journal + toast | Project folder |
| Windows Task Scheduler | ✅ MyAIAgent-DailyAgent fires weekdays at 09:15 | Registered 2026-08-19 |
| AIService.cs | ✅ AskAIWithPortfolioContext() injects trading_output.txt | Both folders |
| Program.cs | ✅ isPortfolioQuery block + Analyze fast-path bypass | Both folders |
| trade_journal.log | ✅ Append-only permanent record | Project folder |
| Compare tab | ✅ Redesigned — renamed from "Multi", purpose card + subtitle | Session 13 |
| Watchlist tab | ✅ Redesigned — RSI info strip + 3-step purpose card | Session 13 |
| GitHub repo | ⚠️ Needs push of Sessions 12 + 13 changes | github.com/bilalsarwar2907/MyAIAgent |

### Agentic AI — 4 Behaviors (all live as of Session 12)

| Behavior | What it does | How |
|---|---|---|
| 1 — Daily screener | Screens 60 stocks at 09:15, classifies signals, writes report | daily_agent.py + Task Scheduler |
| 2 — Exit monitoring | Toast alert when position RSI > 60 (triggered) or > 55 (approaching) | daily_agent.py → send_toast() |
| 3 — Position awareness | Chat AI answers "how are my trades?" using today's report | AIService.cs + Program.cs |
| 4 — Trade journal | Appends one line per day to trade_journal.log | daily_agent.py → append_journal() |

### Key Files (daily_agent.py outputs — all in project folder)
```
trading_output.txt   — plain-language daily report (read by Claude at session start)
daily_report.json    — structured data (used by backend in future)
trade_journal.log    — append-only log (Phase 2 Findings Library input)
```

### Screener Signal Logic (4-state pipeline)
```
RSI < 30 AND slope > 0  → "Entry Signal"   🔴  Track A (validated baseline)
RSI 30–40 AND slope > 0 → "Experimental"   🧪  Track B (separate experiment)
RSI < 40 AND slope ≤ 0  → "Watching"       🟡  Monitor only
RSI ≥ 40                → "No Setup"       ⚪  Nothing to do
```

---

## PAPER TRADING — LIVE STATUS

| Metric | Value |
|---|---|
| Closed trades | 1 (IBM, +$42.82, closed July 2026) |
| Target closed trades | 20–30 |
| Remaining | 19–29 |
| Open positions | **2** — IBM and INTC |
| Pending orders | None |
| Portfolio value | $100,114.94 (cash: $98,460.94) |
| Exit rule | RSI > 60 |

### Open Position Detail (as of 2026-08-19 17:32)

| Symbol | Track | Qty | Avg Cost | P&L | RSI (Aug 19 EOD) | Exit Triggered? |
|---|---|---|---|---|---|---|
| IBM | A (RSI < 30 entry) | 5 | $213.06 | +$122.61 | 47.8 | ❌ Hold (need >60) |
| INTC | A or B (confirm) | 5 | $103.31 | -$50.50 | 45.4 | ❌ Hold (need >60) |

**Both positions: HOLD. No stop-loss rule — exit only at RSI > 60.**

**Note:** daily_agent.py runs at 09:15 weekdays and updates trading_output.txt automatically.

```powershell
# Manual check (anytime):
C:\Users\biges\AppData\Local\Python\pythoncore-3.14-64\python.exe "C:\Users\biges\MyAIAgent\alpaca_trader.py"

# Manual agent run (anytime):
C:\Users\biges\AppData\Local\Python\pythoncore-3.14-64\python.exe "C:\Users\biges\Claude\Projects\MyAIAgent — Stock Trading Bot\daily_agent.py"
```

---

## TOOLS INSTALLED

| Tool | Status | Purpose | How to start |
|---|---|---|---|
| Claude Finance Plugins | ✅ | Research & analysis | Claude Desktop → slash commands (`/morning-note`, `/thesis`, etc.) |
| TradingView MCP | ✅ | Pine Script & backtesting | Claude Code + TradingView Desktop (debug mode port 9222) |
| Vibe-Trading | ✅ | Strategy backtesting | `cd C:\Users\biges\Vibe-Trading` → `vibe-trading.exe serve` → http://127.0.0.1:8000 |
| TradingAgents | ✅ | Deep-dive AI trading firm | `tradingagents.exe` in terminal with ANTHROPIC_API_KEY set (~$3–7/run) |
| Alpaca Paper Trading | ✅ | Execute & track trades | `python alpaca_trader.py` (in both folders) |
| OpenBB | ⬜ Planned | Professional data layer | Not yet installed |

---

## TWO-FOLDER ARCHITECTURE (critical to remember)

```
EDIT HERE:   C:\Users\biges\Claude\Projects\MyAIAgent — Stock Trading Bot\
RUN HERE:    C:\Users\biges\MyAIAgent\
GITHUB:      github.com/bilalsarwar2907/MyAIAgent (linked to running folder)
```

**After editing any .cs file: copy to running location → restart backend (`dotnet run`)**
**After editing any .vue file: copy to running location → frontend hot-reloads automatically**
**daily_agent.py runs from the project folder — do not need to copy it.**

Backend copy command:
```powershell
Copy-Item "C:\Users\biges\Claude\Projects\MyAIAgent — Stock Trading Bot\Services\<File>.cs" `
          "C:\Users\biges\MyAIAgent\Services\<File>.cs"
```

Vue files copy command:
```powershell
Copy-Item "C:\Users\biges\Claude\Projects\MyAIAgent — Stock Trading Bot\chat-ui\src\components\<File>.vue" `
          "C:\Users\biges\MyAIAgent\frontend\chat-ui\src\components\<File>.vue" -Force
```

---

## KNOWN TOOL QUIRKS (Cowork session)

- `mcp__remote-devices__filesystem__write_file` — fails with "JSON Schema declares an unsupported dialect (draft-07)". **Use `device_commit_files` instead.**
- `mcp__remote-devices__device_commit_files` — works reliably for project folder writes. Needs `file_uuid` from `SendUserFile` first.
- File cards in Cowork chat don't auto-download to disk. Always use `device_commit_files` for actual file writes.

---

## IDEAS BACKLOG

| # | Idea | Trigger | Status |
|---|---|---|---|
| 6 | Kronos forecasting — time-series model to predict RSI trajectory | After 5–10 closed trades | ⏸ |
| 7 | JSON structured output / autonomous execution | After 5–10 closed trades | ⏸ |
| 8 | Strategy Decay kill-switch — rolling win rate monitor in Analytics | After 10+ closed trades | ⏸ |
| 9 | Alpha Zoo — 460+ pre-built quant factors (Vibe-Trading) | After RSI validation verdict | ⏸ |
| 10 | Shadow Account Diagnostics — Claude audits closed trades vs rulebook | After 5–10 closed trades | ⏸ |
| 11 | B2B Agentic Automation — strategic pivot if RSI verdict is negative | After validation phase | ⏸ |
| 12 | Live VPS deployment — move alpaca_trader.py to cloud server | When switching to real money | ⏸ |
| 13 | VC-Aligned Startup Paths — YC/a16z RFS alignment | After validation verdict | ⏸ |
| 14 | S-Tier Architecture Principles — design philosophy reference | Informs how we build | ⏸ |
| 15 | Financial Data Dehydration — token cost optimisation for Analyst Agent | When refining Analyst Agent | ⏸ |
| 16 | Telegram push notifications (Option B) — replace Windows toast with phone alert | After validation phase | 🔒 Frozen |
| 17 | Two UI additions: live position RSI card + "today's result" card on dashboard | Next session | 🔒 Frozen until ready |
| 18 | Improve Analyze output quality — tighten AnalyzeStocks() system prompt in AIService.cs to reduce phi3:mini repetition | Non-urgent | ⏸ |
| — | v2 UI (5-tab beginner redesign: Learn→Discover→Practice→Review→Improve) | After 10 closed trades | ⏸ |
| — | Historical Practice / Decision Replay | Phase 4 | ⏸ |

**All backlog items are frozen until 20–30 closed trades are accumulated.**

---

## SESSION HISTORY

| Session | Date | Key Outcome |
|---|---|---|
| 01 | 2026-05 | Platform foundation — backend, frontend, SQLite, basic chat |
| 02 | 2026-06 | Multi-period validation + factor research — 59-stock backtest completed |
| 03 | 2026-06 | Tab review (tabs 1–3) — Research, Backtest, Screener |
| 04 | 2026-06 | Tabs 4–7 + trade state engine — Paper Portfolio, Findings, Analytics |
| 05 | 2026-06 | Layout refactor — Volatility tab removed from nav, layout cleaned |
| 06 | 2026-06 | Screener + Paper Portfolio + Analytics polished |
| 07 | 2026-07 | Full tab audit — all 12 tabs verified, platform ready for paper trading |
| 08 | 2026-07-16 | First complete Phase 2 cycle — IBM trade placed, daily automation set up |
| 09 | 2026-07-17 | Full reset + competitive analysis + dual-track screener rebuilt (4-state pipeline) |
| 10 | 2026-07-20 | Ideas backlog review — Ideas 9–15 logged from video research, no code changes |
| 11 | 2026-08-19 | File sync audit, screener fix, bat fix, Roadmap created, Alpaca confirmed, RSI checked |
| 12 | 2026-08-19 | Agentic AI build — all 4 behaviors live, daily_agent.py, scheduler, chat integration |
| 13 | 2026-08-19/20 | UI polish — Compare tab redesign, Watchlist tab redesign, Analyze fix, backend timeout fix |

---

## SESSION 12 SUMMARY
**Date:** 2026-08-19
**Gap from Session 11:** Same day (afternoon session)

### What Was Done

**Task 1 — alpaca_trader.py copied to running location ✅**
- Was only in project folder. Now in both folders.
- Verified working from `C:\Users\biges\MyAIAgent\alpaca_trader.py`

**Task 2 — daily_agent.py built and tested ✅ (Behavior 1 + 2 + 4)**
- Pure Python, no backend dependency — uses yfinance + alpaca-py
- Screens all 60 stocks, calculates RSI + slope using same Wilder formula as backend
- Classifies into 4-state pipeline per Frozen Rulebook
- Fetches Alpaca positions, checks exit triggers (RSI > 60) and warnings (RSI > 55)
- Writes trading_output.txt (plain-language), daily_report.json (structured), trade_journal.log (append-only)
- Windows toast notification fires on actionable states only — silent on NO ACTION and WATCHING
- Tested live: 60 stocks screened, 19 excluded, 2 watching (LUV, ALK), both positions confirmed HOLD

**Task 3 — Windows Task Scheduler registered ✅**
- Task: MyAIAgent-DailyAgent — fires weekdays at 09:15
- Verified: `schtasks /query /tn "MyAIAgent-DailyAgent"` → Ready

**Task 4 — Behavior 3 (position awareness in chat) ✅**
- Added `BuildPortfolioContext()` + `AskAIWithPortfolioContext()` to AIService.cs
- Added `isPortfolioQuery` keyword block to Program.cs /chat endpoint
- Chat AI now reads trading_output.txt when user asks about trades — confirmed working
- Both files copied to running location; backend restarted

**Task 5 — trade_journal.log first entry ✅**
- Format: DATE | STATE | SCREENER SUMMARY | POSITIONS | P&L today | Action
- First entry: 2026-08-19 | WATCHING | 5 watching stocks | IBM +$122.61 HOLD, INTC -$50.50 HOLD | +$7.23

### Files Created This Session
| File | Purpose | Location |
|---|---|---|
| daily_agent.py | Agentic screener + exit monitor + journal + toast | Project folder (runs from there) |
| setup_windows_scheduler.bat | Registers daily_agent.py in Task Scheduler | Project folder |
| test_toast.py | One-time notification test (keep for reference) | Project folder |

### Files Modified This Session
| File | Change | Copied to running location? |
|---|---|---|
| Services/AIService.cs | Added BuildPortfolioContext() + AskAIWithPortfolioContext() | ✅ Yes |
| Program.cs | Added isPortfolioQuery block | ✅ Yes |
| alpaca_trader.py | Copied to running location (no code change) | ✅ Yes |

### Decisions Made This Session
D-14 through D-18 — see Decision Registry above.

### Starting Point for Next Session
- IBM: qty=5, avg=$213.06, P&L=+$122.61, RSI=47.8 → HOLD
- INTC: qty=5, avg=$103.31, P&L=-$50.50, RSI=45.4 → HOLD
- Portfolio: $100,114.94 | Cash: $98,460.94
- Verified next step: read trading_output.txt → check for Entry Signals or exit triggers

---

## SESSION 13 SUMMARY
**Date:** 2026-08-19 / 2026-08-20
**Gap from Session 12:** Same day / next morning

### What Was Done

**Task 1 — Compare Tab Redesign (PortfolioResearchPanel.vue) ✅**
- Renamed tab label from `"Multi"` → `"Compare"` in App.vue tabs array
- Added subtitle: `"Test RSI strategy across multiple stocks · Check B&H filter · Validate before adding to Screener"`
- Moved `.pr-positioning-banner` (orange "why this matters" box) to always-visible position
- Added `.pr-input-hint` text below input field
- Replaced bare empty state with a 3-step purpose card (numbered red circles)
- User confirmed with screenshot ✅

**Task 2 — Watchlist Tab Redesign (WatchlistPanel.vue) ✅**
- Updated subtitle: `"Monitor stocks for RSI signals · RSI < 30 = oversold entry · RSI > 60 = exit"`
- Added always-visible RSI info strip (indigo/purple border): explains RSI, what < 30 and > 60 mean, links to Screener
- Replaced bare "No stocks yet" empty state with a 3-step purpose card
- User confirmed with screenshot showing RSI info strip and stock cards ✅

**Task 3 — Analyze Button Fix (Frontend) ✅**
- Problem: Analyze button sent message to chat but chat column was collapsed — appeared as if nothing happened
- Fix: `analyzeStock()` in WatchlistPanel.vue now dispatches `expand-chat` custom event
- App.vue listener added: `onExpandChat` forces `chatCollapsed.value = false` and persists to localStorage

**Task 4 — Analyze Button Fix (Backend Timeout) ✅**
- Problem: Clicking Analyze timed out after 5 min with Ollama error
- Root cause: `DecideTool()` sent a long routing prompt to phi3:mini (slow) before the actual analysis call
- Fix: Fast-path regex block added to `isAnalysisQuery` branch in Program.cs (~line 900)
  - Regex extracts ticker symbol directly, bypasses `DecideTool()` entirely
  - Falls back to `DecideTool()` only if regex finds nothing
- Confirmed working: SLB analysis returned successfully ✅
- Note: phi3:mini produces slightly repetitive output (duplicate emoji headers) — model quality issue, not a bug. Future fix: tighten `AnalyzeStocks()` system prompt in AIService.cs (backlog item 18)

### Files Modified This Session
| File | Change | Copied to running location? |
|---|---|---|
| chat-ui/src/components/PortfolioResearchPanel.vue | Compare tab redesign | ✅ Yes |
| chat-ui/src/components/WatchlistPanel.vue | Watchlist redesign + Analyze fix | ✅ Yes |
| chat-ui/src/App.vue | Tab rename + expand-chat listener | ✅ Yes |
| Program.cs | Analyze fast-path regex bypass | ✅ Yes |

### Decisions Made This Session
D-19, D-20 — see Decision Registry above.

### Custom DOM Events (current state)
| Event | Direction | Purpose |
|---|---|---|
| `switch-tab` | Any component → App.vue | Switch active right-panel tab |
| `expand-chat` | Any component → App.vue | Force-expand collapsed chat column |

### Outstanding Issues
- GitHub push still pending — Sessions 12 + 13 changes uncommitted
- phi3:mini Analyze output quality — repetitive formatting (non-urgent, backlog item 18)

### Starting Point for Next Session

**Status:** Platform fully operational. All 12 tabs polished. Agentic AI live. daily_agent.py runs at 09:15 weekdays.

**Verified next step:**
1. Read `trading_output.txt` — daily_agent.py will have already run at 09:15
2. Check for Entry Signals or exit triggers on IBM / INTC
3. If Entry Signal: review per Frozen Rulebook → enter via alpaca_trader.py
4. If exit triggered: run sell_market() for that symbol in alpaca_trader.py

**Frozen scope available next session (D-16):**
- Two UI additions: live position RSI card + "today's result" card on dashboard

**Pending user action — GitHub push (Sessions 12 + 13):**
```
cd C:\Users\biges\MyAIAgent
git add Services/AIService.cs Program.cs
git add frontend\chat-ui\src\components\WatchlistPanel.vue
git add frontend\chat-ui\src\components\PortfolioResearchPanel.vue
git add frontend\chat-ui\src\App.vue
git commit -m "Sessions 12-13: Agentic AI, daily_agent.py, chat portfolio context, UI polish, Analyze fix"
git push origin main
```

**Critical decisions that must not be lost:**
- No new features until 20–30 closed trades (D-10)
- Track A and Track B results must NEVER be mixed
- Locked files must not be modified without explicit confirmation + full re-backtest (D-03)
- daily_agent.py runs from the project folder — do not move it
- No stop-loss rule in Frozen Rulebook — exit only at RSI > 60
- Option B (Telegram) is frozen — do not implement until after validation phase (D-18)
- Analyze fast-path bypass is in Program.cs ~line 900 — do not remove it (D-19)
