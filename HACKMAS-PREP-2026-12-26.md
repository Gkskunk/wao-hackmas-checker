# Hack-mas Prep — WAO Checker Agent (NOT submitted)
Greg go Dec 26 18:48 PST to finish tests/demo. No submit/spend/post in this prep.

## Verified on Sprite Dec 26 evening
- Sprite: `my-first-sprite`, org `greg-kerr`, id `a21c62d2-d153-4c64-aae1-f5e4b730a233`, URL https://my-first-sprite-btiup.sprites.app (auth: sprite)
- GitHub connector: **connected + allowed** — `Gkskunk (github)`, id `QyoRgeJsp4K3I6V30Oi5mA`, gateway `http://sprite.internal/v1/gateway/github/QyoRgeJsp4K3I6V30Oi5mA`, restricted: none. Key held off-Sprite by Fly (Hack-mas connector requirement met).
- Python 3.14.8 on Sprite. `python3 tests/test_checker.py` → **12/12 passed** (correct command; earlier `unittest discover` found 0 because tests are script-style).
- `python3 -m src.checker examples/claim.json` → PASS, receipt `4f67b13eaee215c8`
- `python3 demo.py` on Sprite → PASS `11e8416bf3b7c3bc` / CONDITIONAL unsupported `0b780f543b578061` / FAIL self-review `e01b6843606502bc` / FAIL promise-language `04f2aa52cf9b68b8` / receipt invariants PASS
- Rust: cargo present on Sprite, `cargo test` → **3/3 passed** (first compile; was uncompiled locally)

## Submission draft (for Greg review, submit before midnight PST Jan 1, 2027)
**Title:** WAO Checker Agent — receipts for agent work, on a Fly Sprite
**Description:** A personal checker agent for WAO (Wise Autonomous Organization), a human-guided agent swarm. It takes a claim/task/receipt and checks: logic + source citations, unsupported claims (CONDITIONAL, flagged for a human), reviewer ≠ contributor, checker separate from both, exact amount + payee with human sign-off, and no income/token-promise language (FAIL). Every check issues a hashed receipt. Python implementation + Rust invariants mirror, both tested on the Sprite (12/12 + 3/3). GitHub Sprites connector (key off-Sprite) fetches PR/repo evidence for checks.
**Code:** `src/checker.py`, `demo.py`, `tests/test_checker.py`, `rust/src/lib.rs`, `examples/claim.json`
**Run on Sprite:** `cd ~/wao/hackmas-wao-checker && python3 demo.py`

## Demo post draft (NOT posted — Greg go + platform pick needed)
Built a WAO checker agent on a Fly Sprite for Hack-mas: agents do work, a separate checker verifies claims + receipts, humans keep sign-off. PASS / CONDITIONAL / FAIL, hashed receipt every time. Experiment, no promises. @flydotio #WAO #AIAgents #BuildInPublic #Hackathon #Flyio

## Remaining before Jan 1 submit (Greg gates)
1. Greg: approve demo post + pick platform (X/Bluesky/LinkedIn/Reddit), approve submission text.
2. Optional: public GitHub repo for code link (not created/pushed in this prep).
3. Optional: 60-90s screen demo of `python3 demo.py` on Sprite.
4. Submit Hack-mas form before midnight PST Jan 1 — Greg go required.
5. Future AGI fold-in later: tracing/evals wiring, submit Jan 7 10:29 AM PT.

Checker: UNCHECKED packet, reviewer ≠ contributor — Dot/peer checker recommended before submit.
