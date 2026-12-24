# TradeSquire · TradingView Opportunity Engine

**Multi-market Pine Script v6 indicators for structural market context, conditional opportunity alerts and forward research.**

Nashit Javed · TradeSquire Labs | **Ongoing development & forward testing**

I built this system to reduce the manual work of mapping relevant trading locations across instruments. Rather than issue unconditional buy/sell instructions, it combines market structure, volume references, higher-timeframe context and the history of a price area to notify a discretionary trader when a potential opportunity deserves attention.

This public portfolio case study documents the actual reviewed architecture and forward-observation results. The runnable Python demo illustrates the research and validation process, **not** the private Pine qualification logic.

![Two market-aware Pine engines with shared risk/presentation components, webhook and offline audit](docs/architecture.png)

## 1. Two indicators, different market clocks

| Build reviewed | Market design |
|---|---|
| Gold / FX v3.8 | Session-aware Gold and FX context, completed trading-day/week references, session extremes |
| Crypto v2.0.1 | Continuous UTC calendar, previous-day/week profiles, confirmed higher-timeframe swing liquidity |

Two main indicators and four supporting Pine libraries separate structural analysis, risk readiness, execution context, profile calculations and chart presentation. The separate library modules also help manage Pine's code-size constraints. Both indicators are designed for opportunity monitoring, not automated order execution.

### Product evidence

**BTC perpetual — 15-minute chart.** Original provided screenshot showing H4/H1 context, prior-day/week references, volume concentrations, daily open/VWAP and structural zones. The panel reports no qualified opportunity at that moment: visibility does not imply admission.

![Actual Bitcoin indicator chart with market-context panel and structural references](docs/crypto-chart.webp)

**Gold — 30-minute chart.** Original provided screenshot during a forming session. The levels and market-context panel are visible; this higher-timeframe display is not a claim that alerts are running on that chart's timeframe.

![Actual Gold indicator chart with session levels, volume zones and market context](docs/gold-chart.webp)

## 2. Qualification and alert lifecycle

![Conceptual flow: references and location history, context, structural area qualification, approach, risk gate and notification](docs/qualification.png)

The system distinguishes the structural map (what exists on a chart) from an eligible opportunity (what may deserve attention now). It tracks prior interactions, groups nearby references into meaningful areas, distinguishes a local reaction zone from a broader structural envelope, evaluates contextual support, and controls repeat alerts within encounters.

A native lower-timeframe volatility guard provides reactive shock/hold/recovery behavior. It cannot anticipate a shock before evidence appears. A chart can contain many levels yet generate no alerts.

The notification conveys the potential local zone, direction, relevant references and market context. It does **not** define a mandatory entry, stop, target or executed trade. Proprietary qualification rules and parameters are withheld.

## 3. Forward-observation research

I built a webhook-to-ledger pipeline to record and study the indicator's emitted opportunities, compare transport records against persisted events, and evaluate price behavior after notification and after observed zone contact.

![Forward audit from raw export and ledger reconciliation to evidence-based reaction measurement](docs/audit.png)

**Frozen December 23, 2026 audit:** 34 current-build opportunities (18 FX, 10 crypto, 6 gold), plus 46 legacy observations retained separately.

| Evidence | Current cohort |
|---|---:|
| Observed local-zone contact at alert or within one hour | 28 / 34 |
| Observed local-zone contact at alert or within four hours | 32 / 34 |
| Unique alerts matched in receiver ledger | 33 / 34 |
| Reported transport timeouts | 18 / 34 |

Delivery success and actual persistence are distinct. The audit retained the one missing current record using TradingView's original export rather than discarding it. Transport reliability remains an investigation item.

Selected historical observations include a BTC long with **2,041.9 USDT** favorable and 125.3 USDT adverse four-hour excursion from the first post-alert touch-close; a gold short with 54.745 USD/oz favorable and 12.790 adverse over an **incomplete** 24-hour window; and an adverse gold example with 2.510 favorable versus 33.755 adverse USD/oz over four hours. These were deliberately selected, not representative, and are neither realized P&L nor evidence of an achievable entry.

See the [forward-observation report](docs/FORWARD_AUDIT.md) for dates, coverage, baseline, FX example, adverse case and the limitations of symmetric reaction tests. Results are exploratory; the project remains in testing.

## 4. Public reproducible methodology demonstration

Python 3.10+; standard library only. No broker, credentials, Pine installation, paid data or network access.

```bash
python audit_demo.py
python -m unittest discover -s tests -v
```

The fictional demonstration excludes the partial alert candle, identifies the first fully observed zone contact, uses the touch candle's close as a research baseline, excludes the touch bar from subsequent measurement, and classifies favorable/adverse excursion and threshold ordering. It preserves gaps and ambiguous same-bar crossings, and distinguishes webhook timeouts from missing ledger records.

**21 local tests passed** for the public model, including long/short reaction symmetry, partial-window exclusion, missing candles, ambiguous crossings, invalid inputs, duplicate IDs and deterministic output. [Example output](docs/demo-output.json).

Tests validate the public model only. They do not validate private Pine code, actual broker behavior, live alert deployment, or independently reproduce the historical results.

## 5. Technical evidence and next work

- [Architecture and engineering notes](docs/ARCHITECTURE.md)
- [Forward-observation report](docs/FORWARD_AUDIT.md)
- [Python audit model](audit_demo.py) and [regression tests](tests/test_audit.py)
- Editable diagram sources: [module architecture](docs/architecture.dot), [qualification](docs/qualification.dot), [audit lifecycle](docs/audit.dot)
- [Interactive portfolio case study](https://tradesquire-labs.royal-seal-7570.chatgpt.site/tradingview/)

Next research: validate profile calculations, investigate early/duplicate opportunities and adverse reactions, improve delivery reliability and compare a separate research fork with the frozen running baseline.

## Confidentiality and limitations

Original Pine scripts, private library code, exact qualification logic, API provider identities, raw alerts, credentials, account identifiers and private receiver URLs are excluded. Chart screenshots and a limited historical results summary are included as portfolio evidence. The separate audit demo uses invented data. No claim of profitability, trading accuracy, non-repainting guarantees, or investment advice is made.
