"""Exact carry, repetition and rational logarithm checks."""

from fractions import Fraction
from itertools import combinations
import json
from math import comb, gcd


from output_paths import OUTPUT_DIR as OUT


def need(test, message):
    if not test:
        raise RuntimeError(message)


def ln_bounds(q, n=110):
    """Rational atanh series with a positive geometric tail bound."""
    q = Fraction(q)
    if q < 1:
        lo, hi = ln_bounds(1 / q, n)
        return -hi, -lo
    z = (q - 1) / (q + 1)
    lo = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(n)), Fraction(0))
    tail = 2 * z ** (2 * n + 1) / ((2 * n + 1) * (1 - z * z))
    return lo, lo + tail


def words(k, a):
    for cuts in combinations(range(1, a), k - 1):
        ends = (0,) + cuts + (a,)
        yield tuple(ends[j + 1] - ends[j] for j in range(k))


def carry(word, m=3):
    c = 0
    s = 0
    for a in word:
        c = m * c + 2**s
        s += a
    return c


def cycle(word, m=3, b=1):
    d = 2 ** sum(word) - m ** len(word)
    root = Fraction(b * carry(word, m), d)
    xs = [root]
    for a in word:
        xs.append((m * xs[-1] + b) / 2**a)
    need(xs[-1] == root, 'seam')
    need(all(x.numerator % 2 and x.denominator % 2 for x in xs), 'odd phases')
    return xs[:-1]


def canonical(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def primitive(word):
    k = len(word)
    return all(word != word[:j] * (k // j) for j in range(1, k) if k % j == 0)


def main():
    source = (1, 1, 1, 2, 1, 1, 4)
    xs = cycle(source, 3, -1)
    need(xs == list(map(Fraction, (17, 25, 37, 55, 41, 61, 91))), 'minus17 source')
    admitted = {
        canonical(w) for w in words(7, 11) if carry(w) % 139 == 0 and primitive(w)
    }
    need(admitted == {canonical(source)}, 'unique admitted primitive slice class')
    root = (xs[2] - xs[0]) / 4
    ys = cycle((1, 2), 3, -1)
    need(root == ys[0] == 5 and ys == [5, 7], 'changed-count literal descent')

    # Positive source word 115 for 5x+1: successful construction at the
    # original counts, contrasted with the preceding cross-count return.
    five_source = cycle((1, 1, 5), 5, 1)
    five_target = cycle((1, 3, 3), 5, 1)
    need(five_source == [13, 33, 83], 'five13')
    need(five_target == [17, 43, 27], 'five17')

    # Show the finite counting assertion N<D cannot prohibit a guaranteed
    # second zero from a structural pairing, even on the real word map.
    # Same-count 5x+1 classes are explicitly two for D=3.
    five_classes = {
        canonical(w) for w in words(3, 7) if carry(w, 5) % 3 == 0 and primitive(w)
    }
    need(len(five_classes) == 2, 'two five classes')

    l2, u2 = ln_bounds(2)
    l3, u3 = ln_bounds(3)
    alpha_lo, alpha_hi = l3 / u2, u3 / l2
    lam = Fraction(1585444, 1000000)
    need(alpha_hi + Fraction(481, 1000000) < lam, 'rational lambda ceiling')
    l_lam, u_lam = ln_bounds(lam)
    l_small, u_small = ln_bounds(lam - 1)
    f_hi = (lam * u_lam - (lam - 1) * l_small) / l2
    need(alpha_lo - f_hi > Fraction(786, 10000), 'certified entropy margin')
    need(Fraction(1, 3003) / l2 < Fraction(481, 1000000), 'certified floor epsilon')
    need((360 / l2) ** 10 * 2000**133 < 2**1572, 'exact 2000 threshold')
    need(
        Fraction(786, 10000) > Fraction(133, 10) / (2000 * l2),
        'exact tail monotonicity',
    )

    # Exact elementary convergence check supplies the small minimum floor.
    for start in range(1, 1001):
        n = start
        seen = set()
        while n != 1:
            need(n not in seen, 'cycle below 1001')
            seen.add(n)
            n = (3 * n + 1) // 2 if n % 2 else n // 2

    out = {
        'minus17_unique_slice': {
            'K': 7,
            'A': 11,
            'D': -139,
            'primitive_classes': [list(w) for w in sorted(admitted)],
            'source': list(map(str, xs)),
            'target': list(map(str, ys)),
            'target_word': [1, 2],
            'root_rule': '(x_2-x_0)/4',
        },
        'five13': {
            'source': list(map(str, five_source)),
            'target': list(map(str, five_target)),
        },
        'floor': 'Every start 1..1000 reaches 1; no external computation used.',
        'certified_sparsity': 'All four rational logarithm comparisons and the exact tenth-power 2000 threshold passed.',
    }
    (OUT / 'arithmetic.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
