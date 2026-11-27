"""Optional bounded discovery of mixed original-source certificates.

Run from repository root with uv run --no-sync python followed by this path.
This producer writes only proposed inputs and search diagnostics to output/
or an explicit --outdir. It does not modify retained assets. A bounded miss
is not a noncoverage theorem. The independent main.py verifies retained
guards and paths without invoking this search. Precision 2--12 is supported
here because literal exponent-family replay grows rapidly beyond that range.
"""

import argparse
import json
from pathlib import Path

from util.mixed_search import search


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--K", type=int, choices=range(2, 13), default=8)
    parser.add_argument("--r", type=int, default=2)
    parser.add_argument("--budget", type=int, default=20000)
    parser.add_argument("--cap", type=int, default=4096)
    parser.add_argument("--steps", type=int, default=80)
    parser.add_argument(
        "--outdir", type=Path, default=Path(__file__).resolve().parent / "output"
    )
    args = parser.parse_args()
    if args.r % 9 != 2 or args.r < 0 or args.r >= 3**args.K:
        parser.error("--r must be a representative equal to 2 modulo 9")
    if min(args.budget, args.cap, args.steps) < 1:
        parser.error("search bounds must be positive")
    row = search(args.r, args.K, args.budget, args.cap, args.steps)
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir / "search.json").write_text(json.dumps(row, indent=2) + "\n")
    if row["found"]:
        witness = {k: row[k] for k in ("r", "K", "minM", "path")}
        (args.outdir / "proposed_certificate.json").write_text(
            json.dumps(witness, indent=2) + "\n"
        )
    print(json.dumps({k: v for k, v in row.items() if k not in ("path", "replays")}))


if __name__ == "__main__":
    main()
