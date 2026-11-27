"""Exact finite checks supporting the all-r proof of L3533.

All nonempty subsets and all partitions into at most three groups are
checked for r=4,...,12. No numerical extrapolation supplies the theorem.
"""

from fractions import Fraction
from math import prod
import sys

from tools import Checker, evidence_parser


def partitions(n, blocks):
    """Generate each unordered set partition into at most blocks once."""
    current = []

    def visit(j):
        if j == n:
            yield tuple(tuple(group) for group in current)
            return
        for group in current:
            group.append(j)
            yield from visit(j + 1)
            group.pop()
        if len(current) < blocks:
            current.append([j])
            yield from visit(j + 1)
            current.pop()

    yield from visit(0)


def normalize(n):
    if not n:
        raise ValueError('A group sum is zero')
    u = (abs(n) & -abs(n)).bit_length() - 1
    n //= 1 << u
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return n, u, v


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)

    def require(label, condition):
        if not check.check(label, condition):
            check.finish()
            raise ValueError(label)

    B = 280 * 3**6
    q = Fraction(2**10, 3**9)
    require('first positive separates', 17 * 3**16 > 2 * B)
    require('next two positives separate', 2**22 > Fraction(3*B, 2) and Fraction(2**30, 3**7) > Fraction(3*B, 2))
    require('whole later tail separates', q < 1 and Fraction(2**39, 3**15)/(1-q) < Fraction(B, 2))
    expected_counts = [5, 14, 41, 122, 365, 1094, 3281, 9842, 29525]
    for r in range(4, 13):
        D, K, A = 0, 0, 0
        prefixes = [(0, 0, 0)]
        for d in range(2, r+2):
            D, K, A = D+d, K+d+2, 3**d*A+2**K
            prefixes.append((D, K, A))
        a = D+r+2
        H = a-20
        C = 3**(r+2)*A+2**K
        terms = [(17, 0, H+16), (-35, 3, H+6), (1, 22, H)]
        terms += [(1, j*(j+7)//2, H-(j*j+5*j-36)//2) for j in range(5, r+1)]
        values = [c*2**u*3**v for c, u, v in terms]
        require('prefix clocks', D == r*(r+3)//2 and K == D+2*r)
        require('atom identity', sum(values) == C)
        require('strict opposite clocks', all(terms[j][1] < terms[j+1][1] and terms[j][2] > terms[j+1][2] for j in range(len(terms)-1)))
        # Lift the discrete logarithm, never materializing 2^N.
        N = 0 if C % 3 == 1 else 1
        period, modulus = 2, 3
        for _ in range(1, a):
            modulus *= 3
            candidates = [N+t*period for t in range(3) if pow(2, N+t*period, modulus) == C % modulus]
            require('unique modular lift', len(candidates) == 1)
            N = candidates[0]
            period *= 3
        lower = max(K+10, (C+sum(abs(x) for x in values)).bit_length()+1)
        while N <= lower:
            N += period
        for Dj, Kj, Aj in prefixes:
            num = C-3**(a-Dj)*Aj
            require('integral suffix correction', num % 2**Kj == 0)
            cj = num // 2**Kj
            require('odd suffix correction', cj % 2 == 1)
            require('positive integral odd bank certificate', N-Kj > abs(cj).bit_length() and pow(2, N-Kj, 3**(a-Dj)) == cj % 3**(a-Dj))
        for mask in range(1, 1 << len(terms)):
            group = [j for j in range(len(terms)) if mask >> j & 1]
            total = sum(values[j] for j in group)
            require('signed subset separation', 2*abs(total) >= abs(values[group[0]]))
            _, u, v = normalize(total)
            require('exact subset valuations', u == terms[group[0]][1] and v == terms[group[-1]][2])
        gaps = [terms[j][2]-terms[j+1][2] for j in range(len(terms)-1)]
        count = standard = relaxed = 0
        minimum_three = None
        for part in partitions(len(terms), 3):
            normalized = [normalize(sum(values[j] for j in group)) for group in part]
            P = prod(abs(t[0]) for t in normalized)
            span = sum(terms[group[0]][2]-terms[group[-1]][2] for group in part)
            lower = terms[0][2]-sum(sorted(gaps, reverse=True)[:len(part)-1])
            require('span cover and coefficient charge', span >= lower and 2*P >= 3**span)
            if r >= 8:
                require('general lower span bound', span >= D+(2-len(part))*r-2*len(part))
            if r >= 9:
                require('three-group sharper bound', 2*P >= 3**(D-r-5))
            if len(part) == 3:
                minimum_three = P if minimum_three is None else min(P, minimum_three)
            standard += P**3 < 2**(2*K-D)
            relaxed += P**6 < 2**(5*K-D)
            count += 1
        require('exact partition count', count == expected_counts[r-4])
        require('standard-price gain disappears after r=4', bool(standard) == (r == 4))
        require('relaxed-price gain disappears after r=5', bool(relaxed) == (r <= 5))
        if r in (4, 5, 6):
            require('minimum three-group product witness', minimum_three == {4:595, 5:1003553, 6:735784441}[r])
        print(f'r={r}: {count} partitions; signed subsets, spans and integer certificates checked')
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
