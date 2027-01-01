"""Offline-only bid/ask OHLC CSV adapter; no network or credentials."""
from __future__ import annotations
import csv
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import math
from pathlib import Path

PAIRS = frozenset(("EUR_USD","GBP_USD","USD_JPY","AUD_USD","USD_CAD","USD_CHF","NZD_USD"))
FIELDS = ("time","bid_o","bid_h","bid_l","bid_c","ask_o","ask_h","ask_l","ask_c")

class DataIntegrityError(ValueError):
    pass

@dataclass(frozen=True)
class OfflineBar:
    time: datetime
    bid_o: float
    bid_h: float
    bid_l: float
    bid_c: float
    ask_o: float
    ask_h: float
    ask_l: float
    ask_c: float

def _number(value, field):
    try:
        n = float(value)
    except (ValueError, TypeError):
        raise DataIntegrityError(f"Invalid {field}") from None
    if not math.isfinite(n) or n <= 0:
        raise DataIntegrityError(f"Nonpositive/nonfinite {field}")
    return n

def load_bidask_csv(path, instrument):
    """Load ordered quotes; reject bad values. Returns (bars, provenance)."""
    if instrument not in PAIRS:
        raise DataIntegrityError("Instrument not in research universe")
    source = Path(path)
    digest = hashlib.sha256()
    with source.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024*1024), b""):
            digest.update(chunk)
    bars = []
    with source.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None or set(reader.fieldnames) != set(FIELDS) or len(reader.fieldnames) != len(FIELDS):
            raise DataIntegrityError("Exact bid/ask OHLC CSV header required")
        for rownum, row in enumerate(reader, 2):
            try:
                stamp = datetime.fromisoformat(row["time"].replace("Z","+00:00"))
                if stamp.tzinfo is None or stamp.utcoffset() is None:
                    raise ValueError("Timezone required")
                stamp = stamp.astimezone(timezone.utc)
                v = {field: _number(row[field], field) for field in FIELDS[1:]}
            except (ValueError, TypeError, AttributeError, KeyError) as exc:
                raise DataIntegrityError(f"Invalid row {rownum}: {exc}") from None
            for side in ("bid","ask"):
                o,h,l,c = (v[f"{side}_{x}"] for x in "ohlc")
                if l > min(o,c) or h < max(o,c) or l > h:
                    raise DataIntegrityError(f"Invalid {side} OHLC at row {rownum}")
            if any(v[f"ask_{x}"] < v[f"bid_{x}"] for x in "ohlc"):
                raise DataIntegrityError(f"Crossed quote at row {rownum}")
            if bars and stamp <= bars[-1].time:
                raise DataIntegrityError(f"Duplicate/out-of-order timestamp at row {rownum}")
            bars.append(OfflineBar(time=stamp, **v))
    if not bars:
        raise DataIntegrityError("Empty dataset")
    return tuple(bars), {"instrument":instrument,"sha256":digest.hexdigest(),"bars":len(bars),
        "first_utc":bars[0].time.isoformat(),"last_utc":bars[-1].time.isoformat(),
        "source":str(source),"coverage_approved":False}

def offline_features(path, instrument):
    """Adapt validated local bars to the existing tournament Features."""
    bars, provenance = load_bidask_csv(path, instrument)
    from .tournament import Bar, build_features
    return build_features(tuple(Bar(**vars(b)) for b in bars)), provenance
