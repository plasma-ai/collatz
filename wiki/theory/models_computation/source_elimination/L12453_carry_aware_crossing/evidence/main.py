"""Exact author evidence for L12453.

Checks 190880 actual source/threshold/time cases, the 719 carry counterexample, and complete 3x-1 and 5x+1 control cycles. The unbounded consumer and the capped packet corollary use the written proof.
Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12453_carry_aware_crossing/evidence/main.py

All decisions use integer or rational arithmetic. Inputs are constants in this
file; no cache or external file is read. Default execution is the full stated
scope and normally takes under a minute. Failures remain active under -O.
No file is written; successful execution gives no review tier.
"""

from fractions import Fraction as F
import json
from tools import Checker, evidence_parser


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def step(x, a=3, c=1):
    odd = x.numerator % 2 if isinstance(x, F) else x % 2
    return (a * x + c) / 2 if isinstance(x, F) and odd else (
        x / 2 if isinstance(x, F) else ((a * x + c) // 2 if odd else x // 2)
    )


def coeff(word, a=3, c=1):
    p, b = 1, 0
    for i, letter in enumerate(word):
        if letter == "O":
            p *= a
            b = a * b + c * 2**i
    return p, b, 2 ** len(word)


def native(x, word, a=3, c=1):
    for letter in word:
        odd = x.numerator % 2 if isinstance(x, F) else x % 2
        need(odd == (letter == "O"), "literal parity mismatch")
        x = step(x, a, c)
    return x


def cycle(x, cap=20000):
    xs, seen, odds, word = [], {}, [], []
    count = 0
    while x not in seen and len(xs) < cap:
        seen[x] = len(xs)
        xs.append(x)
        odds.append(count)
        o = x.numerator % 2
        word.append("O" if o else "E")
        count += o
        x = step(x)
    need(x in seen, "cycle cap exhausted")
    mu = seen[x]
    return {"xs": xs, "odds": odds, "mu": mu, "word": "".join(word),
            "period": len(xs) - mu, "set": frozenset(xs[mu:])}


def run():
    out = {}
    # Bounding b/(2^t 3^o), does not bound b/3^o.
    need(coeff("EO")[1] == 2, "small carry witness")
    x, o, b = 719, 0, 0
    witness = None
    for t in range(1, 200):
        if x % 2:
            o += 1
            b = 3 * b + 2 ** (t - 1)
        x = step(x)
        need(x * 2**t == 3**o * 719 + b, "actual affine identity")
        if x * 2**t >= 3 ** (o + 6):
            witness = {"A": 6, "t": t, "o": o, "x": x, "b": b,
                       "lhs": x * 2**t, "claimed_strict_upper": 3 ** (o + 6)}
            break
    need(witness is not None, "claimed endpoint bound fails")
    out["false_endpoint_bound"] = witness

    # Exact no-descent consumer, checked against actual first crossings.
    tested = 0
    for x0 in range(2, 800):
        for K in sorted({2, max(2, x0 // 3), x0}):
            if K > x0:
                continue
            x, o, crossed = x0, 0, False
            for t in range(1, 81):
                o += x % 2
                x = step(x)
                crossed |= x < K
                fires = (2**t * K ** (o + 1) > x0 * (3 * K + 1) ** o)
                need(not fires or crossed, "no-descent product consumer")
                tested += 1
    out["no_descent_product_cases"] = tested

    controls = []
    for a, c, x0 in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x, xs, w = x0, [], ""
        while not xs or x != x0:
            need(x not in xs and len(xs) < 100, "complete control cycle")
            xs.append(x)
            w += "O" if x % 2 else "E"
            x = step(x, a, c)
        K = min(xs)
        need(K == x0, "control starts at its minimum")
        x, o = x0, 0
        for t in range(1, 4 * len(w) + 1):
            o += x % 2
            x = step(x, a, c)
            upper_numerator = a * K + max(c, 0)
            fires = 2**t * K ** (o + 1) > x0 * upper_numerator**o
            need(not fires and x >= K, "control is not forced below its minimum")
        controls.append({"a": a, "c": c, "cycle": xs, "word": w,
                         "homogeneous_cycle_ratio": str(F(a ** w.count("O"), 2 ** len(w)))})
    need(2**7 > 5**3, "uncorrected drift fires on 5x+1 cycle")
    out["controls"] = controls

    return out



def main():
    evidence_parser(__doc__, quick=False).parse_args()
    result = run()
    ck = Checker()
    ck.check("actual_crossing_domain", result["no_descent_product_cases"] == 190880)
    w = result["false_endpoint_bound"]
    ck.check("full_carry_counterexample", (w["t"], w["o"], w["x"], w["b"]) == (25, 13, 35, 28086883))
    ck.check("four_complete_controls", len(result["controls"]) == 4)
    print(json.dumps(result, indent=2))
    return ck.finish()


if __name__ == "__main__":
    raise SystemExit(main())
