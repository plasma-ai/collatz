"""Optional exact lattice-box experiment; timeouts are inconclusive.

Run with --mode small, core or boundary. Three-second solver calls by default;
core and boundary include lengths 306 and 665 and may take several minutes.
Outputs go only to output/. This search supplies no evidence for an UNKNOWN
box. Every reported SAT witness is replayed through the original native maps.
"""

import argparse
import json
from pathlib import Path

from util import gaps, strata


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("small", "core", "boundary"), default="small")
    parser.add_argument("--timeout", type=int, default=3000)
    args = parser.parse_args()
    cases = ([(4, 1, 78), (4, 1, 79), (4, 2, 45321), (4, 2, 45322)]
             if args.mode == "small"
             else [(5, 1, 2**26), (6, 2, 2**36), (7, 1, 2**76), (8, 1, 2**166)])
    words = gaps.standard_words(8)
    result = []
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    for n, repeat, bound in cases:
        word = words[n] * repeat
        last = max(i for i, c in enumerate(word) if c == "B")
        for sign in (-1, 1):
            for last_sign in ((-1, 1) if args.mode == "boundary" else (None,)):
                row = strata.solve(word, bound, 0, sign,
                                   last if last_sign is not None else None,
                                   last_sign, args.timeout, "bv")
                row.update(standard=n, repeat=repeat)
                result.append(row)
                print(json.dumps(row), flush=True)
                (output / (args.mode + ".json")).write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
