**MyAIAgent**

Session Summary — 17 July 2026

Full Reset → Competitive Analysis → Dual-Track Screener → 4-State Pipeline

---

# 1. Where We Are

This session performed a full paper trading reset, completed a thorough competitive landscape review, repositioned the project vision, and rebuilt the screener with a dual-track signal system that keeps the original RSI < 30 experiment honest while enabling faster learning through a separate experimental track.

---

# 2. What Was Done This Session

## Full Reset

| Action | Result |
|--------|--------|
| `cancel_all_pending()` | EQT GTC order cancelled ✅ |
| `exit_trade("IBM")` | IBM position closed at ~$213, locked in +~$30 profit ✅ |
| Script cleaned | `status()` only runs by default again ✅ |

Account after reset: Portfolio $100,030, Cash $98,965, no open positions, no pending orders.

## Competitive Analysis Review

Reviewed four rounds of market research across multiple AI sessions. Key findings:

**Closest competitors:**
- **Holdout Lab** — most philosophically similar. Institutional-grade quant validation platform. Strategy generation → backtest → walk-forward → Monte Carlo → paper → live. Targets aspiring quants, not beginners.
- **Trading Game** — AI feedback on every trade, mistakes become lessons.
- **Paper-Trader.org** — AI coaching, no signup, free.
- **BullishBeat** — $100k paper account, AI signals, gamification.

**The gap nobody fills:**
Research history + rejected hypotheses + validated findings + fixed rulebook + paper trading + Buy & Hold benchmark comparison + AI explanation + beginner-first workflow — all in one place.

## Project Repositioning (Final)

**Old framing:** AI Trading Bot  
**Middle framing:** RSI Screening Platform  
**Current framing:** Evidence-Based Investing Laboratory

**One-line statement:**
> The goal is still financial returns. The project has evolved from "find a magic strategy" to "build a system that proves whether a strategy deserves real money."

**Why not compete with Holdout Lab:**
Holdout Lab = engineering tool for discovering strategies (quant audience).
This project = educational workflow for validating one strategy honestly (beginner audience).

**Realistic view on free-tier tools:**
Public indicators (RSI, MA, MACD) are already priced in by institutional algorithms. No free Yahoo Finance + RSI setup will find a durable edge. This project is about learning disciplined process, not discovering secret alpha.

## The Two-Track Problem Identified and Fixed

**Problem:** When we relaxed RSI < 30 to RSI < 40, we silently changed the experiment. That's how people fool themselves — mixing results from two different rules and calling it one strategy.

**Solution:** Two completely separate tracks.

| Track | Rule | Purpose |
|-------|------|---------|
| Track A — Validated | RSI < 30 AND slope up | Original experiment. Compare vs Buy & Hold. Do not modify. |
| Track B — Experimental | RSI 30–40 AND slope up | Separate experiment. More signals, faster learning. Results never mixed with Track A. |

## Screener Rebuilt — 4-State Pipeline

**ScreenerService.cs changes:**
- Added `PreviousRsi` — yesterday's RSI value
- Added `RsiSlope` — today minus yesterday (positive = turning up)
- Added `SignalStatus` — 4-state classification
- Added `ExperimentalCount` to `ScreenerResult`

**Signal logic:**
```csharp
if (RSI < 30 AND slope > 0)  → "Entry Signal"   // Track A
if (RSI 30–40 AND slope > 0) → "Experimental"   // Track B
if (RSI < 40 AND slope ≤ 0)  → "Watching"       // Monitor only
if (RSI ≥ 40)                → "No Setup"        // Nothing to do
```

**ScreenerPanel.vue changes:**
- 4-state signal chips: 🔴 Entry Signal, 🧪 Experimental (purple), 🟡 Watching, ⚪ No Setup
- Row highlighting: red border (Entry Signal), purple border (Experimental), yellow border (Watching)
- Two separate stat cards: Entry Signal (RSI <30 ↑) and Experimental (RSI 30–40 ↑)
- Four-state action banners with honest labelling
- Filter dropdown updated to all four states

## Infrastructure Issue Discovered

Two separate frontend folders exist:
- **Running app:** `C:\Users\biges\MyAIAgent\frontend\chat-ui` (Vite on port 5173)
- **Project folder:** `C:\Users\biges\Claude\Projects\MyAIAgent — Stock Trading Bot\chat-ui`

Vue edits must be copied to the running location after changes:
```powershell
Copy-Item "C:\Users\biges\Claude\Projects\MyAIAgent — Stock Trading Bot\chat-ui\src\components\ScreenerPanel.vue" `
          "C:\Users\biges\MyAIAgent\frontend\chat-ui\src\components\ScreenerPanel.vue"
```

**Important:** Always start Vite from `C:\Users\biges\MyAIAgent\frontend\chat-ui`, not the project folder.

---

# 3. Screener Results — End of Session

| Symbol | Sector | 10y B&H | RSI | Slope | Status |
|--------|--------|---------|-----|-------|--------|
| IBM | Tech | 43.3% | 32.9 | +3.7 | 🧪 Experimental |
| INTC | Tech | 176.7% | 37.1 | — | 🟡 Watching |
| SLB | Energy | -40.9% | 38.9 | — | 🟡 Watching |
| C | Banks | 195.5% | 39.9 | — | 🟡 Watching |

**SLB is the one to watch:** Energy sector, -40.9% B&H (well within the weak-trend rule). If its slope turns positive tomorrow it becomes a 🧪 Experimental signal — and the strongest candidate given the validated sector finding.

No Track A signals today (RSI < 30 + slope up = none). IBM qualifies for Track B only.

---

# 4. Decisions Made This Session

| Decision | Rationale |
|----------|-----------|
| Full reset | Start cycle fresh with clean state |
| RSI < 40 relaxed entry | Time matters; RSI < 30 generates too few signals to validate in a reasonable timeframe |
| Two-track system | Keeps Track A experiment clean; enables faster learning via Track B without contaminating data |
| RSI slope filter added | Prevents buying a falling knife; requires RSI to be turning up before signalling |
| No new features | Competitive analysis confirmed the build priority is: get trades in, get outcomes out |

---

# 5. Ideas Backlog (unchanged)

| Idea | Status |
|------|--------|
| Idea 6 — Kronos forecasting | ⏸ After 5–10 closed trades |
| Idea 7 — JSON structured output / autonomous execution | ⏸ After 5–10 closed trades |
| Idea 8 — Strategy Decay kill-switch | ⏸ Build into Analytics after trades close |
| v2 UI (5-tab beginner redesign) | ⏸ After 10 closed trades |
| Historical Practice / Decision Replay | ⏸ Phase 4 |

---

# 6. Where We Are in the Journey

| Stage | Status |
|-------|--------|
| ✅ Research & Findings | Complete |
| ✅ Screener | Running with 4-state pipeline |
| ✅ Paper trading setup | Alpaca connected, script working |
| ✅ Phase 1 cycle reset | Clean slate |
| ⏳ Track A trades | Waiting for RSI < 30 signal |
| ⏳ Track B trades | IBM eligible today (experimental) |
| ⏳ Validate RSI strategy | Need 10–20 closed trades |
| ⏳ v2 UI | After validation |

**Core principle:** No new features, no new ideas, no new strategies until Track A and Track B each produce enough closed trades to compare honestly.
