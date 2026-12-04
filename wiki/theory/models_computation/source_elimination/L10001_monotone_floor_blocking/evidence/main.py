"""Exact author evidence for the E-sum identity and monotone floor blocking."""
import random
from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def letter(x):
    return x.numerator % 2 if isinstance(x, F) else x % 2


def step(x):
    if isinstance(x, F):
        return (3 * x + 1) / 2 if x.numerator % 2 else x / 2
    return (3 * x + 1) // 2 if x % 2 else x // 2


def identity_run(x0, steps):
    """Check (i) along the actual orbit; return the per-clock data."""
    x, o, s, rows = x0, 0, F(0), []
    for t in range(steps + 1):
        if not CHECKER.check("E-sum identity", 2**t * (x + 1) == 3**o * (x0 + 1 + s)):
            break
        rows.append((t, x, o, s))
        if letter(x):
            o += 1
        else:
            s += F(2**t, 3**o)
        x = step(x)
    return rows


def word_data(residue, steps):
    """Odd count and E-sum of the native word of a 2-adic integer given modulo 2^(steps+8)."""
    z, o, s = residue, 0, F(0)
    for t in range(steps):
        if z & 1:
            o += 1
            z = (3 * z + 1) >> 1
        else:
            s += F(2**t, 3**o)
            z >>= 1
    return o, s


def affine(residue, constant, steps):
    """Odd count and affine constant of the native word, constant convention of the compiler."""
    z, o = residue, 0
    for t in range(steps):
        if z & 1:
            o += 1
            constant = 3 * constant + (1 << t)
            z = (3 * z + 1) >> 1
        else:
            z >>= 1
    return o, constant


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = CHECKER.check
    rng = random.Random(10001)
    # (i)-(iii) on actual terminal sources 3^A-10 and on other integers and rationals
    for a in range(6, 260, 4):
        y = 3**a
        for t, x, o, s in identity_run(y - 10, 200):
            c = 2**t * x - 3**o * y
            check("source constant formula", c == 3**o * (s - 9) - 2**t)
            check("floor iff S>=9", (c >= -2**t) == (s >= 9))
            if s < 9:
                check("blocked size bound", 18 * (x + 1) > y - 9 and 18 * 3**o > 2**t)
    for x0 in [rng.randrange(1, 10**40) for _ in range(40)] + [-1, -5, -17, -10**9 + 7]:
        identity_run(x0, 150)
    for k in [4, 5, 7]:
        q = 3**k - 2**(k + 1)
        identity_run(F(9 * q - 2**k, q) - 10, 60)
    # monotonicity is structural (nonnegative summands); interval property on random 2-adic sources
    for _ in range(300):
        y = 9 + 16 * rng.randrange(1 << 300)
        prev = False
        z, o, s = y - 10, 0, F(0)
        for t in range(280):
            now = s >= 9
            check("unblocked clocks form a terminal interval", not (prev and not now))
            prev = now
            if z & 1:
                o += 1
                z = (3 * z + 1) >> 1
            else:
                s += F(2**t, 3**o)
                z >>= 1
    # (iv) formal-meeting criterion against direct affine constants, random residues and offsets
    agree = hits = 0
    for _ in range(4000):
        t = rng.randrange(1, 40)
        m = 1 << (t + 8)
        y = (9 + 16 * rng.randrange(1 << (t + 8))) % m
        d = rng.randrange(-6, 7)
        o, c = affine((y - 10) % m, -10, t)
        p, cp = affine((pow(3, d, m) * y - 1) % m, -1, t)
        _, s = word_data((y - 10) % m, t)
        _, sp = word_data((pow(3, d, m) * y - 1) % m, t)
        direct = o == d + p and c == cp
        criterion = o == d + p and sp == F(3)**d * (s - 9)
        agree += direct == criterion
        hits += direct
    check("criterion agrees with affine equality on 4000 samples", agree == 4000)
    check("samples include formal meetings", hits > 0)
    print("random formal meetings:", hits)
    for j, t, d in [(0, 226, -3), (8, 536, -13), (31, 814, -57)]:
        n0, dn = 181549864782, 188286357654
        a = 2 * (n0 + dn * j) // 3 + 2
        m = 1 << (t + 8)
        y = pow(3, a, m)
        o, s = word_data((y - 10) % m, t)
        p, sp = word_data((pow(3, d, m) * y - 1) % m, t)
        check(f"retained meeting j={j} satisfies criterion", o == d + p and sp == F(3)**d * (s - 9))
    # (vi) O^kE centers: S increases to 2^k/Q = 9-P/Q
    for k in range(4, 30):
        q = 3**k - 2**(k + 1)
        o, s, last = 0, F(0), F(-1)
        for t in range(30 * (k + 1)):
            if t % (k + 1) < k:
                o += 1
            else:
                check("strict increase", s > last)
                last = s
                s += F(2**t, 3**o)
        limit = F(2**k, q)
        check(f"center limit k={k}", s < limit and limit - s < F(1, 10**6) and limit == 9 - F(9 * q - 2**k, q))
    # (vii) O^4 (OOE|OOOE)^* stays below 576/729; dimension exponent
    stack = [(4, 4, F(0), 0)]
    worst = F(0)
    while stack:
        t, o, s, depth = stack.pop()
        worst = max(worst, s)
        if depth == 14:
            continue
        for odd in (2, 3):
            s2 = s + F(2**(t + odd), 3**(o + odd))
            stack.append((t + odd + 1, o + odd, s2, depth + 1))
    check("block family below 576/729 through 14 blocks", worst < F(576, 729))
    q = F(12207, 10000)
    check("dimension root rational lower bound", q**4 < q+1)
    check("dimension exceeds 0.2876 exactly", q**2500 > 2**719)
    # supplementary: blocked residues among Y = 9 mod 16 modulo 2^T
    counts = {8: 16, 10: 63, 12: 244, 14: 889, 16: 3193, 18: 11597, 20: 40577}
    for big_t, want in counts.items():
        total, stack = 0, [(4, 4, F(0))]
        while stack:
            t, o, s = stack.pop()
            if t == big_t:
                total += 1
                continue
            stack.append((t + 1, o + 1, s))
            s2 = s + F(2**t, 3**o)
            if s2 < 9:
                stack.append((t + 1, o, s2))
        check(f"blocked count T={big_t}", total == want)
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
