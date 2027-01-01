# OANDA Practice-only exception — owner-requested, pending enforcement review

Owner requested on 2027-01-01 that OANDA demo research and simulated trading be exempted from the K.O. Enterprises global pause. This records the requested scope, not an activated bypass.

## Strict scope
- Allowed once approved: authenticated OANDA **Practice** account reads, historical candles, and bounded simulated orders in that same Practice account.
- Prohibited: `api-fxtrade.oanda.com`, live account discovery, any live order, transfers, deposits, withdrawals, secret disclosure, changes to unrelated workflows, automatic schedules, or production launch.
- Keep `PAUSE_AUTONOMY` and all unrelated company workflow guards intact.
- Dedicated Practice kill switch must default to STOP; no enablement by branch naming or workflow dispatch alone.
- Owner-approved Practice account ID must be matched to an account listed by the Practice endpoint. Never fall back to Live token diagnosis.
- Before any demo order: verify environment, idempotency, no overlapping trades, attached stop, max exposure and daily loss, no weekend/rollover trading, and audit reconciliation.
- Credential-bearing workflow must fail before secrets unless exception authorization, separate review, and enforced repository rulesets are verified.

## Findings from source inspection
`experiments/oanda_demo/token_probe.py` includes a diagnostic call to the live OANDA account-list endpoint after a Practice 401. This is inappropriate for a strictly Practice-only workflow; exception code must use a Practice-only account resolver instead.

`docs/strategy/CE4D_BROKER_WORKFLOW_PAUSE.md` requires independently reviewed source changes, externally enforced branch rules, execution controls and owner approval. The repository's existing CE-4D test intentionally rejects removing the current broker pause guards.

## Activation state
**NOT ACTIVATED**. No OANDA request, demo order, workflow dispatch, or secret access performed. Existing global pause and five fail-closed workflow guards unchanged.

## Next steps
1. Add Practice-only resolver and unit tests, using injected fake HTTP opener; verify it cannot call live host.
2. Add an explicitly scoped exception workflow and fail-closed tests in a reviewed PR; do not weaken global guard tests.
3. Independently verify GitHub rulesets and governance acceptance, then authorize/activate only this exception.
4. Run read-only data acquisition, then strategy replay, then bounded demo orders.

## Acceptance
No claim of profitable strategy without new untouched historical data, stressed holdout results and independent review.
