"""Offline data-adapter regression tests; no network or credentials."""
import csv
import tempfile
import unittest
from pathlib import Path
from datetime import datetime, timezone, timedelta
from experiments.oanda_demo.offline_market_data import load_bidask_csv, DataIntegrityError, FIELDS

class OfflineMarketDataTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name)/"prices.csv"
        self.rows = [dict(time=(datetime(2026,1,5,tzinfo=timezone.utc)+timedelta(minutes=i)).isoformat(),
            bid_o="1.1000",bid_h="1.1005",bid_l="1.0995",bid_c="1.1002",
            ask_o="1.1001",ask_h="1.1006",ask_l="1.0996",ask_c="1.1003") for i in range(20)]
    def write(self, rows=None):
        with self.path.open("w",newline="") as f:
            w=csv.DictWriter(f,fieldnames=FIELDS)
            w.writeheader()
            w.writerows(self.rows if rows is None else rows)
    def rejects(self):
        self.write()
        with self.assertRaises(DataIntegrityError):
            load_bidask_csv(self.path,"EUR_USD")
    def test_load_and_provenance(self):
        self.write()
        bars,p=load_bidask_csv(self.path,"EUR_USD")
        self.assertEqual(len(bars),20)
        self.assertEqual(len(p["sha256"]),64)
        self.assertFalse(p["coverage_approved"])
    def test_nan(self):
        self.rows[2]["bid_o"]="nan"
        self.rejects()
    def test_crossed(self):
        self.rows[2]["ask_c"]="1.0000"
        self.rejects()
    def test_duplicate(self):
        self.rows[2]["time"]=self.rows[1]["time"]
        self.rejects()
    def test_naive_timestamp(self):
        self.rows[2]["time"]="2026-01-05T00:02:00"
        self.rejects()
    def test_bad_ohlc(self):
        self.rows[2]["bid_h"]="1.0990"
        self.rejects()
    def test_pair_restriction(self):
        self.write()
        with self.assertRaises(DataIntegrityError):
            load_bidask_csv(self.path,"GBP_AUD")
    def test_empty(self):
        self.write([])
        with self.assertRaises(DataIntegrityError):
            load_bidask_csv(self.path,"EUR_USD")
    def test_nonfinite_infinity(self):
        self.rows[2]["ask_h"]="inf"
        self.rejects()

if __name__=="__main__":
    unittest.main()
