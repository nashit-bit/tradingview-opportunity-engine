# Architecture and engineering notes

**Status:** ongoing development and forward testing. This is a case study of the reviewed December 2026 source copies, not a live recompilation or a public release of the indicators.

## Modules and responsibilities

| Component | Responsibility |
|---|---|
| Gold/FX main indicator (v3.8) | Session-aware multi-timeframe context, structural map, drawings and alert orchestration |
| Gold/FX structural library | Reference/area qualification, role and freshness tracking, encounter state |
| Crypto main indicator (v2.0.1) | UTC-based market context, continuous calendar, liquidity references, chart and alert orchestration |
| Crypto structural library | Crypto-specific reference/area qualification, role and encounter state |
| Shared risk/presentation library | Native one-minute volatility readiness, shock/hold/recovery states, shared visual helpers |
| Crypto profile/presentation library | Profile and drawing responsibilities separated from the main script |
| Webhook + research ledger | Receive, preserve and reconcile event records; support subsequent replay/audit |

The saved Gold/FX main imports its market-specific core and the shared risk library. The saved Crypto main imports its market-specific core, common risk library and profile/presentation module. Four supporting libraries are distinct from older experimental modules. Saved import names and the migrated TradingView publication state are not assumed identical; actual server alert snapshots need separate verification.

## Market-specific timing and data

Gold/FX uses instrument-aware trading-day and completed session/week references with time-zone-aware boundaries. Crypto uses continuous UTC days/weeks, prior-day profile references and confirmed higher-timeframe swing liquidity. Both use context across timeframes, volume-profile estimates, daily VWAP and structural supply/demand areas. Individual reference eligibility and supported roles differ between markets. Chart overlays are a map; not every visible reference is eligible to trigger an alert.

The saved implementations contain lower-timeframe historical evidence, bounded storage/indexed replay and closed-bar/contiguity checks for selected state transitions. This is designed to avoid treating incomplete evidence as confirmed history. It does not establish a universal non-repainting guarantee, complete historical data or tick-level parity.

## From candidate area to notification

1. Build the chart reference map and market-context state.
2. Resolve structural areas and their local opportunity zones, while distinguishing nearby levels from independent supporting evidence.
3. Evaluate context, location history, role transitions, freshness and repeated encounters.
4. Revalidate approach/retest eligibility and classify the conditional opportunity.
5. Apply current risk/delivery conditions; a suppressed candidate is not evidence of a delivered alert.
6. Emit an explanatory notification (local zone, broader context, freshness and relevant references). The trader still needs to assess the actual reaction.

This is intentionally a conceptual pipeline, not the actual private selector's exact ordering or decision rules. The reviewed Crypto source notes that an encounter can be consumed even when risk holds delivery. Suppression does not guarantee subsequent re-alerting.

## Operational failure modes

| Issue | Engineering response / limitation |
|---|---|
| Incomplete native lower-timeframe data | Readiness and gap checks; do not invent missing candles |
| Multiple nearby levels in one encounter | Area/encounter state is intended to reduce redundant alerts; repeat candidates remain under review |
| Sudden volatility expansion | Reactive shock/hold/recovery gate; cannot predict a shock before observed evidence |
| Chart and server alert snapshot differ | Verify actual saved version, inputs and execution context; chart changes are not proof of server-side update |
| Webhook timeout | Reconcile raw export against receiver ledger; timeout may coexist with persisted event |
| No zone contact | Preserve as no observed contact rather than inventing an entry |
| Same-bar threshold crossings | Unknown ordering, not a forced win/loss classification |
| Incomplete replay window | Report coverage and observed excursions, not complete-window results |

The public code is a new **research methodology demonstration**, not the Pine implementation, webhook receiver, or full historical research engine. It does not reproduce the proprietary qualification thresholds, session parameters, scoring, profile binning or alert schema.
