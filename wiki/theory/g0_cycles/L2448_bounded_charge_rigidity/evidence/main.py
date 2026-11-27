# evidence: entry
"""Exact finite evidence for bounded equal-total charges; run from the root.

Default and --quick run the same cases. Exhaustive small alphabets and mixtures
are finite checks; the proof, not these cases, supplies every block count.
"""

from __future__ import annotations

from itertools import combinations, product
from math import gcd

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
P, J, Q = (1, 2), (2, 1), (1, 2, 2)
BLOCKS = {'P': P, 'J': J, 'Q': Q}
Word = tuple[int, ...]


def require(ok: bool, label: str) -> None:
    """Keep every required check active under optimized Python."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)


def numerator(word: Word, multiplier: int = 3) -> int:
    """Compute a full word numerator by composition."""
    n, a = 0, 0
    for exponent in word:
        n, a = multiplier * n + 2**a, a + exponent
    return n


def alphabet(r: int, s: int) -> list[Word]:
    """Every ordering with zero or one P replaced by J."""
    out = []
    for positions in combinations(range(r + s), r):
        code = ['Q'] * (r + s)
        for pos in positions:
            code[pos] = 'P'
        out.append(sum((BLOCKS[c] for c in code), ()))
        for pos in positions:
            code[pos] = 'J'
            out.append(sum((BLOCKS[c] for c in code), ()))
            code[pos] = 'P'
    return out


def main() -> int:
    """Check complete alphabets, full closed charges and retained controls."""
    evidence_parser(__doc__).parse_args()
    for r in range(1, 6):
        for s in range(1, 7):
            words = alphabet(r, s)
            ns = [numerator(w) for w in words]
            lo, hi = numerator(P * r + Q * s), numerator(Q * s + J + P * (r - 1))
            width = 24 * (9**r - 8**r) * (32**s - 27**s) // 5 + 32**s * 9 ** (r - 1)
            require(min(ns) == lo and max(ns) == hi, 'complete alphabet extrema')
            require(hi - lo == 2 * width, 'exact charge width formula')
            require(all((n - lo) % 2 == 0 for n in ns), 'common integral charge')
    words = alphabet(2, 2)
    ns = [numerator(w) for w in words]
    b, c, n = 65536, 59049, min(ns)
    qs = [(nn - n) // 2 for nn in ns]
    require(
        len(words) == 18 and (min(ns), max(ns)) == (148813, 215389), 'eighteen blocks'
    )
    require(max(qs) - min(qs) == 33288 < b, 'strict digit width')
    mixtures = 0
    for count in (2, 3):
        weights = [b**i * c ** (count - 1 - i) for i in range(count)]
        total = sum(weights)
        for code in product(range(len(words)), repeat=count):
            w = sum((words[i] for i in code), ())
            charge = sum(qs[j] * weights[i] for i, j in enumerate(code))
            require(
                numerator(w) == n * total + 2 * charge, 'whole source charge identity'
            )
            if len(set(code)) > 1:
                require(charge % total != 0, 'bounded nonconstant digits cannot close')
                require(
                    numerator(w) % (b**count - c**count) != 0,
                    'ordinary source rejected',
                )
                mixtures += 1
    for count in (65, 128, 257):
        source = (P + P + Q + Q, P + Q + P + Q, J + P + Q + Q)
        code = [i % 2 for i in range(count)]
        code[count // 2] = 2
        w = sum((source[i] for i in code), ())
        require(
            numerator(w) % (b**count - c**count) != 0,
            'long unequal-run source rejected',
        )
    for s in (1, 2, 7, 64, 257):
        b, c = 8 * 32**s, 9 * 27**s
        width = 24 * (32**s - 27**s) // 5 + 32**s
        require(c < b and width < b, 'unbounded s formula sample')
    for b, c in ((4, 3), (32, 27), (2048, 2187)):
        require(
            gcd(b, c) == 1 and b * (b + c) % (b + c) == 0,
            'wide-digit inference failure',
        )
    for multiplier, sign, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x, seen, word = start, set(), []
        while x not in seen:
            require(x > 0 and x % 2 == 1, 'ordinary control vertex')
            seen.add(x)
            raw, exponent = multiplier * x + sign, 0
            while raw % 2 == 0:
                raw //= 2
                exponent += 1
            require(exponent >= 1, 'ordinary control valuation')
            word.append(exponent)
            x = raw
        require(x == start, 'ordinary comparison cycle preserved')
        require(
            sign * numerator(tuple(word), multiplier)
            == start * (2 ** sum(word) - multiplier ** len(word)),
            'complete control conductor identity',
        )
    print(f'Complete mixed eighteen-letter block cases: {mixtures}.')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
