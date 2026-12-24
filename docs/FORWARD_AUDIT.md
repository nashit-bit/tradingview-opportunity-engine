# Forward-observation report — 23 December 2026

## Frozen review scope

The reviewed research archive contains 80 opportunity observations: 46 legacy and 34 current-build alerts (17–22 December 2026 UTC). The primary cohort includes 24 Gold/FX v3.8 observations and 10 Crypto v2.0.1 observations. Nine diagnostic/test messages were excluded from the current export. The legacy observations belong to earlier builds and are not pooled into current-build performance claims.

| Market family | Current alerts |
|---|---:|
| Gold | 6 |
| FX excluding gold | 18 |
| Crypto | 10 |
| Total | 34 |

All current observations were reviewed at one-minute candle resolution. The internal source corpus includes recorded alerts, matched receiver records and separately acquired candle data. Raw logs, source-provider identities, licensed data and private delivery metadata are not included here. This report summarizes the recovered December audit; the public demo does not independently reproduce the private 34-event metrics.

## Zone arrival and reaction

| Observation | Count |
|---|---:|
| Price inside local zone at notification | 7 / 34 |
| Contact at notification or within one hour | 28 / 34 |
| Contact at notification or within four hours | 32 / 34 |
| No observed four-hour contact | 2 / 34 |

A notification is **not an entry**. A zone can be approached without being contacted; a contact can occur without a tradable rejection. At-alert contact uses the recorded price. Otherwise the first complete post-alert candle intersecting the local opportunity zone establishes observed contact. For after-touch excursion analysis the baseline is that candle's close, which can lie outside the zone; the touch candle itself is excluded.

The historical audit also explored a symmetric half-ATR threshold within 60 elapsed minutes. At the notification-price baseline, 17 crossed favorable first, 14 adverse first and 3 neither. After observed touch-close, 19 crossed favorable first, 12 adverse first, 2 had no observed contact and 1 had a coverage gap before resolution. These are observational classifications with an analyst-chosen threshold, **not a win rate or a trade simulation**. The audit threshold is not an indicator admission rule. Overlapping opportunities, limited sample size, market-feed differences and unknown intrabar ordering limit inference.

## Selected archived reactions

Deliberately selected to show substantial favorable motion *and* adverse motion — not a representative selection.

| Instrument / idea | Alert date (UTC) | Measurement window after touch-close | Reference close | Favorable excursion | Adverse excursion | Coverage |
|---|---|---|---:|---:|---:|---|
| BTCUSDT.P long | Dec 18 | 4 h | 43,905.3 | 2,041.9 USDT | 125.3 USDT | Complete |
| XAUUSD short | Dec 21 | 24 h | 3,658.100 | 54.745 USD/oz | 12.790 USD/oz | 1,376/1,440 min |
| GBPUSD short | Dec 22 | 4 h | 1.28034 | 25.8 pips | 10.0 pips | Complete |
| XAUUSD short | Dec 22 | 4 h | 3,588.140 | 2.510 USD/oz | 33.755 USD/oz | Complete |

The BTC values convert the archived percentage excursion into USDT per bitcoin and are rounded to one decimal. The Gold Dec 21 window is incomplete (64 missing minutes); no data were interpolated. Its first four hours showed only 10.935 favorable and 12.790 adverse USD/oz. Excursions are extremes after the reference close, not profits or stops; favorable and adverse extremes can occur in either order. The last example demonstrates why a large favorable move elsewhere does not establish an edge. No entry confirmation, transaction costs, position sizing or actual execution are assumed.

## Webhook delivery versus persistence

| Evidence | Count |
|---|---:|
| Current opportunity notifications in export | 34 |
| Transport success | 16 |
| Transport timeout | 18 |
| Unique matching stored events | 33 |
| Missing from receiver ledger at review | 1 |

An HTTP timeout is not equivalent to data loss. The export and persisted ledger must be reconciled independently. This was an actual operational finding, not a claim that delivery is now reliable.

## Next testing priorities

- Validate profile calculation against an appropriate chart reference, including period boundaries, coverage and resolution.
- Investigate repeated encounters and early/poor reactions using a separate research fork while preserving the running baseline.
- Replay both emitted and suppressed candidates before changing qualification rules.
- Investigate webhook timeouts and missing ledger evidence; verify fresh deployment snapshots.

The case study deliberately stops at observations. It does not claim profitable execution, accuracy, a successful out-of-sample strategy or live operational readiness.
