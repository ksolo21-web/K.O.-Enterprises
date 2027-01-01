# FX real-market recovery follow-up — 2027-01-01

Status: RESEARCH ONLY / NO-GO. Broker safeguards and emergency pause unchanged.

Recovered local ZIP contains the offline replay and quality validation harness. Baseline 41/41 tests pass, but raw quote CSV is absent; the 269,999-tick source and historical returns cannot be independently reproduced from the ZIP alone. All 21 pair/strategy hypotheses remain NOT_VALIDATED.

Local continuation added `data_readiness.py` and `test_data_readiness.py` (4 new tests); 45/45 tests passed locally. Gate fails closed on missing seven-pair metadata, unverifiable licensing or source hashes, missing minute coverage, incomplete day counts, and unsealed holdouts. No GitHub CI run or independent agent review is claimed for these local changes. Full code and test logs are in the separately delivered continuation ZIP, not this documentation-only commit.

Prior smoke evidence: EURUSD three weekdays, day candidate +1.85577R across four trades at baseline, scalp negative at 1.5x costs, sniper zero trades. Historical claims only, not profitable edge validation. Source is third-party Dukascopy-derived data, not OANDA quotes.

Next: obtain authorized multi-pair historical bid/ask quotes with provenance and licensing, establish sealed holdouts before evaluation, calibrate OANDA costs under separately approved practice-only governance, and run independent critic. No broker activation.
