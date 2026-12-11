# MyAIAgent — Product Roadmap v2.3 (FINAL — locked)
## From research workbench → beginner trading academy

**Version:** 2.3 FINAL · **Locked:** 2026-12-11 (Session 14) · **Owner:** Bilal Sarwar
**Change rule:** the roadmap is frozen. Changes only through a new decision (D-xx) logged with a reason — no more design rounds; build and test with beginners.
**v2.3 changes:** Phase 2 marked as an intermediate gate, "completed trade" defined, long/short note on the risk formula, Phase 3 estimate raised, login cut order.
**v2.2 changes:** pass mark for success criteria, one trade-count threshold, Phase 1 split into 1A/1B, Done-when for every phase, explicit cost assumptions, replay scenario rules, hosting topology, accessibility, learning analytics, GDPR.
**v2.1 changes:** decisions locked, Replay integrity rules, "Ready?" reframed as a self-assessment, measurable success criteria, beginner testing, AI Coach boundaries, risk lessons reworded, phases defined by acceptance criteria.

**Document set (one concern per file):**
| File | Purpose |
|---|---|
| `docs/Product-Roadmap.md` | **This file** — the product plan (main plan) |
| `docs/RSI-Experiment.md` | The RSI experiment: Frozen Rulebook, findings, trade log (renamed from `Roadmap.md` in Phase 0) |
| `docs/sessions/` | Session notes |

---

## 1. Product goal

> **An adult with no trading knowledge can open the app, learn trading basics, practise safely with fake money, and leave with habits they could later use with real money.**

| Old goal (Jul–Dec 2026) | New goal (from Dec 2026) |
|---|---|
| Prove the RSI strategy makes money | Teach a beginner how trading decisions are made |
| Gate: 20–30 closed live trades | Gate: the product success criteria below |
| Built around Bilal's workflow (12 tabs) | Built around a new user (5 steps) |
| Freeze all features | Freeze only the RSI experiment rules |

**Positioning line (README / CV / demo):**
*"An AI-assisted trading simulator that teaches beginners how trading decisions are made — through lessons, historical replay, paper trading and trade reviews."*

**What "real-world value" means:** the app does not place real trades and does not give buy/sell advice. It trains the skills real money needs — a written rule, position sizing, an exit plan, costs, journaling and reviewing. When users choose to, they use their own broker.

### 1.1 Product success criteria (measurable)
A beginner, without help, can:
1. Explain what a stock and a price trend are — *quiz*
2. Explain what RSI measures and what it does **not** promise — *quiz*
3. Calculate a position size from a maximum loss and a stop price — *quiz*
4. Explain why stop-losses exist and why they don't guarantee the exit price — *quiz*
5. Complete 10 Historical Replay trades — *app counts*
6. Complete 5 paper trades — *app counts* (same 10 + 5 threshold is used in the Self-check)
7. Write a reason, a position size and an exit plan before every trade — *app enforces*
8. Explain why their last trade won or lost — *journal entry*

**Counting rule:** a trade counts only when it is **completed** — opened with a saved plan *and* closed (by the learner, by their stop, or at the end of the replay scenario). Opened-but-open trades don't count.

**Pass mark (final product gate):** at least 3 of 5 beginner testers meet at least 6 of the 8 criteria.
**If beginners can't do these, the product has failed — whatever the code quality.**

---

## 2. Locked decisions (D-24 → D-29)

| ID | Decision | Consequence |
|---|---|---|
| D-24 | Product goal = beginner trading-learning app. The RSI experiment continues as Case Study #1 | This file is the main plan |
| D-25 | **Audience: adult beginners** (little or no trading knowledge) | Plain adult language; no slang, no gamified tone |
| D-26 | **Runs locally (`start.bat`) and as an online demo link** | `DemoDataProvider` uses static bundled data from day one; the hosted demo never depends on live APIs or local files |
| D-27 | **AI: rule-based always on; Ollama / Claude optional** | `RuleBasedProvider` is the default in demo mode; the online demo works with no AI key |
| D-28 | **Keep login/register (multi-user)** — minimal scope: register, login, logout, delete account. No password reset or email in v1 | Per-user progress, journal and portfolio; a seeded **demo account** with a "Try the demo" button; online demo needs auth hardening + GDPR basics (Phase 6) |
| D-29 | **Language: English first**, Danish later | Text kept in one place so it can be translated |

---

## 3. The learning path (new navigation)

```
Learn → Discover → Practice → Review → Self-check
                                            │
                       Advanced / Lab ──────┘  (the 12 old tabs, hidden by default)
```

| Step | What the beginner does | Built from (existing parts) |
|---|---|---|
| **1. Learn** | Short lessons (stock, trend, RSI, risk, position size, costs), each ending in a 3-question quiz. One lesson = the *takeaway* of Finding #1: "Why RSI fails on strong-trend stocks" | New content. Raw Findings table → Advanced / Lab |
| **2. Discover** | Screener in plain English: "Oversold and turning up" + a **"Why did this show up?"** checklist, and **"Why did this NOT show up?"** for familiar stocks (e.g. a strong-trend tech stock) | ScreenerService, Watchlist, Compare |
| **3. Practice** | **Historical Replay** (flagship) + paper trading. Before every trade: reason, position size, exit/stop plan | HistoricalDataService, BacktestEngine, PaperPortfolioService, Alpaca |
| **4. Review** | Journal as a report card: plan followed? win/loss, days held, $ and %, one lesson per trade | trade_journal.log, Analytics |
| **5. Self-check** | "Your learning progress and real-world considerations" (see Phase 5) | New |

---

## 4. Rules the product must follow

### 4.1 Numbers and data
- **No invented numbers.** Every figure comes from the app's own calculations on real historical data, or it is not shown.
- **Illustrative examples** in lessons, the Mistake Library and the demo account are clearly labelled *"Example"*.
- **Execution costs are visible assumptions,** set in one config file and shown in the app (e.g. "Assumed: 0.1% spread, $0 commission, 0.05% slippage"). They are labelled as assumptions, not real broker fills.
- **Label the data source** everywhere: *Historical* (Yahoo, past) · *Live* (current prices) · *Demo* (bundled, fixed).
- **Replay results** are computed from bundled historical data. They are not live and not a prediction.
- **Honest P&L wording:** "what this rule would have done", in $ and %, with costs. Never "this makes money".
- **Planned risk ≠ realised loss.** Show both: "You planned to risk $200. You lost $260 because the price gapped below your stop."

### 4.2 The RSI experiment (Case Study #1)
- The RSI experiment's rules are **unchanged**: Frozen Rulebook v1.0, no stop-loss, exit at RSI > 60, Core rule and Variation never mixed.
- Only the app's *teaching layer* adds risk lessons. Case Study #1 says openly what it leaves out.
- **D-03 locked files still apply** to indicator and backtest math during the refactor. Tests and refactoring must not change indicator values or backtest outputs.
- If daily_agent.py and the backend give different RSI values, **the backend (`TechnicalIndicators.cs`) is authoritative** — it is the locked, backtested version.
- Live validation is slow by design. Replay is how a learner practises quickly — **it does not speed up the validation.** Keep these separate in all copy.

### 4.3 Risk teaching
- Teach the relationship, not a rule:
  **Position size = Maximum planned loss ÷ (Entry price − Stop price)** — for a long position (buying)
  For a short position the difference is reversed: (Stop price − Entry price). The app teaches long positions first; shorting is an advanced topic.
- "Risk 1–2% per trade" is shown as **a common convention, not a recommendation**.
- Teach that account size sets the risk budget, that stop distance changes position size, that stops don't guarantee the exit price, and that gaps and slippage can make losses bigger than planned.
- Taxes: **concepts only** (gains vs income, keep records, check your own country's rules). No country-specific tax mechanics.

### 4.4 AI Coach boundaries (enforced in code, not just in the prompt)
- ✅ Explains concepts, signals and historical results
- ✅ Points out where a trade broke the learner's **own written plan**
- ❌ No personal buy/sell recommendations
- ❌ No invented statistics; it may only quote numbers the app passes to it
- ✅ Separates facts ("RSI was 28") from explanations and assumptions
- **Lessons are written content.** The AI explains them; it is never the source of truth.
- The app works fully without any AI provider.

### 4.5 Historical Replay integrity
1. **No look-ahead:** the learner, the charts, the indicators and the AI only see data up to the simulated date
2. **Realistic execution:** fills at the next open + spread + commission + slippage (from the visible cost config, §4.1)
3. **Data integrity:** split/dividend-adjusted prices; known survivorship bias stated in the lesson
4. **Fair comparison:** learner vs RSI rule vs buy-and-hold over exactly the same dates. The RSI rule also fills at the next open, with the same costs, and — like the Frozen Rulebook — has no stop-loss
5. **Explain the outcome:** why it worked or failed, not just the P&L
6. **Every scenario contains** at least one winning setup, one losing setup and one misleading signal — so replay is never "click the obvious buy"
7. **Controls:** step 1 day, skip N days, or jump to the next signal, so long flat periods don't cause fatigue

---

## 5. Phases (each defined by "done when"; session counts are rough estimates)

### Phase 0 — Housekeeping *(≈1 session)* — ✅ done 2026-12-11 (Session 14)
- [x] Rename `docs/Roadmap.md` → `docs/RSI-Experiment.md`; this file becomes the main plan
- [x] RSI-experiment doc fixes: stale push block (#2), D-13 superseded (#7), Sept–Oct provenance note (#18)
- [x] Reword D-10 → "No changes to the RSI experiment rules. Product, UX, refactoring and learning features are allowed." Unfreeze D-15. Record D-24 → D-29
- [x] Record: git history left as-is (only a dead Alpaca key leaked; Alpha Vantage key never committed); 09:15 Danish time = previous US close, daily RSI
- [x] Stop tracking `obj/` in git; fix `dotnet.yml` to .NET 10
- [x] Grep for references to `run_status_check.bat`, then retire it
- [x] "Data as of …" freshness line on the dashboard (reads the report's timestamp)

**Done when:** the repo is clean, CI is green, and the docs don't contradict each other.

### Phase 1A — Foundation: safety net *(≈2 sessions)*
- [ ] **Tests first:** add `MyAIAgent.Tests` (xUnit): RSI (TechnicalIndicators), screener classification, paper P&L, position sizing, transaction costs
- [ ] **One RSI source:** first compare daily_agent.py's RSI with the backend's for all 60 stocks. If they differ, the backend wins (§4.2). Then switch daily_agent.py to the backend endpoint and check the IBM/INTC readings and toast behaviour (D-18) don't change
- [ ] **Heartbeat:** "Last agent run: 2 h ago ✅ / 3 days ago ⚠️"
- [ ] **One-command start:** `scripts\start.bat` starts backend + frontend, waits for `/health`, opens the browser

**Done when:** all tests pass, there is one RSI calculation, and `start.bat` opens a working app.

### Phase 1B — Foundation: runs anywhere *(≈2–3 sessions)*
- [ ] **`IMarketDataProvider`** (Strategy pattern) → `YahooProvider`, `DemoDataProvider` (static bundled files, deterministic)
- [ ] **`IAiProvider`** (Strategy pattern) → `RuleBasedProvider` (default), `OllamaProvider`, `ClaudeProvider` (optional)
- [ ] **Remove hard-coded tickers** from chat routing (open/closed principle)
- [ ] **Seeded demo account** (D-28): same data, trades and progress every time

**Done when:** a fresh clone starts with **no API keys, no Ollama, no Alpaca and no internet**, and "Try the demo" shows identical data every time.
*Don't add abstractions "for the interview" — only what later phases need.*

### Phase 2 — Beginner shell + first explanations *(≈3–4 sessions)*
- [ ] 5-step navigation + "Advanced / Lab" toggle (the 12 old tabs keep working)
- [ ] First-run tour (60 seconds) and glossary tooltips on every number
- [ ] **"Why did this show up?"** card on every signal (rule-based, early mini AI Coach)
- [ ] Learn: first 5 lessons, each with a 3-question quiz
- [ ] **Mistake Library v1:** buying after a big spike, no exit plan, risking too much, moving a stop lower, averaging down
- [ ] **Accessibility basics:** keyboard navigation, colour contrast, screen-reader labels (cheaper now than after the redesign)
- [ ] **Beginner test:** 3–5 people with no trading experience use it while you watch. Note every confusing word and click. Fix the top issues

**Done when (intermediate gate):** at least 3 of 5 testers pass the RSI and position-size quizzes without help. This checks the Learn step only — the full 6-of-8 pass mark (§1.1) is measured after Phase 4.

### Phase 3 — Historical Replay (flagship) *(≈6–10 sessions — the hardest phase)*
- [ ] Scenario library: "Energy dip 2020", "Strong-trend trap (NVDA)", "Falling knife", "Sideways market"
- [ ] Future hidden; step day by day; Buy / Hold / Sell / Skip
- [ ] Every trade requires: reason, position size, exit/stop plan — with one-click plan templates (e.g. "Oversold bounce, stop below recent low") so a blank box doesn't block beginners
- [ ] Reveal + comparison with the RSI rule and buy-and-hold (§4.5)
- [ ] **Tests:** no future-data leakage, execution prices, costs, position sizing, portfolio maths

**Done when:** a beginner completes 10 replay trades in about 30 minutes, every scenario meets rule §4.5.6, and the leakage tests pass.

### Phase 4 — Review + full AI Coach *(≈3–4 sessions)*
- [ ] Journal UI: trades, plan followed yes/no (**calculated** by comparing the trade with its saved plan), days held, $ and %, one lesson each
- [ ] Progress against the §1.1 success criteria
- [ ] AI Coach: "Explain this chart", "What did I do wrong?" — within §4.4
- [ ] Mistake Library v2: also flags mistakes found in the learner's own journal
- [ ] **Learning analytics** (aggregate, for improving the app — not surveillance): quiz pass rate, replay completion rate, most common mistakes, most revisited lessons

**Done when:** all 8 §1.1 criteria are computed from app data for each user, and the AI Coach passes a test set of 20 questions without giving advice or inventing numbers.

### Phase 5 — Self-check: "Your learning progress and real-world considerations" *(≈2 sessions)*
- [ ] Lessons: position sizing, stop-losses, diversification, fees & spread, taxes (concepts), emotions (FOMO, revenge trading), choosing a broker
- [ ] Progress checklist — **each item is calculated by the app:**
  - all lessons completed and quizzes passed
  - 10+ replay trades and 5+ paper trades (same threshold as §1.1)
  - a reason written for every trade
  - entry, exit/stop and position size set before every trade
  - practised in different market conditions (rising, falling, sideways scenarios)
- [ ] The result shows **skills demonstrated** and **areas to work on**. It never says "you are ready for real money"
- [ ] Manual real-portfolio tracker (existing "Real Holdings" panel), tracking only
- [ ] Disclaimer: educational tool, not financial advice; past results don't predict future results

**Done when:** every checklist item is calculated correctly (tested), the result never says "ready", and the disclaimer is shown on the Self-check page and at first login.

### Phase 6 — Ship the demo *(≈2–3 sessions)*
- [ ] **Hosting topology:** one host — the ASP.NET Core backend serves the built Vue app from `wwwroot`, in Demo mode, with rule-based AI and the seeded demo account (a static-only host can't run the backend)
- [ ] Auth hardening for a public site: rate-limited login, password rules, HTTPS, no real keys on the server
- [ ] **GDPR basics:** list what is stored (username, hashed password, progress, journal), a "delete my account and data" button, a short privacy note, no real emails in the demo
- [ ] README: problem → solution → screenshots/GIF → architecture → how to run
- [ ] 2-minute demo script (Learn → Replay one trade → Review)
- [ ] Architecture diagram + the SOLID/GoF patterns actually used (documentation only)

**Done when:** an employer can open the link, click "Try the demo", and finish Learn → one Replay trade → Review in under 5 minutes, with no errors.

---

## 6. Running in parallel (not a gate)
- Daily agent keeps running → the RSI experiment continues quietly (logged in `RSI-Experiment.md`)
- IBM exit (RSI 66.4 > 60) → record when sold, and confirm INTC's track (Core or Variation), in `RSI-Experiment.md`; IBM becomes a worked example in Case Study #1
- Core rule and Variation results are always counted separately

---

## 7. Biggest risks
| Risk | Mitigation |
|---|---|
| Login/accounts take longer than planned (D-28) | Minimal scope only. If time gets tight, cut in this order: 1) remove registration, 2) keep only the seeded demo account. Shipping beats authentication |
| Scope creep — too many features, nothing shipped | Phases gated by "done when"; nothing from a later phase starts early |
| Replay teaches that trading is easier than it is | §4.5 integrity rules + tests; include losing and sideways scenarios |
| AI says something that sounds like advice | §4.4 enforced in code; rule-based default |
| Demo breaks in front of an employer | Deterministic demo data, no external dependencies, `start.bat`, heartbeat |
| Another silent failure (like Aug–Dec 2026) | Heartbeat + "data as of" line |
