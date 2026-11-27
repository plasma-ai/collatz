"""A complete sparse-exit consumer for literal W(k,r), r>=24.

The infinite proof is in the owning _proof.md. This checks its constants and
the finite period remainder. L2921 and L2920's large CF certificate are
consumed at their held author standing, not independently rerun here.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import pairwise
from math import gcd

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(ok: bool, name: str) -> None:
    """Record a required check and stop on failure."""
    if not CHECK.check(name, ok):
        raise RuntimeError(name)


def log_bounds(b: int, terms: int = 180) -> tuple[F, F]:
    """log((b+1)/(b-1)) by positive atanh series."""
    s = sum((F(2, (2 * j + 1) * b ** (2 * j + 1)) for j in range(terms)), F(0))
    err = F(2 * b, (2 * terms + 1) * (b * b - 1) * b ** (2 * terms))
    return (s, s + err)


def weighted_binary_counts(length: int, gap: int = 26) -> list[int]:
    """Count every weighted binary string with separated marked positions."""
    counts = [1]
    for ell in range(1, length + 1):
        counts.append(1 + 2 * ell if ell < gap else counts[-1] + 2 * counts[ell - gap])
    return counts


def cf_certificate(cap: int) -> dict[str, int]:
    """Certify all digits through the successor of the denominator cap."""
    lo2, hi2 = log_bounds(3)
    lo3, hi3 = log_bounds(2)
    lo, hi = (lo3 / hi2, hi3 / lo2)
    p0, p1, q0, q1 = (0, 1, 1, 0)
    digits = []
    while True:
        a = lo.numerator // lo.denominator
        require(
            a == hi.numerator // hi.denominator, 'a == hi.numerator // hi.denominator'
        )
        digits.append(a)
        p, q = (a * p1 + p0, a * q1 + q0)
        if q > cap:
            break
        p0, p1, q0, q1 = (p1, p, q1, q)
        lo, hi = (1 / (hi - a), 1 / (lo - a))
    require(max(digits) <= 55, 'max(digits) <= 55')
    return {'cap': cap, 'max_digit': max(digits), 'first_denominator_above': q}


def constants() -> None:
    """Check the exact language and infinite-range inequalities."""
    require(3**5 < 2**8, '3 ** 5 < 2 ** 8')
    require(3 * 28**25 >= 2 * 25**26, '3 * 28 ** 25 >= 2 * 25 ** 26')
    require(28**29 < 27 * 25**29, '28 ** 29 < 27 * 25 ** 29')
    require(
        all((1 + 2 * ell) * 25**ell <= 7 * 28**ell for ell in range(26)),
        'all(((1 + 2 * l) * 25 ** l <= 7 * 28 ** l for l in range(26)))',
    )
    require(F(7, 2) * F(28, 25) < 4, 'F(7, 2) * F(28, 25) < 4')
    cases = [(65536, 29496, 30000, 10, 9), (23, 54, 60, 4, 97), (15, 11, 16, 4, 97)]
    for s, xpow, hconst, hmult, power in cases:
        require(
            (4 * (hconst + hmult * (s + 1))) ** 145 * 2 ** (15 * xpow)
            < 2 ** (power * s),
            '(4 * (hconst + hmult * (s + 1))) ** 145 * 2 ** (15 * xpow) < 2 ** (power * s)',
        )
        num = hconst + hmult * (s + 2)
        den = hconst + hmult * (s + 1)
        require(num**145 < 2**power * den**145, 'num ** 145 < 2 ** power * den ** 145')
    counts = weighted_binary_counts(90)
    for ell in range(91):
        total = 1
        from math import comb

        for k in range(1, 1 + (ell + 25) // 26):
            top = ell - 25 * (k - 1)
            if top >= k:
                total += 2**k * comb(top, k)
        require(total == counts[ell], 'total == counts[l]')
        require(
            counts[ell] * 25**ell <= 7 * 28**ell, 'counts[l] * 25 ** l <= 7 * 28 ** l'
        )
    print('all sparse-language and infinite-range constants passed')


def finite_remainder() -> None:
    """Exclude every remaining physical period by exact log bounds."""
    lo2, hi2 = log_bounds(3)
    lo3, hi3 = log_bounds(2)
    m_min = 2**26 - 1
    require(F(2**15, 3 * m_min) < lo2, 'F(2 ** 15, 3 * m_min) < lo2')
    candidates = []
    counts = weighted_binary_counts(150)
    for K in range(1, 2**15):
        alo, ahi = (K * lo3 / hi2, K * hi3 / lo2)
        afloor = alo.numerator // alo.denominator
        require(
            afloor == ahi.numerator // ahi.denominator,
            'afloor == ahi.numerator // ahi.denominator',
        )
        A = afloor + 1
        lam_lo = A * lo2 - K * hi3
        require(lam_lo > 0, 'lam_lo > 0')
        cap = F(K, 3) / lam_lo
        m_cap = cap.numerator // cap.denominator
        if m_cap < m_min:
            continue
        L = 1
        while 243 * (m_cap + 1) ** 8 > 64 * 3 ** (5 * L):
            L += 1
        h_bound = (3**L - 1).bit_length() - 2
        language = F(h_bound + 3, 2) * counts[L]
        require(language < K, 'language < K')
        candidates.append((K, A, gcd(K, A), m_cap, L, h_bound, str(language)))
    require(
        [row[0] for row in candidates] == [14936, 15601, 29872, 30537, 31202],
        'complete five-period remainder matches the proof table',
    )
    print('finite candidates', len(candidates))
    for row in candidates:
        print('K,A,g,min_cap,L,H_cap,p_bound', row)
    print('finite remainder excluded')


def ordinary_deep_paths() -> None:
    """Construct literal deep paths and test every physical guard."""

    def v2(n: int) -> int:
        """Return the valuation of a positive integer."""
        return (n & -n).bit_length() - 1

    def hole(x: int, b: int) -> bool:
        """Test membership in the literal dyadic hole set."""
        return b <= x < 2 * b and x % 4 == 3 and (3 * x + 1 >= 4 * b)

    for k in [16, 17, 18, 32]:
        r = 0
        while F(2 ** (k + r + 1), 3 ** (r + 2)) >= F(3, 2):
            r += 1
        for rr in [r, r + 1]:
            if rr < 24:
                continue
            H = k + rr + 12
            b = 2**H
            lo = max(
                F(12 * b + 2 + 2 ** (k + 1), 2 ** (k + rr + 3)),
                F(4 * b + 2, 12 * 3**rr),
            )
            hi = min(
                F(18 * b + 2 ** (k + 1) + 5, 2 ** (k + rr + 3)), F(2 * b + 1, 4 * 3**rr)
            )
            t = lo.numerator // lo.denominator + 1
            while t % 2 == 0 or (2 ** (k + rr + 3) * t - 2 ** (k + 1) - 5) % 9:
                t += 1
            require(t < hi, 't < hi')
            landing = 2 ** (rr + 2) * t - 1
            h = (2 ** (k + 1) * landing - 5) // 9
            word = [1, k] + [1] * rr
            states = [h]
            for e in word:
                v = 3 * states[-1] + 1
                require(v2(v) == e, 'v2(v) == e')
                states.append(v // 2**e)
            require(
                hole(h, b) and hole(states[-1], b), 'hole(h, b) and hole(states[-1], b)'
            )
            require(
                not any(hole(x, b) for x in states[1:-1]),
                'not any((hole(x, b) for x in states[1:-1]))',
            )
            require(max(states) < 4 * b, 'max(states) < 4 * b')
            q, s = (k - 1, rr + 2)
            require(2 ** (q + s - 1) < 3**s, '2 ** (q + s - 1) < 3 ** s')
            require(3 ** (s - 1) < 2 ** (q + s - 1), '3 ** (s - 1) < 2 ** (q + s - 1)')
            require(
                s >= 26 and min(states) >= 2**26 - 1,
                's >= 26 and min(states) >= 2 ** 26 - 1',
            )
            m, X = (min(states), max(states))
            require(243 * (m + 1) ** 8 > 64 * X**5, '64 * X ** 5 < 243 * (m + 1) ** 8')
            print(
                'ordinary path',
                {'H': H, 'k': k, 'r': rr, 't': t, 'h': h, 'end': states[-1]},
            )


def controls() -> None:
    """Retain signed and multiplier cycles and ordinary path obstructions."""
    for mult, shift, start, expected in [
        (3, -1, 5, [5, 7]),
        (3, -1, 17, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, 13, [13, 33, 83]),
        (5, 1, 17, [17, 43, 27]),
    ]:
        out = []
        x = start
        while not out or x != start:
            require(x not in out, 'x not in out')
            out.append(x)
            z = mult * x + shift
            x = z // (z & -z)
        require(out == expected, 'out == expected')
    require((9 * 786403 + 5) // 4 == 1769408, '(9 * 786403 + 5) // 4 == 1769408')
    require((9 * 786427 + 5) // 4 == 1769462, '(9 * 786427 + 5) // 4 == 1769462')
    require(
        1769408 < 1769462 < 1769464 < 1769472, '1769408 < 1769462 < 1769464 < 1769472'
    )
    path = [9, 7, 11, 17, 13, 5, 1]
    for x, y in pairwise(path):
        z = 3 * x + 1
        require(z // (z & -z) == y, 'z // (z & -z) == y')
    require(
        3 * (11 + 1) // 2 * 2 == 36 == 3 * (5 + 1) // 2 * 4,
        '3 * (11 + 1) // 2 * 2 == 36 == 3 * (5 + 1) // 2 * 4',
    )
    print('signed, multiplier, nesting, and alias controls passed')


def main() -> int:
    """Run the complete declared evidence computation."""
    evidence_parser(__doc__, quick=False).parse_args()
    constants()
    print('small CF certificate', cf_certificate(2**23))
    finite_remainder()
    ordinary_deep_paths()
    controls()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
