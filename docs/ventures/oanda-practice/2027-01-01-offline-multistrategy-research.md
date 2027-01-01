# FX multi-strategy offline research — 2027-01-01

## Authority and scope
Research only. No broker calls, GitHub Actions dispatch, credentials, orders, forward-demo activation, production deployment, or modification of `PAUSE_AUTONOMY`. Existing corporate emergency pause remains binding.

## Verified code inventory
- `experiments/oanda_demo/lab.py`: EUR_USD H1 read-only Practice reader and bounded baseline replay.
- `experiments/oanda_demo/tournament.py`: four-pair H1 tournament with bid/ask OHLC, finite quote checks, stop-first ambiguity convention, and transaction-cost modeling.
- `experiments/oanda_demo/wave4_evaluate.py`: JPY-cross H4 breadth candidate with chronological holdout.
- `experiments/oanda_demo/read_only_fetch.py`: GET-only EUR_USD snapshot path.
- `docs/strategy/CE4D_BROKER_WORKFLOW_PAUSE.md`: documented fail-closed broker-workflow guard and remaining governance blockers.

## Historical rejection evidence
- Wave 1: 56 candidates; none passed development and validation.
- Wave 2: GBP_USD H1 preholdout +24.154102R; sealed holdout +2.575568R base / -0.295263R stressed: REJECT.
- Wave 3: GBP_AUD H4 preholdout +27.243756R; sealed holdout -4.002911R base / -7.492293R eight-pip stress: REJECT.
- Wave 4: USD_JPY H4 preholdout +37.189R; sealed holdout -3.062R base / -7.101R eight-pip stress: REJECT.
Opened holdouts cannot be recycled as unseen data.

## Candidate research registry — all UNVALIDATED
1. Sniper A: London pre-session liquidity sweep/reversal; 15m; stop 1.25 ATR; target 2.5R; max hold 3h.
2. Sniper B: sweep + structural reversal confirmation + volatility filter.
3. Scalp A: 1m 30-bar statistical exhaustion/reversal; stop 1.5 ATR; target 1.5R; max hold 12m.
4. Scalp B: spread-normalized pullback continuation.
5. Day A: 5m London opening range continuation; slope filter; stop 1.5 ATR; target 2R; max hold 3h.
6. Day B: opening range breakout + volatility expansion + higher-timeframe trend.

Research universe: EUR_USD, GBP_USD, USD_JPY, AUD_USD, USD_CAD, USD_CHF, NZD_USD. No pair-specific promotion before sealed testing.

## Dependencies and acceptance gates
1. Obtain legally usable, timestamped bid/ask market data; target >=30 months per pair and 1m or finer for scalping. Record source, license, SHA256, timezone, gaps, duplicate counts, crossed markets, and price conventions. NOT DONE.
2. Build offline-only adapter into existing `Bar`/`Features` machinery, preserving pair-specific pip sizes and calendar/DST handling. NOT DONE.
3. Write deterministic signal and execution tests: prior-bar-only signals, next executable quote entry, spread/slippage, gap-through-stop, same-bar stop-first, no weekend/rollover fills, Friday exit, no overlapping positions, correct R denominators. NOT DONE.
4. Seal chronological holdout *before* optimizing candidates. Report cost tiers, trade counts, profit factor, net expectancy with block-bootstrap lower 95% bound, drawdown, regime and pair breakdown, and multiple-comparison adjustment. NOT DONE.
5. Require positive stressed unseen net profit, PF >1.20, positive lower 95% expectancy bound, and regime/multiple-test gates; independent critic >9/10; forward demo only after separate governance clearance. NOT DONE.

## Internal review and limitations
Source inspection confirms existing components are reusable, but the H1/H4 candle replay cannot establish 1m scalp execution quality. The previously reported offline validator tests have not been rerun here. No real dataset was ingested, no strategy was backtested in this phase, and no profitability claim is justified.

## Next executable action
Implement and test an offline adapter for local historical bid/ask data; avoid all network paths and any broker workflows. Preserve the emergency pause.
