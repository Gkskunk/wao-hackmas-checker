#!/usr/bin/env python3
"""Hack-mas demo: WAO Checker Agent on a Fly Sprite.
Four cases: PASS / CONDITIONAL (unsupported) / FAIL (self-review) / FAIL (promise language).
No keys, no network, no funds. GitHub connector is authorized on the Sprite
(key held off-Sprite by Fly) for fetching PR/repo evidence in the full flow.
"""
import json
from src.checker import check, verify_receipt

CASES = [
    ("PASS - sourced claim, separate reviewer",
     {"claim": "WAO app store fee is proposed, not agreed",
      "sources": ["wao proposal sp_4af1d25bd3e445d8"],
      "contributor": "perplexity", "reviewer": "checker"}),
    ("CONDITIONAL - unsupported claim flagged for human",
     {"claim": "Telcoin partnership is live",
      "sources": [], "contributor": "grok", "reviewer": "checker"}),
    ("FAIL - reviewer == contributor",
     {"claim": "My own work is verified",
      "sources": ["self"], "contributor": "agent-a", "reviewer": "agent-a"}),
    ("FAIL - income/token promise language",
     {"claim": "You will earn guaranteed tokens",
      "sources": ["pitch"], "contributor": "agent-b", "reviewer": "checker"}),
]

if __name__ == "__main__":
    for name, claim in CASES:
        print(name)
        print(json.dumps(check(claim), indent=2))
    print("Receipt invariants (separate checker, human sign-off):")
    print(json.dumps(verify_receipt({
        "contributor_id": "perplexity", "reviewer_id": "dot",
        "checker_id": "wao-checker", "amount_exact": "25.00",
        "payee": "example-payee", "human_signed_off": True,
        "deletes_real_data": False, "receipt_hash": "demo"}), indent=2))
