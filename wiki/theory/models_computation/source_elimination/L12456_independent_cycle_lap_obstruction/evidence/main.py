"""Exact author evidence for L12456.

Reconstructs four specified rational source/donor pairs through their complete eventual cycles, both meeting clocks and affine coefficients, and the four full signed-map control cycles. The all-lap exclusion uses the prime-valuation proof.
Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12456_independent_cycle_lap_obstruction/evidence/main.py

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
    # Two prescribed half-rank exits and the two numerical hits, with complete cycles.
    rational = []
    for a, k in ((4, -4), (4, -12), (6, -7), (6, -12)):
        z = F(9) - F(16 * 3 ** (a - 4), 3**a - 2 ** (a + 1))
        S = cycle(z - 10)
        Q = cycle(F(3) ** k * z - 10)
        same = S["set"] == Q["set"]
        row = {"a": a, "z": str(z), "k": k, "h": 10,
               "source_preperiod": S["mu"], "source_period": S["period"],
               "donor_preperiod": Q["mu"], "donor_period": Q["period"],
               "same_cycle": same, "donor_word": Q["word"]}
        if same:
            index = {v: i for i, v in enumerate(S["xs"])}
            t = next(i for i, v in enumerate(Q["xs"]) if v in index)
            s = index[Q["xs"][t]]
            row.update({"first_source_clock": s, "first_donor_clock": t,
                        "value": str(Q["xs"][t]), "phase_difference": (t - s) % S["period"]})
            need((t - s) % S["period"] != 0, "all synchronous mergers excluded by phase")
            alpha = F(3) ** S["odds"][s] / 2**s
            gamma = F(3) ** (k + Q["odds"][t]) / 2**t
            need(alpha != gamma, "numerical hit is not an affine identity")
            row["source_coefficient"] = str(alpha)
            row["donor_coefficient"] = str(gamma)
        rational.append(row)
    out["rational_phase_tests"] = rational
    return out



def main():
    evidence_parser(__doc__, quick=False).parse_args()
    result = run()
    rows = result["rational_phase_tests"]
    ck = Checker()
    ck.check("rational_cycle_cases", [(r["donor_preperiod"], r["donor_period"]) for r in rows] == [(15, 5), (58, 38), (9, 7), (46, 81)])
    ck.check("first_meeting_coefficients", [(r["source_coefficient"], r["donor_coefficient"]) for r in rows if r["same_cycle"]] == [("9/4", "81/32768"), ("1", "1/13824")])
    checked_cycles = 0
    for m, c, seed, length in ((3, -1, 5, 3), (3, -1, 17, 11), (5, 1, 13, 7), (5, 1, 17, 7)):
        x, xs = seed, []
        for _ in range(length):
            xs.append(x)
            x = step(x, m, c)
        need(x == seed and len(set(xs)) == length and 1 not in xs, "complete signed control cycle")
        checked_cycles += 1
    ck.check("four_complete_controls", checked_cycles == 4)
    print(json.dumps(result, indent=2))
    return ck.finish()


if __name__ == "__main__":
    raise SystemExit(main())
