"""
daily_agent.py — MyAIAgent Stock Trading Bot
---------------------------------------------
Runs automatically via Windows Task Scheduler (or manually at any time).

What it does:
  1. Screens all 60 stocks using Yahoo Finance (no backend required)
  2. Calculates RSI + slope using the same 14-period Wilder formula as the backend
  3. Applies the Frozen Rulebook — classifies each stock into the 4-state pipeline
  4. Fetches open positions and P&L from Alpaca
  5. Checks exit triggers (RSI > 60) and approaching exits (RSI > 55) for open positions
  6. Writes a plain-language report to trading_output.txt and daily_report.json
  7. Appends one line to trade_journal.log (the permanent record for Phase 2)

What it does NOT do:
  - Execute any trades
  - Modify any strategy logic or thresholds
  - Touch any locked files

Frozen Rulebook thresholds (do not change without explicit confirmation):
  - B&H exclusion:  > 300%   (Finding #1)
  - Track A entry:  RSI < 30 + slope > 0
  - Track B entry:  RSI 30-40 + slope > 0
  - Exit trigger:   RSI > 60
  - Exit warning:   RSI > 55
"""

import os
import yfinance as yf
import json
import subprocess
from datetime import datetime
from pathlib import Path
from alpaca.trading.client import TradingClient
from alpaca.trading.requests import GetOrdersRequest
from alpaca.trading.enums import QueryOrderStatus

# ── CONFIG ───────────────────────────────────────────────────────────────────
# Credentials come from .env next to this file (same as alpaca_trader.py).
# Never hard-code keys here — this file is tracked in git.
PROJECT_FOLDER = Path(__file__).resolve().parent
try:
    from dotenv import load_dotenv
    load_dotenv(PROJECT_FOLDER / ".env")
except ImportError:
    pass  # python-dotenv optional — fall back to real environment variables

API_KEY    = os.environ.get("ALPACA_API_KEY", "")
SECRET_KEY = os.environ.get("ALPACA_SECRET_KEY", "")
PAPER      = os.environ.get("ALPACA_PAPER", "true").lower() != "false"
if not API_KEY or not SECRET_KEY:
    raise SystemExit("Missing Alpaca credentials — see .env.example")

DATA_FOLDER = PROJECT_FOLDER / "trading-data"   # gitignored personal trading data
DATA_FOLDER.mkdir(exist_ok=True)
OUTPUT_FILE    = DATA_FOLDER / "trading_output.txt"   # plain-language (read by Claude)
REPORT_FILE    = DATA_FOLDER / "daily_report.json"    # structured data
JOURNAL_FILE   = DATA_FOLDER / "trade_journal.log"    # append-only permanent record

# ── STOCK UNIVERSE (matches StockUniverse.cs exactly) ────────────────────────
STOCK_UNIVERSE = {
    "tech":       ["AAPL", "MSFT", "GOOGL", "NVDA", "INTC", "IBM"],
    "banks":      ["JPM", "BAC", "WFC", "C", "GS", "MS"],
    "auto":       ["TSLA", "F", "GM", "TM", "RACE", "RIVN"],
    "pharma":     ["PFE", "JNJ", "MRK", "ABBV", "BMY", "LLY"],
    "energy":     ["XOM", "CVX", "COP", "SLB", "OXY", "BP"],
    "retail":     ["WMT", "TGT", "COST", "AMZN", "HD", "LOW"],
    "utilities":  ["NEE", "DUK", "SO", "AEP", "EXC", "PCG"],
    "reits":      ["O", "PLD", "SPG", "WELL", "AMT", "VNO"],
    "airlines":   ["DAL", "UAL", "LUV", "AAL", "ALK", "JBLU"],
    "industrial": ["CAT", "DE", "GE", "HON", "MMM", "UPS"],
}

SYMBOL_TO_SECTOR = {sym: sector for sector, syms in STOCK_UNIVERSE.items() for sym in syms}
ALL_SYMBOLS      = [sym for syms in STOCK_UNIVERSE.values() for sym in syms]

# ── FROZEN RULEBOOK THRESHOLDS (do not change) ───────────────────────────────
BAH_EXCLUSION_THRESHOLD = 300   # Finding #1: exclude strong-trend stocks
RSI_TRACK_A_ENTRY       = 30    # Track A entry: RSI < 30 + slope up
RSI_TRACK_B_MAX         = 40    # Track B entry: RSI 30-40 + slope up
RSI_EXIT_TRIGGER        = 60    # Exit rule: RSI > 60
RSI_EXIT_WARNING        = 55    # Approaching exit: RSI > 55 (warn)


# ── RSI CALCULATION ───────────────────────────────────────────────────────────
def calculate_rsi(closes: list, period: int = 14):
    """
    Wilder's smoothed RSI — matches TechnicalIndicators.CalculateRsiSeries() in the backend.

    Returns: (current_rsi, previous_rsi, slope) — all rounded to 1 or 2 decimal places.
             Returns (None, None, None) if insufficient data.
    """
    if len(closes) < period + 2:
        return None, None, None

    deltas = [closes[i] - closes[i - 1] for i in range(1, len(closes))]
    gains  = [max(d, 0.0)  for d in deltas]
    losses = [abs(min(d, 0.0)) for d in deltas]

    # Initial average (SMA of first `period` bars)
    avg_gain = sum(gains[:period])  / period
    avg_loss = sum(losses[:period]) / period

    rsi_series = []
    for i in range(period, len(gains)):
        # Calculate RSI from current averages
        if avg_loss == 0:
            rsi_series.append(100.0)
        else:
            rs = avg_gain / avg_loss
            rsi_series.append(round(100.0 - (100.0 / (1.0 + rs)), 1))

        # Wilder's smoothing for next iteration
        avg_gain = (avg_gain * (period - 1) + gains[i])  / period
        avg_loss = (avg_loss * (period - 1) + losses[i]) / period

    if len(rsi_series) < 2:
        return None, None, None

    current_rsi  = round(rsi_series[-1], 1)
    previous_rsi = round(rsi_series[-2], 1)
    slope        = round(current_rsi - previous_rsi, 2)

    return current_rsi, previous_rsi, slope


# ── SIGNAL CLASSIFICATION (4-state pipeline) ──────────────────────────────────
def classify_signal(rsi, slope, bah_return):
    """
    Applies the Frozen Rulebook. Returns signal label.

    🔴 Entry Signal  — RSI < 30 AND slope > 0   (Track A, validated baseline)
    🧪 Experimental  — RSI 30–40 AND slope > 0  (Track B, separate experiment)
    🟡 Watching      — RSI < 40 AND slope ≤ 0   (monitor, no action)
    ⚪ No Setup      — RSI ≥ 40                  (nothing to do)
    ✖  Excluded      — B&H > 300% (Finding #1)
    """
    if bah_return > BAH_EXCLUSION_THRESHOLD:
        return "Excluded"

    if rsi is None:
        return "No Data"

    if rsi < RSI_TRACK_B_MAX:
        if slope is not None and slope > 0:
            return "Entry Signal" if rsi < RSI_TRACK_A_ENTRY else "Experimental"
        else:
            return "Watching"

    return "No Setup"


# ── SCREENER ──────────────────────────────────────────────────────────────────
def run_screener():
    """Fetch 10-year history for all 60 stocks and classify each."""
    print(f"[screener] Fetching data for {len(ALL_SYMBOLS)} stocks...")
    results = []

    for i, symbol in enumerate(ALL_SYMBOLS, 1):
        try:
            ticker = yf.Ticker(symbol)
            hist   = ticker.history(period="10y")

            if hist.empty or len(hist) < 20:
                print(f"  [{i:02d}/{len(ALL_SYMBOLS)}] {symbol}: insufficient data ({len(hist)} bars) — skip")
                continue

            closes = [float(c) for c in hist["Close"].tolist()]

            # 10-year Buy & Hold return
            bah_return = round(((closes[-1] - closes[0]) / closes[0]) * 100, 1)

            trend_bucket = (
                "Weak (<100%)"       if bah_return < 100  else
                "Medium (100–300%)"  if bah_return < 300  else
                "Strong (>300%)"
            )

            current_rsi, previous_rsi, slope = calculate_rsi(closes)
            signal = classify_signal(current_rsi, slope, bah_return)

            results.append({
                "symbol":       symbol,
                "sector":       SYMBOL_TO_SECTOR.get(symbol, "unknown"),
                "bah_return":   bah_return,
                "trend_bucket": trend_bucket,
                "current_rsi":  current_rsi,
                "previous_rsi": previous_rsi,
                "rsi_slope":    slope,
                "signal":       signal,
                "passes":       signal not in ("Excluded",),
            })

            status_char = {"Entry Signal": "🔴", "Experimental": "🧪", "Watching": "🟡", "Excluded": "✖"}.get(signal, "⚪")
            print(f"  [{i:02d}/{len(ALL_SYMBOLS)}] {symbol:6s}  RSI {str(current_rsi):>5}  {status_char} {signal}")

        except Exception as e:
            print(f"  [{i:02d}/{len(ALL_SYMBOLS)}] {symbol}: ERROR — {e}")

    return results


# ── ALPACA ────────────────────────────────────────────────────────────────────
def get_alpaca_status():
    """Fetch portfolio value and open positions from Alpaca."""
    try:
        client    = TradingClient(API_KEY, SECRET_KEY, paper=PAPER)
        account   = client.get_account()
        positions = client.get_all_positions()

        return {
            "portfolio_value": float(account.portfolio_value),
            "cash":            float(account.cash),
            "pl_today":        float(account.equity) - float(account.last_equity),
            "positions": [
                {
                    "symbol":  p.symbol,
                    "qty":     int(float(p.qty)),
                    "avg_cost": float(p.avg_entry_price),
                    "current":  float(p.current_price),
                    "pl":       float(p.unrealized_pl),
                }
                for p in positions
            ],
        }
    except Exception as e:
        print(f"  [alpaca] ERROR — {e}")
        return None


# ── REPORT BUILDER ────────────────────────────────────────────────────────────
def build_report(screener_results, alpaca_data):
    today = datetime.now().strftime("%Y-%m-%d")
    now   = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # RSI lookup map (symbol → rsi) from screener — same data source for positions
    rsi_map = {r["symbol"]: r["current_rsi"] for r in screener_results}

    # Classify screener outputs
    entry_signals   = [r for r in screener_results if r["signal"] == "Entry Signal"]
    experimentals   = [r for r in screener_results if r["signal"] == "Experimental"]
    watching        = [r for r in screener_results if r["signal"] == "Watching"]
    candidates      = [r for r in screener_results if r["passes"]]
    excluded        = [r for r in screener_results if not r["passes"]]

    # Classify open positions
    exit_triggered   = []
    exit_approaching = []
    holds            = []

    if alpaca_data:
        for pos in alpaca_data["positions"]:
            sym = pos["symbol"]
            rsi = rsi_map.get(sym)
            if rsi is not None and rsi > RSI_EXIT_TRIGGER:
                exit_triggered.append((sym, rsi, pos))
            elif rsi is not None and rsi > RSI_EXIT_WARNING:
                exit_approaching.append((sym, rsi, pos))
            else:
                holds.append((sym, rsi, pos))

    # Determine overall state
    if exit_triggered:
        overall_state, emoji = "EXIT TRIGGERED", "🔴"
    elif entry_signals:
        overall_state, emoji = "ENTRY SIGNAL", "🔴"
    elif exit_approaching:
        overall_state, emoji = "EXIT APPROACHING", "🟡"
    elif experimentals:
        overall_state, emoji = "EXPERIMENTAL SIGNAL", "🧪"
    elif watching:
        overall_state, emoji = "WATCHING", "🟡"
    else:
        overall_state, emoji = "NO ACTION", "🟢"

    # ── Build plain-language text ─────────────────────────────────────────────
    lines = []
    lines.append(f"── Daily Agent Report — {today} {'─' * 30}")
    lines.append(f"{emoji} {overall_state}")
    lines.append("")

    # Screener summary
    lines.append(f"Screener: {len(screener_results)} stocks | {len(candidates)} candidates | {len(excluded)} excluded (Finding #1: B&H >300%)")
    lines.append("")

    if entry_signals:
        lines.append(f"🔴 Entry Signals — Track A ({len(entry_signals)} found):")
        for r in sorted(entry_signals, key=lambda x: x["current_rsi"] or 99):
            lines.append(f"   {r['symbol']:6s}  RSI {r['current_rsi']:>5}  slope {r['rsi_slope']:>+6.2f}  sector: {r['sector']:<12}  B&H {r['bah_return']:>6.0f}%")
            lines.append(f"          → Qualifies for Track A entry per Frozen Rulebook. Review and confirm.")
        lines.append("")

    if experimentals:
        lines.append(f"🧪 Experimental Signals — Track B ({len(experimentals)} found):")
        for r in sorted(experimentals, key=lambda x: x["current_rsi"] or 99):
            lines.append(f"   {r['symbol']:6s}  RSI {r['current_rsi']:>5}  slope {r['rsi_slope']:>+6.2f}  sector: {r['sector']:<12}  B&H {r['bah_return']:>6.0f}%")
            lines.append(f"          → Track B candidate. Log separately from Track A results.")
        lines.append("")

    if watching:
        lines.append(f"🟡 Watching — RSI falling, not yet actionable ({len(watching)} stocks):")
        for r in sorted(watching, key=lambda x: x["current_rsi"] or 99):
            lines.append(f"   {r['symbol']:6s}  RSI {r['current_rsi']:>5}  slope {r['rsi_slope']:>+6.2f}  — monitor")
        lines.append("")

    if not entry_signals and not experimentals and not watching:
        lines.append("No qualifying signals. Nothing to do today.")
        lines.append("")

    # Open positions
    lines.append(f"── Open Positions {'─' * 44}")
    if alpaca_data and alpaca_data["positions"]:
        for sym, rsi, pos in exit_triggered:
            lines.append(f"  🔴 {sym}  RSI {rsi}  P&L ${pos['pl']:>+8.2f}  → EXIT TRIGGERED (RSI > {RSI_EXIT_TRIGGER})")
            lines.append(f"     Run alpaca_trader.py → sell_market('{sym}', {pos['qty']})")
        for sym, rsi, pos in exit_approaching:
            lines.append(f"  🟡 {sym}  RSI {rsi}  P&L ${pos['pl']:>+8.2f}  → Approaching exit (RSI > {RSI_EXIT_WARNING}). Check tomorrow.")
        for sym, rsi, pos in holds:
            rsi_str = f"{rsi}" if rsi is not None else "N/A"
            lines.append(f"  ⚪ {sym}  RSI {rsi_str:>5}  P&L ${pos['pl']:>+8.2f}  → HOLD (exit at RSI > {RSI_EXIT_TRIGGER})")
        lines.append("")
        lines.append(f"  Portfolio: ${alpaca_data['portfolio_value']:>12,.2f}  |  Cash: ${alpaca_data['cash']:>12,.2f}  |  Today P&L: ${alpaca_data['pl_today']:>+8.2f}")
    else:
        lines.append("  No open positions (or Alpaca unreachable).")
    lines.append(f"{'─' * 62}")
    lines.append(f"Generated: {now}")

    text_report = "\n".join(lines)

    # ── Build JSON report ─────────────────────────────────────────────────────
    json_report = {
        "date":             today,
        "generated_at":     now,
        "overall_state":    overall_state,
        "screener": {
            "total_screened":  len(screener_results),
            "total_candidates": len(candidates),
            "total_excluded":  len(excluded),
            "entry_signals":   [{"symbol": r["symbol"], "rsi": r["current_rsi"], "slope": r["rsi_slope"], "sector": r["sector"]} for r in entry_signals],
            "experimentals":   [{"symbol": r["symbol"], "rsi": r["current_rsi"], "slope": r["rsi_slope"], "sector": r["sector"]} for r in experimentals],
            "watching":        [{"symbol": r["symbol"], "rsi": r["current_rsi"], "slope": r["rsi_slope"]} for r in watching],
        },
        "positions": {
            "exit_triggered":   [{"symbol": sym, "rsi": rsi, "pl": pos["pl"]} for sym, rsi, pos in exit_triggered],
            "exit_approaching": [{"symbol": sym, "rsi": rsi, "pl": pos["pl"]} for sym, rsi, pos in exit_approaching],
            "holds":            [{"symbol": sym, "rsi": rsi, "pl": pos["pl"]} for sym, rsi, pos in holds],
            "portfolio_value":  alpaca_data["portfolio_value"] if alpaca_data else None,
            "pl_today":         alpaca_data["pl_today"] if alpaca_data else None,
        },
    }

    return text_report, json_report


# ── TRADE JOURNAL ────────────────────────────────────────────────────────────
def append_journal(json_report: dict):
    """
    Appends one line to trade_journal.log — the permanent record for Phase 2.
    Never overwrites. Each line is self-contained and human-readable.

    Format:
      DATE | STATE | SCREENER SUMMARY | POSITIONS | ACTION
    """
    date  = json_report["date"]
    state = json_report["overall_state"]

    sc    = json_report["screener"]
    entry_syms = ", ".join(s["symbol"] for s in sc["entry_signals"]) or "none"
    exp_syms   = ", ".join(s["symbol"] for s in sc["experimentals"])  or "none"
    watch_syms = ", ".join(s["symbol"] for s in sc["watching"])       or "none"

    screener_summary = (
        f"Screened {sc['total_screened']} | "
        f"Entry: {entry_syms} | "
        f"Experimental: {exp_syms} | "
        f"Watching: {watch_syms}"
    )

    pos   = json_report["positions"]
    holds = " | ".join(
        f"{p['symbol']} RSI {p['rsi']} P&L ${p['pl']:+.2f} HOLD"
        for p in pos["holds"]
    ) or "none"
    exits = " | ".join(
        f"{p['symbol']} RSI {p['rsi']} EXIT TRIGGERED"
        for p in pos["exit_triggered"]
    )
    pos_summary = exits + (" | " if exits and holds else "") + holds

    action = "none"
    if pos["exit_triggered"]:
        syms = ", ".join(p["symbol"] for p in pos["exit_triggered"])
        action = f"EXIT ALERT — {syms} RSI > 60"
    elif sc["entry_signals"]:
        action = f"ENTRY SIGNAL — {entry_syms}"

    pl_today = f"${pos['pl_today']:+.2f}" if pos.get("pl_today") is not None else "N/A"

    line = (
        f"{date} | {state:<22} | {screener_summary} | "
        f"Positions: {pos_summary} | P&L today: {pl_today} | Action: {action}\n"
    )

    with open(JOURNAL_FILE, "a", encoding="utf-8") as f:
        f.write(line)

    print(f"[journal] Appended to {JOURNAL_FILE.name}")


# ── WINDOWS TOAST NOTIFICATION ───────────────────────────────────────────────
def send_toast(title: str, message: str):
    """
    Send a Windows toast notification via PowerShell.
    No extra libraries required — works on Windows 10/11.
    Only called when overall_state requires action (not on NO ACTION or WATCHING).
    """
    # Escape single quotes for PowerShell
    title   = title.replace("'", "\\'")
    message = message.replace("'", "\\'")

    ps = f"""
Add-Type -AssemblyName System.Windows.Forms
$notify = New-Object System.Windows.Forms.NotifyIcon
$notify.Icon = [System.Drawing.SystemIcons]::Information
$notify.Visible = $true
$notify.ShowBalloonTip(10000, '{title}', '{message}', [System.Windows.Forms.ToolTipIcon]::Info)
Start-Sleep -Seconds 12
$notify.Dispose()
"""
    try:
        subprocess.Popen(
            ["powershell", "-WindowStyle", "Hidden", "-Command", ps],
            creationflags=subprocess.CREATE_NO_WINDOW if hasattr(subprocess, "CREATE_NO_WINDOW") else 0
        )
        print(f"[notify] Toast sent: {title}")
    except Exception as e:
        print(f"[notify] Toast failed (non-critical): {e}")


def maybe_notify(overall_state: str, entry_signals: list, exit_triggered: list, exit_approaching: list):
    """
    Send a toast only when action is required. Silent on NO ACTION and WATCHING.
    entry_signals / exit_triggered / exit_approaching are lists of dicts from json_report.
    """
    if overall_state == "EXIT TRIGGERED":
        symbols = ", ".join(p["symbol"] for p in exit_triggered)
        send_toast(
            "MyAIAgent — EXIT TRIGGERED",
            f"{symbols} RSI > 60. Open alpaca_trader.py and run sell_market()."
        )
    elif overall_state == "ENTRY SIGNAL":
        symbols = ", ".join(r["symbol"] for r in entry_signals)
        send_toast(
            "MyAIAgent — Entry Signal",
            f"{symbols} qualifies for Track A entry. Review and confirm per Rulebook."
        )
    elif overall_state == "EXIT APPROACHING":
        symbols = ", ".join(p["symbol"] for p in exit_approaching)
        send_toast(
            "MyAIAgent — Exit Approaching",
            f"{symbols} RSI > 55. Check again tomorrow."
        )
    elif overall_state == "EXPERIMENTAL SIGNAL":
        symbols = ", ".join(r["symbol"] for r in entry_signals)
        send_toast(
            "MyAIAgent — Experimental Signal",
            f"{symbols} qualifies for Track B. Log separately."
        )
    # NO ACTION and WATCHING: silent — no toast


# ── MAIN ──────────────────────────────────────────────────────────────────────
def main():
    print(f"\n{'═' * 62}")
    print(f"  Daily Agent — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'═' * 62}\n")

    # 1. Screener
    screener_results = run_screener()
    print(f"\n[screener] Done — {len(screener_results)} stocks processed.\n")

    # 2. Alpaca
    print("[alpaca] Fetching positions...")
    alpaca_data = get_alpaca_status()
    if alpaca_data:
        print(f"[alpaca] Portfolio: ${alpaca_data['portfolio_value']:,.2f} | {len(alpaca_data['positions'])} open position(s).")
    print()

    # 3. Build report
    text_report, json_report = build_report(screener_results, alpaca_data)

    # 4. Write outputs
    OUTPUT_FILE.write_text(text_report, encoding="utf-8")
    REPORT_FILE.write_text(json.dumps(json_report, indent=2, ensure_ascii=False), encoding="utf-8")

    # 5. Print to console
    print(f"\n{'═' * 62}")
    print(text_report)
    print(f"\n[daily_agent] Written to {OUTPUT_FILE.name}")
    print(f"[daily_agent] JSON saved to {REPORT_FILE.name}")

    # 6. Append to trade journal
    append_journal(json_report)

    # 7. Toast notification (only fires when action is needed)
    # Reads from json_report — no duplicate classification logic
    maybe_notify(
        overall_state    = json_report["overall_state"],
        entry_signals    = json_report["screener"]["entry_signals"],
        exit_triggered   = json_report["positions"]["exit_triggered"],
        exit_approaching = json_report["positions"]["exit_approaching"],
    )


if __name__ == "__main__":
    main()
