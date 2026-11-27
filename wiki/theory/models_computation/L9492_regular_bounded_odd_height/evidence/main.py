"""Exact finite calibration of the regular bounded-height obstruction.

Run this file with uv run --no-sync python from the repository root.
Quick mode has the same coverage. These finite checks do not establish
irrational-rotation density or the compactness argument in the proof.
"""

from fractions import Fraction as F
from random import Random

from tools import Checker, evidence_parser


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def power2(k):
    return F(2**k) if k >= 0 else F(1, 2**(-k))


def orbit(n):
    x, j, odd_positions = n, 0, []
    while x != 1:
        require(j < 4096, 'finite calibration orbit did not finish')
        if x & 1:
            odd_positions.append(j)
            x = (3*x+1)//2
        else:
            x //= 2
        j += 1
    return j, odd_positions


def bounded_height_identities():
    cases = 0
    for n in range(1, 8193):
        t, odd = orbit(n)
        r = len(odd)
        require(3**r*n == 2**t-sum(3**(r-1-s)*2**j for s, j in enumerate(odd)),
                'composed affine identity')
        # This integer inequality is equivalent to t<=log2(n)+2r.
        require(2**t <= n*2**(2*r), 'step count bound')
        for k in (r, r+3):
            value = 3**k*n
            level = value.bit_length()-1
            terms = [3**(k-r)*power2(t-level)]
            terms += [-3**(k-1-s)*power2(j-level) for s, j in enumerate(odd)]
            require(sum(terms, F()) == F(value, 2**level), 'normalized identity')
            require(F(1) <= sum(terms, F()) < F(2), 'normalized range')
            require(len(terms) <= k+1 and t-level <= 2*k+1, 'compact-set bounds')
            require(all(j-level <= 2*k+1 for j in odd), 'term exponent bound')
            cases += 1
    return cases


def value(word, base):
    return sum(d*base**i for i, d in enumerate(word))


def pump_checks():
    rr, cases = Random(19), 0
    for base in (3, 6, 10, 12, 18):
        for _ in range(16):
            u = [rr.randrange(base) for _ in range(3)]
            v = [rr.randrange(base) for _ in range(2)]
            w = [rr.randrange(base), rr.randrange(1, base)]
            a = base**len(u)*(F(value(w, base))+F(value(v, base), base**len(v)-1))
            b = F(value(u, base))-base**len(u)*F(value(v, base), base**len(v)-1)
            require(a > 0, 'canonical pump has positive leading coefficient')
            for k in range(9):
                require(value(u+v*k+w, base) == a*base**(len(v)*k)+b,
                        'whole pumped integer family')
                cases += 1
    return cases


def first_extra_odd(n, budget):
    count = 0
    while n > 1 and count <= budget:
        if n & 1:
            count += 1
            n = (3*n+1)//2
        else:
            n //= 2
    return count > budget


def literal_escapes():
    cases = 0
    for k in range(17):
        # The first k+1 steps of 6^(k+1)-1 are odd.
        n = 6**(k+1)-1
        require(first_extra_odd(n, k), 'mixed-base pump escapes bounded odd height')
        cases += 1
    for j in range(129):
        t, odd = orbit(2**j)
        require(t == j and not odd, 'binary regular infinite H_0 control')
        cases += 1
    return cases


def truncation_checks():
    rr, cases = Random(29), 0
    for dim in (2, 3):
        for _ in range(6):
            mats = [[[rr.randrange(4) for _ in range(dim)] for _ in range(dim)]
                    for _ in range(6)]
            initial = [rr.randrange(3) for _ in range(dim)]
            output = [rr.randrange(3) for _ in range(dim)]
            for n in range(1, 257):
                x, word = n, []
                while x:
                    word.append(x % 6)
                    x //= 6
                for bound in (0, 1, 3, 7):
                    cap = bound+1
                    exact, clipped = initial[:], [min(cap, x) for x in initial]
                    for d in word:
                        exact = [sum(a*b for a, b in zip(row, exact)) for row in mats[d]]
                        clipped = [min(cap, sum(a*b for a, b in zip(row, clipped)))
                                   for row in mats[d]]
                    h = sum(a*b for a, b in zip(output, exact))
                    hc = min(cap, sum(a*b for a, b in zip(output, clipped)))
                    require(hc == min(cap, h), 'integer matrix truncation')
                    cases += 1
    return cases


def native_controls():
    margins = []
    for a, b, seed in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        n, seen = seed, []
        while n not in seen:
            seen.append(n)
            n = (a*n+b)//2 if n & 1 else n//2
        require(n == seed and all(x > 1 for x in seen), 'native control cycle')
        margins.append(sum(x & 1 for x in seen))
    return margins


def main():
    evidence_parser(__doc__).parse_args()
    cc = Checker()
    cc.check('16384 literal affine/significand identities and exponent bounds',
             bounded_height_identities() == 16384)
    cc.check('720 whole-family canonical pumping identities in five radices', pump_checks() == 720)
    cc.check('17 mixed-base escapes and 129 binary bounded-height controls', literal_escapes() == 146)
    cc.check('12288 exact nonnegative matrix truncations', truncation_checks() == 12288)
    cc.check('native positive odd cycle margins', native_controls() == [2, 7, 3, 3])
    return cc.finish()


if __name__ == '__main__':
    raise SystemExit(main())
