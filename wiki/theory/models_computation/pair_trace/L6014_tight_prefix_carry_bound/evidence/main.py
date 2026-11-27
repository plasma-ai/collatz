"""Full positive-source certificates for the tight-carry counterexamples.

Run from the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6014_tight_prefix_carry_bound/evidence/main.py

Both modes exhaust the source pools 1..19570 and 1..183072 to first
coefficient contraction. The 4096-step guard aborts on noncompletion;
there is no successful truncated mode. Every target and source clock
comparison uses integers or Fraction. Standard library and tools only,
normally seconds, no output files. L6008's maximizing-prefix lemma
turns the completed finite source pools into all-length certificates.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def glide(n):
    x, power, p = n, 1, 0
    rows = []
    for t in range(4097):
        clock = F(power, 1 << t)
        rows.append((x, clock, t, p))
        if power < 1 << t:
            return rows
        bit = x & 1
        p += bit
        if bit:
            power *= 3
        x = (3 * x + 1) // 2 if bit else x // 2
    raise RuntimeError(("unfinished source glide", n))


def certificate(n):
    root = glide(n)
    targets = {x: (a, t, p) for x, a, t, p in root[:-1]}
    require(len(targets) == len(root) - 1, "distinct target endpoints")
    max_l = max(F(x) / a for x, a, _, _ in root[:-1])
    bound = max_l.numerator // max_l.denominator
    largest, comparisons = 0, 0
    for y in range(1, bound + 1):
        x, power = y, 1
        for m in range(4097):
            if power < 1 << m:
                largest = max(largest, m)
                break
            if x in targets:
                a, t, _ = targets[x]
                comparisons += 1
                require(power * a.denominator <= (1 << m) * a.numerator,
                        ("improving head in purported tight pool", n, t, y, m))
            bit = x & 1
            if bit:
                power *= 3
            x = (3 * x + 1) // 2 if bit else x // 2
        else:
            raise RuntimeError(("unfinished source glide", y))
    last = root[-2]
    above = lambda q: next((t for x, a, t, _ in root[:-1] if F(x) / a - n > q), None)
    return dict(n=n, S=root[-1][2], B=bound, max_L=str(max_l), R=str(max_l - n),
                max_source_glide=largest, exact_endpoint_comparisons=comparisons,
                first_R_above_3=above(3), first_R_above_5=above(5),
                last_endpoint=dict(t=last[2], x=last[0], A=str(last[1])),
                parity_before_first_contraction="".join(str(x & 1) for x, _, _, _ in root[:-1]))


def main():
    evidence_parser("Full tight-carry source-pool certificates in both modes.").parse_args()
    checker = Checker()
    rows = json.loads((HERE / "assets/witnesses.json").read_text())
    require([r["n"] for r in rows] == [19567, 183067], "both retained counterexamples are required")
    for expected in rows:
        actual = certificate(expected["n"])
        checker.check(f"complete source pool and exact witness for {expected['n']}", actual == expected)
        threshold = 3 if expected["n"] == 19567 else 5
        checker.check(f"tight carry exceeds {threshold}", F(actual["R"]) > threshold)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
