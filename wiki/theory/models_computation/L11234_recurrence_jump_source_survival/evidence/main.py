"""Exact checks for L11234; run from the repository root.

Domain: all sign words through J=5 up to complement; six stored native
integer rows; 80 steps of the fixed-source larger-alphabet control.
Arithmetic: Python integers/Fraction and python-flint rational matrices.
The entry point checks finite instances and the prices of retained rows.
The general rank theorem and conditional consumer are the written proof.
"""

import json
import math
from fractions import Fraction as F
from pathlib import Path

import flint

from tools import Checker, evidence_parser


def complexity(h):
    profile = [0]
    for n in range(1, len(h) + 1):
        for degree in range(profile[-1], n + 1):
            if degree == n:
                break
            rows = [[h[k+j] for j in range(degree)] for k in range(n-degree)]
            augmented = [row+[-h[k+degree]] for k, row in enumerate(rows)]
            if flint.fmpq_mat(rows).rank() == flint.fmpq_mat(augmented).rank():
                break
        profile.append(degree)
    return profile


def valuation2(x):
    x = abs(x)
    if not x:
        raise ValueError("valuation requires a nonzero input")
    return (x & -x).bit_length()-1


def exhaustive(check):
    p, q, r = 243, 128, 115
    expected = (2, 8, 36, 156, 702)
    for j in range(1, 6):
        eligible = 0
        ranks_valid = True
        for bits in range(1 << (2*j)):
            h = [1]+[1 if bits >> i & 1 else -1 for i in range(2*j)]
            profile = complexity(h)
            jumps = [profile[n] for n in range(1, len(profile))
                     if profile[n] > profile[n-1]]
            if j+1 not in jumps:
                continue
            eligible += 1
            b = [F(213)]
            for sign in h:
                b.append((p*b[-1]+r*sign)/q)
            for k in range(j+1):
                length = 2*j+2-k
                rows = [[h[t+i] for i in range(length)] for t in range(k)]
                rows += [[flint.fmpq(x.numerator, x.denominator) for x in b[:length]],
                         [flint.fmpq(p, q)**i for i in range(length)]]
                ranks_valid &= flint.fmpq_mat(rows).rank() == k+2
        check.check(f"J={j}: exact eligible count", eligible == expected[j-1])
        check.check(f"J={j}: two source directions survive every quotient", ranks_valid)


def price_row(check, cert):
    p, q, r, lam = 243, 128, 115, F(243, 128)
    h, w, k = cert["h"], cert["w"], cert["K"]
    tag = cert["family"]
    length = len(h)
    check.check(f"{tag}: complete window length", length == len(w)+k-1)
    basis = cert["basis"]
    check.check(f"{tag}: complete affordable rational spanning set",
                len(basis) == len(w)-k and flint.fmpq_mat(basis).rank() == len(w)-k
                and flint.fmpq_mat([[h[j+i] for i in range(len(w))]
                                   for j in range(k)]).rank() == k
                and all(sum(x*h[i+j] for i, x in enumerate(row)) == 0
                        for row in basis for j in range(k))
                and all(sum(abs(x)*lam**i for i, x in enumerate(row)) <= 64**k
                        for row in basis))
    digits = [(17-x)//2 for x in h]
    toll = 0
    for i, digit in enumerate(digits):
        toll = p*toll+digit*q**i
    t0 = toll*pow(p**length, -1, q**length) % q**length
    ts = [t0]
    valid = t0 > 0
    for digit in digits:
        num = p*ts[-1]-digit
        valid &= num % q == 0
        ts.append(num//q)
    b = [230*t-17 for t in ts]
    valid &= all(x >= 213 for x in b)
    valid &= all(q*b[i+1] == p*b[i]+r*h[i] for i in range(length))
    check.check(f"{tag}: every native endpoint at one original", valid)
    check.check(f"{tag}: integer kernel row",
                all(sum(x*h[i+j] for i, x in enumerate(w)) == 0 for j in range(k)))
    tail = F(0)
    tails_valid = True
    for x in reversed(w):
        tail = x+F(3, 2)*tail
        tails_valid &= tail >= 0
    check.check(f"{tag}: every positive-cone tail", tails_valid and any(w))
    twice = [sum(x*b[i+j] for i, x in enumerate(w)) for j in range(k+1)]
    e = [value//2 for value in twice]
    check.check(f"{tag}: complete terminal conductor",
                all(value % 2 == 0 for value in twice) and e[0] > 0
                and e[0] % q**k == 0
                and all(q*e[j+1] == p*e[j] for j in range(k)))
    height = sum(abs(x)*lam**i for i, x in enumerate(w))
    bound = F(b[0]+1, 2)*height-F(sum(map(abs, w)), 2)
    check.check(f"{tag}: weighted value bound", e[0] <= bound and height <= 64**k)
    n = 36*t0-5
    aa, bb = F(115, 18), F(269, 18)
    a, c = F(0), F(0)
    for i, x in enumerate(w):
        a += F(x, 2)*aa
        c += F(x, 2)*bb
        if i < len(w)-1:
            aa, bb = lam*aa, lam*bb+F(r*h[i], q)
    den = math.lcm(a.denominator, c.denominator)
    ai, ci = int(a*den), int(c*den)
    content = math.gcd(ai, ci)
    if not content:
        check.check(f"{tag}: nonzero affine form", False)
        return
    primitive = ai//content*n+ci//content
    precision = 7*k+valuation2(den)-valuation2(content)
    check.check(f"{tag}: unchanged-source primitive price",
                F(content, den)*primitive == e[0] and primitive > 0
                and valuation2(primitive) >= precision
                and F(den, content)*bound >= F(2)**precision)
    u = [115*sum(w)-230*w[0]]+[230*sum(w[i+1:]) for i in range(1, len(w)-1)]
    v = sum(w)
    ordinary = [(b[i]+h[i])//2 for i in range(len(u))]
    complement = q*(b[0]+b[1])//2
    joint = sum(x*y for x, y in zip(u, ordinary))+v*complement
    norm = sum(abs(x)*lam**i for i, x in enumerate(u))+371*abs(v)
    check.check(f"{tag}: complete inverse lift and its price",
                joint == 2*q*e[0] and joint % q**(k+1) == 0
                and norm <= F(p, r)*230*height)
    if tag == "critical_8_8":
        column_hnf = flint.fmpz_mat([[h[a+i] for a in range(k)]
                                    for i in range(len(w))]).hnf()
        nonzero = [[int(column_hnf[i, a]) for a in range(k)]
                   for i in range(len(w)) if any(column_hnf[i, a] for a in range(k))]
        minor_content = abs(int(flint.fmpz_mat(nonzero).det()))
        check.check("native binary jump has only generic minor content",
                    complexity(h)[-2:] == [8, 9] and minor_content == 128
                    and t0 == 524419504646848113393425071598979731)


def control(check):
    p, q, r = 243, 128, 115
    t = 10
    valid = True
    leaves_binary = False
    for _ in range(80):
        digit = p*t % q
        nxt = (p*t-digit)//q
        h = 17-2*digit
        b, bnext = 230*t-17, 230*nxt-17
        valid &= q*bnext == p*b+r*h and h % 2 == 1 and -237 <= h <= 17
        valid &= b >= 2283 and 2*bnext > 3*b and nxt > t
        leaves_binary |= digit not in (8, 9)
        t = nxt
    check.check("larger alphabet keeps source, ratio, coset and slope", valid and leaves_binary)
    check.check("all-step slope lower bound", 51*2283-115*237 > 0)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    exhaustive(check)
    for cert in json.loads(Path(__file__).with_name("rows.json").read_text()):
        price_row(check, cert)
    control(check)
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
