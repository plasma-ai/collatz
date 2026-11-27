"""Exact author evidence for the bounded positive-combination obstruction.

Checks explicit four-term consequences. The general compactness and block
construction proof is in the owning claim's _proof.md, not inferred from
finite computations. Run from the repository root with uv run --no-sync.
"""

from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb, gcd

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(ok, message):
    if not checker.check(message, bool(ok)):
        raise ValueError(message)


def core(n, primes=(2, 3)):
    n = abs(n)
    for p in primes:
        while n and n % p == 0:
            n //= p
    return n


def block_word(blocks):
    return [e for k, ell in blocks for e in [1] * (k - 1) + [ell + 1]]


def rotations_direct(w, multiplier=3, offset=1):
    """Independent defining sum at each rotation, not a rotation recurrence."""
    values = []
    for j in range(len(w)):
        prefix = 0
        rho = 0
        for i, e in enumerate(w[j:] + w[:j]):
            rho += offset * multiplier ** (len(w) - 1 - i) * 2**prefix
            prefix += e
        values.append(rho)
    return values, 2 ** sum(w) - multiplier ** len(w)


def residue_obstruction():
    modulus = 2**13
    residues = {0} | {
        pow(2, d, modulus) * pow(pow(3, d, modulus), -1, modulus) % modulus
        for d in range(1, 13)
    }
    require(len(residues) == 13, 'thirteen residue representatives')
    sums = [sum(row) % modulus for row in combinations_with_replacement(sorted(residues), 4)]
    require(len(sums) == comb(16, 4) == 1820, 'complete residue four-sum count')
    require(4 not in sums, 'four is excluded modulo 8192')
    require(len(set(sums)) == 1196, 'distinct residue sum count')
    print('All 1820 residue four-sums exclude 4 modulo 8192')


def block_fixed_point(k, ell):
    p, u, q = 3**k, 2**k, 2 ** (k + ell)
    require(q > p, 'positive block conductor')
    return Fraction(p - u, q - p)


def compose_blocks(blocks):
    """Return the exact circuit fixed point using integer affine matrices."""
    p, q, c = 1, 1, 0
    for k, ell in blocks:
        pk, qk, ck = 3**k, 2 ** (k + ell), 3**k - 2**k
        p, q, c = pk * p, qk * q, pk * c + ck * q
    return Fraction(c, q - p)


def explicit_family():
    u, v = (2301, 1346), (3631, 2124)
    fixed = [block_fixed_point(*block) for block in (u, v)]
    require(all(1024 < r < 2048 for r in fixed), 'both block fixed points in (1024,2048)')
    require(fixed[0] != fixed[1], 'distinct block fixed points')
    require(all(ell >= 12 and ell % 2 == 0 for _, ell in (u, v)), 'local residue hypotheses')
    require(2301 * 2108 - 3647 * 1330 == -2, 'total determinant')
    k, a = 2 * u[0] + v[0], 2 * sum(u) + sum(v)
    require((k, a) == (8233, 13049) and gcd(k, a) == 1, 'three-block coprime totals')
    require(2 ** (a - 1) < 3**k < 2**a, 'three-block first positive cell')
    start = compose_blocks([u, u, v])
    long_start = compose_blocks([v, u, u])
    require(1024 < start < 2048 and 1024 < long_start < 2048, 'explicit block-start range')
    difference = start - long_start
    require(difference != 0, 'distinct selected block starts')
    require(difference.denominator % 2 != 0, 'pair denominator is odd')
    require(difference.numerator % (2**2301) == 0, 'shared initial ones give pair 2-divisibility')
    require(
        core(difference.numerator) < core(difference.denominator),
        'pair certificate establishes nonintegrality',
    )
    print('Infinite-family block inequalities and coprime first-cell member verified')


def small_counterexample():
    w = block_word([(9, 2), (18, 18), (27, 12)])
    require((len(w), sum(w), sum(e > 1 for e in w)) == (54, 86, 3), 'small witness totals')
    require(all(e % 2 for e in w), 'all odd step exponents')
    require(all(w != w[j:] + w[:j] for j in range(1, len(w))), 'primitive small word')
    rs, delta = rotations_direct(w)
    require(delta == 19221515452296207490805095, 'small witness conductor')
    require(gcd(rs[0], delta) == 5, 'small witness reduced denominator is nontrivial')
    require(all(r % 2 and r % 3 for r in rs), 'local units')
    require(
        all(2 ** w[i] * rs[(i + 1) % len(w)] == 3 * r + delta for i, r in enumerate(rs)),
        'rotation equations and exact prescribed valuations',
    )
    require(len({r % 3 for r in rs}) == 1, 'all numerator residues agree modulo 3')
    count = 0
    best = None
    where = None
    for indices in combinations_with_replacement(range(len(w)), 4):
        numerator = sum(rs[i] for i in indices)
        value = core(numerator)
        if best is None or value < best:
            best, where = value, indices
        count += 1
    require(count == comb(57, 4) == 395010, 'complete small four-sum count')
    require(best == 34602749839507135849211105 > delta, 'minimum norm is strictly above one')
    require(where == (0, 4, 5, 7), 'minimum witness indices')
    numerator = sum(rs[i] for i in where)
    require(numerator == 35433215835655307109592171520, 'minimum witness numerator')
    require(numerator == best * 2**10 and numerator % 3 != 0, 'minimum witness smooth part')
    require(core(rs[0] - rs[1]) < delta, 'small counterword also has a pair certificate')
    print('All 395010 small-word four-sums fail; exact minimum and pair witness verified')


def controls():
    cases = [
        (3, 1, [1], -1),
        (3, 1, [1, 2], -5),
        (3, 1, [1, 1, 1, 2, 1, 1, 4], -17),
        (3, -1, [1, 2], 5),
        (3, -1, [1, 1, 1, 2, 1, 1, 4], 17),
        (5, 1, [1, 1, 5], 13),
        (5, 1, [1, 3, 3], 17),
        (3, 1, [2], 1),
    ]
    for multiplier, offset, w, start in cases:
        rs, delta = rotations_direct(w, multiplier, offset)
        require(Fraction(rs[0], delta) == start, 'control starting value')
        require(all(r % delta == 0 for r in rs), 'control integer orbit')
        for values in combinations_with_replacement(rs, 4):
            n = sum(values)
            require(n != 0 and core(n, (2, multiplier)) >= abs(delta), 'integer control four-sum')
    rs, delta = rotations_direct([2, 1, 2])
    require(core(rs[2] - rs[0]) < delta, 'positive rational certificate control')
    print('All sign and multiplier controls remain integral and uncertified')


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    residue_obstruction()
    explicit_family()
    small_counterexample()
    controls()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
