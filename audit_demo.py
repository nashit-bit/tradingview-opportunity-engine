"""Synthetic, offline evaluation example. No Pine strategy, signals, or market feed."""
from dataclasses import dataclass
from decimal import Decimal
import json

D = Decimal


@dataclass(frozen=True)
class Bar:
    """Closed one-minute interval with integer seconds relative to a fictional clock."""
    start: int
    high: Decimal
    low: Decimal
    close: Decimal


def check_bars(bars):
    previous = None
    for b in bars:
        if b.start % 60 or not all(x.is_finite() for x in (b.high, b.low, b.close)):
            raise ValueError("invalid bar")
        if not b.low <= b.close <= b.high or (previous is not None and b.start <= previous):
            raise ValueError("invalid or unordered bar")
        previous = b.start


def full_bars(bars, start, end):
    """Only intervals wholly contained in the elapsed observation window."""
    check_bars(bars)
    if end <= start:
        raise ValueError("invalid window")
    return [b for b in bars if b.start >= start and b.start + 60 <= end]


def expected_starts(start, end):
    first = ((start + 59) // 60) * 60
    return range(first, end - 59, 60)


def find_touch(bars, alert_time, zone_low, zone_high, end):
    """First observed post-alert intersection; gaps prevent a claim of first true touch."""
    if not (zone_low.is_finite() and zone_high.is_finite() and zone_low <= zone_high):
        raise ValueError("invalid zone")
    observed = {b.start: b for b in full_bars(bars, alert_time, end)}
    gap = False
    for t in expected_starts(alert_time, end):
        b = observed.get(t)
        if b is None:
            gap = True
        elif b.high >= zone_low and b.low <= zone_high:
            return {"status": "observed_touch", "start": t, "close": str(b.close),
                    "preceding_gap": gap}
    return {"status": "unknown_gap" if gap else "no_observed_touch"}


def reaction_race(bars, start, end, baseline, distance, side):
    """Classify first symmetric threshold crossing, without inventing intrabar ordering."""
    if side not in ("LONG", "SHORT") or not (baseline.is_finite() and distance.is_finite()) or distance <= 0:
        raise ValueError("invalid race inputs")
    observed = {b.start: b for b in full_bars(bars, start, end)}
    for t in expected_starts(start, end):
        b = observed.get(t)
        if b is None:
            return "gap"
        up = b.high >= baseline + distance
        down = b.low <= baseline - distance
        if up and down:
            return "ambiguous_same_bar"
        if up or down:
            return "favorable_first" if (up == (side == "LONG")) else "adverse_first"
    return "neither"


def excursions(bars, start, end, baseline, side):
    """Actual observed price excursions; incompleteness is explicit."""
    if side not in ("LONG", "SHORT") or not baseline.is_finite():
        raise ValueError("invalid excursion inputs")
    observed = full_bars(bars, start, end)
    expected = len(expected_starts(start, end))
    result = {"observed": len(observed), "expected": expected,
              "complete": len(observed) == expected}
    if not observed:
        return {**result, "favorable": None, "adverse": None}
    up = max(D(0), max(b.high for b in observed) - baseline)
    down = max(D(0), baseline - min(b.low for b in observed))
    favorable, adverse = (up, down) if side == "LONG" else (down, up)
    return {**result, "favorable": str(favorable), "adverse": str(adverse)}


def reconcile(export, ledger_ids):
    """Compare fictional event IDs; timeouts are not automatically absent rows."""
    if any(status not in ("success", "timeout") for _, status in export):
        raise ValueError("unknown transport status")
    ids = [event for event, _ in export]
    if len(set(ids)) != len(ids):
        raise ValueError("duplicate export IDs; review before counting")
    ledger = set(ledger_ids)
    return {"exported": len(ids), "reported_success": sum(s == "success" for _, s in export),
            "reported_timeout": sum(s == "timeout" for _, s in export),
            "unique_persisted": len(set(ids) & ledger),
            "missing": sorted(set(ids) - ledger),
            "timeout_but_persisted": sum(s == "timeout" and i in ledger for i, s in export)}


def run_demo():
    bars = [Bar(0, D("105"), D("95"), D("103")),  # contains pre-alert activity
            Bar(60, D("103"), D("101"), D("102")),
            Bar(120, D("102"), D("99"), D("101")),
            Bar(180, D("104"), D("100"), D("103")),
            Bar(240, D("106"), D("103"), D("105"))]
    touch = find_touch(bars, 30, D("99"), D("100"), 300)
    start = touch["start"] + 60
    baseline = D(touch["close"])
    return {"mode": "fictional research-method example",
            "touch": touch, "reference_is_not_fill": True,
            "race_after_touch": reaction_race(bars, start, 300, baseline, D("2"), "LONG"),
            "excursions": excursions(bars, start, 300, baseline, "LONG"),
            "delivery_reconciliation": reconcile(
                [("demo-a", "success"), ("demo-b", "timeout"), ("demo-c", "timeout")],
                ["demo-a", "demo-b", "demo-b"])}


if __name__ == "__main__":
    print(json.dumps(run_demo(), indent=2))
