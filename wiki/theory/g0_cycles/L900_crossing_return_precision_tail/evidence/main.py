"""Exact author checks of L900's crossing return counts.

From the repository root run uv run --no-sync python followed by this path.
Default and --quick agree: all 21 cells m=3,...,8 and k=2,...,m-1,
all 166320 words at (A,K)=(24,14), and all equal-weight prefix pairs
through length eight. Integer/Fraction arithmetic, no files written.
Runtime: a few seconds. The all-n moment statement has a prose proof.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

from tools import Checker, evidence_parser


def choose(n: int, k: int) -> int:
    return comb(n, k) if 0 <= k <= n else 0


def words(length: int, weight: int) -> list[tuple[int, ...]]:
    result = []
    for positions in combinations(range(length), weight):
        bits = [0] * length
        for i in positions:
            bits[i] = 1
        result.append(tuple(bits))
    return result


def return_type(word: tuple[int, ...], k: int) -> tuple[int, int]:
    length, a = len(word), len(word) // 2 - 1
    for r in range(1, length):
        window = sum(word[(r + i) % length] for i in range(a))
        if window == k and word[r] == 1 and word[(r + a) % length] == 0:
            return r, sum(word[:r])
    raise ValueError("An up-crossing has no subsequent down-crossing")


def predicted(m: int, k: int, r: int, h: int) -> int:
    ballot = choose(r - 1, h)**2 - choose(r - 1, h - 1) * choose(r - 1, h + 1)
    return ballot * choose(m - 2 - r, k - 2 - h) * choose(m - r, k - h)


def census(m: int, k: int) -> Counter[tuple[int, int]]:
    return Counter(return_type((0,) + u + (1,) + v, k)
                   for u in words(m - 2, k - 1) for v in words(m, k))


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    formula_ok = moment_ok = True
    cells = pairs = 0
    for m in range(3, 9):
        for k in range(2, m):
            observed = census(m, k)
            total = comb(m - 2, k - 1) * comb(m, k)
            formula_ok &= sum(observed.values()) == total
            formula_ok &= all(observed[r, h] == predicted(m, k, r, h)
                              for r in range(1, m - 1) for h in range(r))
            p = Fraction(k * (k - 1), m * (m - 1) * (m - 2))
            moment_ok &= Fraction(observed[m - 2, k - 2], total) == p
            moment_ok &= sum(n * 2**r for (r, _), n in observed.items()) >= total * p * 2**(m - 2)
            cells += 1
            pairs += total
    checks.check('actual cyclic-window return counts on all small cells',
                 formula_ok and cells == 21 and pairs == 4671)
    checks.check('long-class probability and moment lower bound on small cells', moment_ok)

    reflection_ok = True
    for n in range(9):
        for h in range(n + 1):
            good = 0
            bad_images = set()
            domain = words(n, h)
            for p in domain:
                for q in domain:
                    difference = 0
                    violation = None
                    for i, (bp, bq) in enumerate(zip(p, q)):
                        difference += bq - bp
                        if difference == -1:
                            violation = i + 1
                            break
                    if violation is None:
                        good += 1
                    else:
                        t = violation
                        bad_images.add((q[:t] + p[t:], p[:t] + q[t:]))
            expected_images = {(p, q) for p in words(n, h - 1) for q in words(n, h + 1)} if 0 < h < n else set()
            reflection_ok &= bad_images == expected_images
            reflection_ok &= good == choose(n, h)**2 - choose(n, h - 1) * choose(n, h + 1)
            reflection_ok &= Fraction(choose(n + 1, h) * choose(n + 1, h + 1), n + 1) == good
    checks.check('reflection bijection and determinant count including boundaries', reflection_ok)

    observed = census(12, 7)
    checks.check('complete (24,14) long-return control',
                 sum(observed.values()) == 166320 and observed[10, 5] == 5292
                 and Fraction(observed[10, 5], 166320) == Fraction(7, 220))
    checks.check('named family is on the positive deep strip',
                 7 * 14 > 4 * 24 and 3**14 < 2**23)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
