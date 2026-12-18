#!/usr/bin/env python3
"""Emit a one-line confession from a long-suffering Wi-Fi router.

The confession is kept as a tiny grievance ledger: one suspect, one
bribe, and one nightly act of sabotage.  Before anything is written,
the assembled line is audited against the entry gate so a future edit
cannot silently turn it into a paragraph or an overlong complaint.
"""

import sys
from pathlib import Path

# The router's ledger, in the order it would read it aloud if anyone
# ever asked (nobody has; they just unplug it and count to ten).
LEDGER = {
    "moment": "I die at 11:47, right at the plot twist",
    "suspect": "your fridge has seen this movie 400 times",
    "bribe": "pays me in cold air to spoil the ending",
}

GATE_MIN = 1
GATE_MAX = 280


def compose_confession() -> str:
    """Assemble the single sentence from its three ledger entries."""
    return (
        f"{LEDGER['moment']} because {LEDGER['suspect']} "
        f"and {LEDGER['bribe']}."
    )


def audit_gate(text: str) -> None:
    """Fail loudly if the confession would not pass the entry gate."""
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(f"confession is {len(text)} chars, outside gate")
    if not text.strip():
        raise ValueError("confession is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("confession must stay on one line")
    # Deadpan delivery: exactly one full stop, at the very end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("confession must be a single sentence")


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    confession = compose_confession()
    audit_gate(confession)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(confession.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
