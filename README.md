# WAO Checker Agent
Human-guided checker: verifies claims/tasks, issues receipts. Built for Fly Hack-mas (Sprite+connector) and Future AGI Hacks (eval/tracing). Reviewer != contributor; checker separate from both; exact amount+payee needs human sign-off; no income/token-promise language; unsupported claims are CONDITIONAL, self-review/promise language FAIL.

## Run
    python3 demo.py                      # 4 cases PASS/CONDITIONAL/FAIL/FAIL
    python3 -m src.checker examples/claim.json
    python3 tests/test_checker.py        # no pytest needed; 12 tests
    cd rust && cargo test                # 3 tests; verified on Sprite Dec 26

## Layout
- `src/checker.py` — `check(claim)` + `verify_receipt(receipt)` (Python mirror of Rust invariants)
- `rust/src/lib.rs` — ORACLE invariants, typed; uncompiled here (no cargo)
- `examples/claim.json` — PASS example, receipt 4f67b13eaee215c8
- `PLAN.md` — Hack-mas/Future AGI rules, timeline, gates
- `CHECKER-RECEIPT-2026-12-26.md` — latest verification receipt

## Gates
No signup/spend/post/submit/merge/deploy without Greg. No keys in repo/Sprite. WAO MCP receipts only via existing authenticated identity through secure form.
