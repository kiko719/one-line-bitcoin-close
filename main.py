#!/usr/bin/env python3
"""One-line entry: Bitcoin closing price call, 7 December 2026 (make.fun).

Writes exactly one exact BTC price (USD, Binance BTC/USDT daily close
7 Dec 2026) plus one sentence of concrete reasoning to entry.txt.
Stdlib only, deterministic.
"""

import hashlib
import os
import sys

LINE = (
    "$46,800. Bitcoin broke above $46,000 on the 7 December rally and is "
    "holding the level into the close, so momentum carries it a little "
    "higher instead of giving the breakout back."
)


def _write_text(path: str, payload: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("error: LINE must not contain a newline", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or "  " in LINE:
        print("error: LINE must not have leading/trailing or double spaces",
              file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 240:
        print("error: LINE must be 1-240 characters", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)

    entry_path = os.path.join(out_dir, "entry.txt")
    answer_path = os.path.join(out_dir, "answer.txt")
    payload = LINE + "\n"
    _write_text(entry_path, payload)
    _write_text(answer_path, payload)

    with open(entry_path, encoding="utf-8") as fh:
        back = fh.read()
    with open(answer_path, encoding="utf-8") as fh:
        mirror = fh.read()
    assert back == payload, "entry.txt read-back mismatch"
    assert mirror == payload, "answer.txt read-back mismatch"
    assert back.rstrip("\n") == LINE, "entry.txt content mismatch"
    assert len(LINE.encode("utf-8")) <= 240, "LINE over 240 UTF-8 bytes"

    digest = hashlib.sha256(LINE.encode("utf-8")).hexdigest()[:16]
    print(LINE)
    print(f"chars={len(LINE)} words={len(LINE.split())} sha256={digest}")
    print(f"wrote {entry_path} and {answer_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
