"""Verify the exact finite obligations for L4909-L4912.

Run from the repository root with uv run --no-sync python <this path>.
All arithmetic is integer or Fraction. The full default checks every
positive cofactor below 4456448 by ascending first descent, exact rational
and signed words, literal paid sources, complete depth envelopes, and
native control edit distances. Runtime is seconds to a minute. No finite
fixture supplies fixed-original cofinality or proves L528.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import bounded_selector, cofactors, growing, nine, source_banks, word_edits
from util.common import envelope, minus_to_one, need


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    records = {}
    entries = [
        ("nine paid companions and the rational cutoff", nine.main),
        ("bounded-cofactor selector literal words and payment", bounded_selector.main),
        ("complete finite cofactor descent", cofactors.main),
        ("growing-cofactor selector full envelopes", growing.main),
        ("native word-edit controls and actual joins", word_edits.main),
        ("complete small original source banks", source_banks.main),
    ]
    for name, run in entries:
        try:
            records[name] = run()
        except (RuntimeError, ValueError, ArithmeticError) as exc:
            checker.check(name, False, str(exc))
        else:
            checker.check(name, True)
    saved = json.loads((Path(__file__).parent / "assets/nine_inputs.json").read_text())
    found = records.get("nine paid companions and the rational cutoff", {})
    checker.check("retained exact finite words", all(found.get(k) == value for k, value in saved.items()))
    try:
        words = [minus_to_one(a) for a in range(52194, 52224)]
        need(all(w is not None for w in words), "thirty literal negative-centre words")
        negative = []
        for a in [5, 7, 10, 17, 25]:
            vals = [(h, envelope((1 << h) - a)[0]) for h in range(max(a.bit_length(), 4), 1025)]
            negative.append(dict(offset=a, maximum=max(v for _, v in vals)))
        need(negative[0]["maximum"] == 9, "finite negative-cycle maximum")
        records["finite shadow controls"] = dict(thirty_words=words, negative=negative)
    except (RuntimeError, ValueError, ArithmeticError) as exc:
        checker.check("finite shadow controls, no all-parameter conclusion", False, str(exc))
    else:
        checker.check("finite shadow controls, no all-parameter conclusion", True)
    output = Path(__file__).parent / "output"
    output.mkdir(exist_ok=True)
    (output / "checks.json").write_text(json.dumps(records, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
