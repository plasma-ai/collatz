"""Check affine-window identities and the fixed staircase example.

Run: uv run --no-sync python
wiki/theory/g1_tower/L3733_positive_drift_window_finiteness/evidence/main.py
Exact integer arithmetic; standard library and repository tools only.
The default and --quick both check 27648 finite affine eliminations,
window-count versus ordered-pair Parseval counts, and one actual source
continued past twice its bitlength through a complete return. Runtime
is under ten seconds and memory under 100 MiB. Nothing is written.
These checks support the algebra and the stated finite examples; they
do not prove positive drift, the infinite conditional lemma, or H1.
"""

from collections import Counter, defaultdict
from itertools import product

from tools import Checker, evidence_parser


def orbit(n, length, a=3, c=1):
    xs = []
    for _ in range(length):
        if n <= 0:
            raise ValueError("positive states required")
        xs.append(n)
        n = (a * n + c) // 2 if n % 2 else n // 2
    return xs


def carry(xs, a, c):
    slope, toll = 1, 0
    for j, x in enumerate(xs):
        if x % 2:
            slope *= a
            toll = a * toll + c * (1 << j)
    return slope, toll


def counts(xs):
    pairs = 0
    for h in range(1, len(xs)):
        multiplicities = Counter(xs[t + h] - xs[t] for t in range(len(xs) - h))
        pairs += sum(count * (count - 1) // 2 for count in multiplicities.values())
    sums = defaultdict(int)
    for i, x in enumerate(xs):
        for j, y in enumerate(xs):
            sums[i + j, x + y] += 1
    return pairs, sum(count * count for count in sums.values())


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    tested, valid = 0, True
    for a, c in ((3, 1), (3, -1), (5, 1)):
        for n in range(1, 33):
            xs = orbit(n, 24, a, c)
            for t, g, h in product(range(8), range(1, 7), range(1, 7)):
                power, e = carry(xs[t:t + g], a, c)
                first, k = carry(xs[t:t + h], a, c)
                second, kp = carry(xs[t + g:t + g + h], a, c)
                aa, bb = first - (1 << h), second - (1 << h)
                lam = (1 << g) * aa - power * bb
                v, vp = xs[t + h] - xs[t], xs[t + g + h] - xs[t + g]
                valid &= (lam % 2 == 1
                          and (1 << g) * xs[t + g] == power * xs[t] + e
                          and lam * xs[t] == bb * e + (1 << g) * (kp - k)
                          + (1 << (g + h)) * (v - vp)
                          and lam * xs[t + g] == aa * e + power * (kp - k)
                          + power * (1 << h) * (v - vp))
                if v == vp:
                    o = sum(x % 2 for x in xs[t:t + g])
                    valid &= xs[t] < 2 * a ** (h + o) * (1 << (g - o))
                tested += 1
    checker.check("27648 exact affine eliminations and conditional state bounds",
                  valid and tested == 27648)
    for n, length in ((9, 14), (27, 71), (65535, 40)):
        pairs, moment = counts(orbit(n, length))
        checker.check(f"source {n} independent fourth-moment count",
                      moment == 2 * length * length - length + 4 * pairs)
    n = 13719698702457
    xs = orbit(n, 90)
    word = [b for depth in range(1, 9) for b in [1] * depth + [0]]
    checker.check("one depth-eight staircase source",
                  n.bit_length() == 44 and [x % 2 for x in xs[:44]] == word)
    checker.check("same source past twice its bitlength through the next return",
                  len(xs) > 2 * n.bit_length() and len(set(xs)) == 90
                  and xs[-2] % 2 == 0 and xs[-1] % 2 == 1)
    checker.check("finite staircase window and moment values", counts(xs) == (0, 16110))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
