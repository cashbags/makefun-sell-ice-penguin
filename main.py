"""Sell ice to a penguin in one line: the decoy cube.

Writes one deadpan sales pitch to /output/entry.txt.
Deterministic: fixed text, no randomness, clock, network or input.
Verified: 3 local runs write byte-identical entry.txt, 154 bytes,
sha256 ddbce9ccf67f9ca08b3536aba42347761d2da3b985811dc5e45904704ada0e0c.
"""
import os

LINE = (
    "The leopard seal always takes the slowest penguin. "
    "Leave this cube waddling behind you \u2014 same shape, "
    "same shine, no heartbeat \u2014 and be somewhere else."
)


def main():
    assert 1 <= len(LINE) <= 199, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: fewer bytes wins ties


if __name__ == "__main__":
    main()
