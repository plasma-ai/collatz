"""Exact author checks for single-anchor integrality and guarded packet languages.

Default and --quick have the same complete certificate coverage. Run from the
repository root with uv run --no-sync python -O and this file's path. Uses only
exact integers/Fractions and installed local helpers. Writes ignored output/.
General conclusions also require the written proofs; no universal supplier is
asserted. Optional exploratory ranges are reconstructed by produce.py.
"""
import contextlib
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    root = Path(__file__).resolve().parent
    output = root / "output"
    output.mkdir(exist_ok=True)
    sys.path.insert(0, str(root / "util"))
    import affine
    import anchors
    import arithmetic as ar
    import binary_packets
    import triadic_packets
    import witness_checks

    check = Checker(quiet=True)
    for module in (binary_packets, triadic_packets, witness_checks):
        with (output / (module.__name__ + ".log")).open("w") as log:
            with contextlib.redirect_stdout(log):
                module.main()
        check.check(module.__name__ + " complete exact reconstruction", True)

    # Finite proof of native hull obstructions: every positive odd vertex below M.
    barriers = []
    for k, text, m, M, expected in (
        (5, "11111211212321115", 187, 2773, [1, 5, 37, 49]),
        (13, "12122", 319, 557, [1, 13]),
        (71, "11211112221124113", 3985, 34759, [71, 151, 307]),
    ):
        w = tuple(map(int, text))
        xs = ar.orbit(w, k=k)
        check.check(f"native {k} source", min(xs) == m and max(xs) == M
                    and all(x.denominator == 1 and x.numerator % 2 for x in xs)
                    and min(xs) > 17*k)
        cycles = affine.bounded_cycles(k, M)
        check.check(f"native {k} complete smaller cycles",
                    [c["max"] for c in cycles] == expected and max(expected) < m)
        barriers.append(dict(k=k, source=list(map(int, xs)), word=w, cycles=cycles))
    (output / "barriers.json").write_text(json.dumps(barriers, indent=2))

    # Literal ordinary reset, including both functional representations.
    w = (1, 2, 1, 2, 2)
    ps = affine.pref(w)
    old = ((0, 12), (3, 19), (4, 1))
    new = ((1, 17), (3, 2), (4, 13))
    h0 = tuple(sum(F(n, 32)*ps[p][i] for p, n in old) for i in (0, 1))
    h1 = tuple(sum(F(n, 32)*ps[p][i] for p, n in new) for i in (0, 1))
    check.check("functional scalar reset", h0 == h1 == (F(2901, 2048), F(1833, 2048)))
    check.check("reset changes moment eligibility",
                sum(F(n, 32)*2**w[p] for p, n in old) == F(13, 4)
                and sum(F(n, 32)*2**w[p] for p, n in new) == 4)
    xs = [21371, 32057, 24043, 36065, 27049, 20287]
    check.check("ordinary open reset source",
                all(3*x+1 == 2**a*y for x, y, a in zip(xs, xs[1:], w)))
    check.check("ordinary open reset target",
                h0[0]*xs[0]+h0[1] == 30273 and 3*30273+1 == 4*22705
                and 22705 == sum(F(n, 32)*xs[p+1] for p, n in new))
    check.check("failed weight choice on full source coset",
                (1437*379+913) % 512 == 256)

    w = tuple(map(int, "112212134"))
    xs = ar.orbit(w, k=29)
    ph, nums = (0, 3, 8), (18, 11, 3)
    al = [F(n, 32) for n in nums]
    be = [a*F(2**w[p], 4) for a, p in zip(al, ph)]
    check.check("changed-clock native29 reset",
                sum(a*xs[p] for a, p in zip(al, ph)) == 29 and sum(be) == 1
                and sum(a*xs[(p+1)%len(w)] for a, p in zip(be, ph)) == 29)

    # Construct from source anchors; no target word is supplied to the search.
    found = {}
    for name, word, k, slices, count, anchor, target_max in (
        ("native499", "1111312123", 499, True, 81, 14353, 28679),
        ("native5_higher", "11113111122412122", 5, False, 142, 1389, 2773),
        ("native5_terminal", "11111211212321115", 5, False, 1155, None, None),
        ("native13_terminal", "12122", 13, False, 86, None, None),
    ):
        result = anchors.search(tuple(map(int, word)), k=k, require_slices=slices)
        found[name] = result
        check.check(name + " fixed source-first enumeration", result["anchors_tested"] == count)
        if anchor is None:
            check.check(name + " no selected return", result["cycle"] is None)
        else:
            check.check(name + " successful anchor and peak",
                        result["anchor"]["value"] == anchor
                        and max(x for x, _ in result["cycle"]) == target_max)
    (output / "source_anchors.json").write_text(json.dumps(found, indent=2))
    check.check("fixed H47 binary decoding failure",
                ar.decode(310011, 10, 16) is None
                and 24*310011 == 47*ar.carry(tuple(map(int, "1112222221"))) + 23*6487)
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
