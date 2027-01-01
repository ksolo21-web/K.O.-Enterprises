"""Read-only OANDA Practice snapshot for the explicit demo research exception.

Never imports token_probe's live-fallback diagnosis; account resolution is
Practice-only. Does not submit orders.
"""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
from .lab import LabError
from .practice_only_account import resolve_practice_only
from .tournament import PracticeResearchClient, INSTRUMENTS

def capture(token, configured_account, count=5000):
    account = resolve_practice_only(token, configured_account)
    client = PracticeResearchClient(token, account)
    available = client.available_instruments()
    if not set(INSTRUMENTS).issubset(available):
        raise LabError("Missing one or more approved Practice research instruments.")
    return {"environment":"practice","instruments":{pair:client.candles(pair,count) for pair in INSTRUMENTS}}

def main(argv=None):
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",default="state/oanda-practice-exception-candles.json")
    parser.add_argument("--count",type=int,default=5000)
    args=parser.parse_args(argv)
    if not 1000 <= args.count <= 5000:
        parser.error("Count must be 1000-5000.")
    try:
        result=capture(os.environ.get("OANDA_DEMO_TOKEN"),os.environ.get("OANDA_DEMO_ACCOUNT_ID"),args.count)
        path=Path(args.output)
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(json.dumps(result),encoding="utf-8")
        print("OANDA Practice-only read completed. No order sent.")
        return 0
    except (LabError, OSError, ValueError, TypeError):
        print("OANDA Practice-only read failed; no order sent.")
        return 2

if __name__=="__main__":
    raise SystemExit(main())
