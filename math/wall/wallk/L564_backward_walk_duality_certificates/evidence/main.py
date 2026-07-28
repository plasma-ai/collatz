#!/usr/bin/env python3
"""Machine evidence for L564: backward-walk duality and the census certificate.

Legs, all exact integer arithmetic, no third-party dependencies:

* the walk bijection, by brute force over every residue class modulo 3^tau;
* the threshold-pruned census, with the suffix-pin and monotonicity invariants
  asserted on every edge, printing the retained counts, the four per-depth
  minima and their word witnesses;
* the two stems and the closed forms for their off-stem children, which carry
  the finite census to every depth.

``--quick`` runs the census at Y = 10^6 to depth 35 (seconds).  The full mode
runs it at Y = 5*10^9 to depth 56, which is what certifies the theorem and the
minima table through tau = 53; it takes a few minutes.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))

import census  # noqa: E402
import spotcheck  # noqa: E402

OUT = Path(__file__).resolve().parent / "output"


class Tee(io.TextIOBase):
    """Mirror writes to stdout and a capture buffer."""

    def __init__(self, stream, buffer: io.StringIO) -> None:
        self.stream = stream
        self.buffer = buffer

    def write(self, text: str) -> int:
        self.buffer.write(text)
        return self.stream.write(text)

    def flush(self) -> None:
        self.stream.flush()


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true", help="reduce the threshold")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    threshold, depth, cross_check = (
        (10**6, 35, 7) if args.quick else (5 * 10**9, 56, 9)
    )
    captured = io.StringIO()
    with contextlib.redirect_stdout(Tee(sys.stdout, captured)):
        census.check_definitional_layer(cross_check)
        census.census(threshold, depth)
        spotcheck.run()
    OUT.mkdir(exist_ok=True)
    name = "census_table_quick.txt" if args.quick else "census_table_full.txt"
    (OUT / name).write_text(captured.getvalue())
    print("\nSUMMARY")
    print(
        f"[PASS] walk bijection exhaustive on all residues for tau <= {cross_check}"
    )
    print(
        f"[PASS] threshold-pruned census complete to depth {depth} at Y={threshold}; "
        "suffix pin and monotonicity asserted on every edge"
    )
    print(
        "[PASS] both stems carry representatives 1 and 2 at every depth; their "
        "off-stem children have representatives 1+3^tau and 2+2*3^tau"
    )
    print(f"[PASS] {census.CHECKS} exact assertions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
