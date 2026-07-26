#!/usr/bin/env python3
"""V4 independent attack harness for L437 (tao_grade_boundary).

Legs (all exact integer/Fraction arithmetic):
  A. S_W(m) full-grade facts at UNTESTED m in {4, 7, 12} (evidence
     tests odd m in {3,5} only), by an enumeration-based route
     independent of the evidence's closed-form make_swm: U_G/U_F by
     residue filter, phi by order enumeration, conjugacy via dicts;
     PROOF's closed forms and growth bounds cross-checked against the
     enumeration; Ax5 joint boxes incl. the untested pair (5, 1).
  B. S* forced-deviation floor at FULL depth k = ceil(log2 N)
     (evidence samples k <= 9 only): count(1^k, N) - N 2^(-k)
     >= (17/10) log2 N - 9, exact cross-multiplied powers.
  C. beta-2 kill for the non-trivial word u = (1,1,0) (a=2, p=3,
     q = 9/8): Ax2-legal expanding ray (C1 = 1, ceil rule, b_0 = 5),
     block-start count floor c_u log2 N - c_u' with the PROOF's
     explicit constants (D_u <= p*C1*(3/2)^p = 81/8, K = 81), the
     N-part tight-CRT consumption |npart - N/8| <= 3, and the union
     deviation floor at fixed depth k = 3.
  D. Convention bridge, extended sweep n <= 20000 (evidence: 2000).
Exit 0 iff all pass.
"""
import sys
from fractions import Fraction

fails = []


def check(name, ok):
    print(('[ok]  ' if ok else '[FAIL] ') + name)
    if not ok:
        fails.append(name)


def t0(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


# ---------------------------------------------------------- leg A
def leg_a(m, n_top):
    per = 4 * m
    ug = [x for x in range(1, n_top + 1) if x % per in (1, 2)]
    uf = [x for x in range(1, n_top + 1) if x % per not in (1, 2)]
    # PROOF closed forms vs enumeration (independent route)
    cf_g = all(
        (ug[n - 1] == per * ((n - 1) // 2) + ((n - 1) % 2) + 1)
        for n in range(1, len(ug) + 1))
    cf_f = all(
        (uf[n - 1] == per * ((n - 1) // (per - 2))
         + ((n - 1) % (per - 2)) + 3)
        for n in range(1, len(uf) + 1))
    check(f'S_W({m}) A1: PROOF closed forms == order enumeration',
          cf_g and cf_f)
    check(f'S_W({m}) A2: partition + parity preservation',
          sorted(ug + uf) == list(range(1, n_top + 1))
          and all(ug[n - 1] % 2 == n % 2 for n in range(1, len(ug) + 1))
          and all(uf[n - 1] % 2 == n % 2 for n in range(1, len(uf) + 1)))
    # growth bounds from the PROOF
    check(f'S_W({m}) A3: phi_G(y) <= 2my and '
          f'phi_F(y) <= (2m/(2m-1)) y + 2',
          all(ug[y - 1] <= 2 * m * y for y in range(1, len(ug) + 1))
          and all((2 * m - 1) * (uf[y - 1] - 2) <= 2 * m * y
                  for y in range(1, len(uf) + 1)))
    # conjugacy via dicts (independent of closed-form inverses)
    idx = {}
    for i, x in enumerate(ug):
        idx[x] = i + 1
    for i, x in enumerate(uf):
        idx[x] = i + 1
    lim = n_top // (3 * m)  # safe zone: image indices stay in segment
    tw = {}
    for x in list(ug[:lim]) + list(uf[:lim]):
        n = idx[x]
        img = t0(n)
        tw[x] = (ug[img - 1] if x % per in (1, 2) else uf[img - 1])
    check(f'S_W({m}) A4: conjugacy theta(Tx) = T0(theta(x)), '
          f'{len(tw)} points', all(idx[tw[x]] == t0(idx[x]) for x in tw))
    check(f'S_W({m}) A5: true cycle {{1,2}}, planted cycle {{3,4}}',
          tw[1] == 2 and tw[2] == 1 and tw[3] == 4 and tw[4] == 3)
    # Ax5 joint boxes, incl. untested (5, 1). Words via the index
    # dynamics (legitimate: A1/A2/A4 established the conjugacy and
    # parity preservation independently), full segment [1, n_top].
    worst = Fraction(0)
    n_use = n_top
    for k, mp in ((3, 1), (4, 2), (5, 1)):
        mod = 3 ** mp
        counts = {}
        for x in range(1, n_use + 1):
            y, bits = idx[x], 0
            for _ in range(k):
                bits = (bits << 1) | (y % 2)
                y = t0(y)
            counts[(bits, idx[x] % mod)] = counts.get(
                (bits, idx[x] % mod), 0) + 1
        main = Fraction(n_use, 2 ** k * mod)
        for w in range(2 ** k):
            for c in range(mod):
                worst = max(worst, abs(counts.get((w, c), 0) - main))
    check(f'S_W({m}) A6: Ax5 joint boxes (3,1),(4,2),(5,1) at '
          f'N = {n_use}, worst {worst} <= 7', worst <= 7)


# ---------------------------------------------------------- leg B
def leg_b(n_big):
    k = 1
    while 2 ** k < n_big:
        k += 1  # k = ceil(log2 N), full depth
    npart = 0
    for n in range(1, n_big + 1, 2):
        x, allone = n, True
        for _ in range(k):
            if x % 2 == 0:
                allone = False
                break
            x = (3 * x + 1) // 2
        npart += allone
    ds, d = [], 4
    while d <= n_big:
        ds.append(d)
        d = -((-3 * d) // 2)
    cnt = len(ds)
    dev = Fraction(npart + cnt) - Fraction(n_big, 2 ** k)
    # dev >= (17/10) log2 N - 9  <=>  2^(10 (dev + 9)) >= N^17
    lhs_ok = dev >= cnt - 3
    q = dev + 9
    # q rational; compare 2^(10 q) >= N^17 by cross-multiplication
    num, den = q.numerator, q.denominator
    pow_ok = 2 ** (10 * num) >= n_big ** (17 * den)
    check(f'B: S* full-depth k={k}, N={n_big}: dev = {dev} '
          f'(npart={npart}, ghosts={cnt}); >= cnt-3 and >= '
          f'(17/10)log2 N - 9 exact', lhs_ok and pow_ok)


# ---------------------------------------------------------- leg C
def leg_c(n_list):
    # Ax2-legal expanding ray for u = (1,1,0): C1 = 1, ceil rule.
    b0 = 5
    starts, s, bit_i, word = [], b0, 0, (1, 1, 0)
    while s <= max(n_list):
        if bit_i % 3 == 0:
            starts.append(s)
        b = word[bit_i % 3]
        s = -((-3 * s) // 2) if b else -((-s) // 2)
        bit_i += 1
    # PROOF constants: q = 9/8, D_u <= 3 * 1 * (3/2)^3 = 81/8, K = 81
    # c_u = 1/log2(9/8), c_u' = log2(b0 + 81)/log2(9/8) + 1.
    # floor check exact: #starts <= N must be >= c_u log2 N - c_u',
    # i.e. (#starts + c_u') log2(9/8) >= log2 N, cross-multiplied:
    # (9/8)^(#starts) * (b0+81)*2 >= N  =>  9^S * 86 * 2 >= N * 8^S.
    for n in n_list:
        rs = sum(1 for b in starts if b <= n)
        floor_ok = 9 ** rs * (b0 + 81) * 2 >= n * 8 ** rs
        npart = 0
        for v in range(1, n + 1, 2):  # word starts 1 -> odd v only
            x1 = (3 * v + 1) // 2
            if x1 % 2 == 1 and ((3 * x1 + 1) // 2) % 2 == 0:
                npart += 1
        crt_ok = abs(Fraction(npart) - Fraction(n, 8)) <= 3
        dev = Fraction(npart + rs) - Fraction(n, 8)
        union_ok = dev >= rs - 3
        check(f'C: u=(1,1,0) N={n}: ray starts={rs} floor ok={floor_ok}'
              f', |npart - N/8| = {abs(Fraction(npart) - Fraction(n, 8))}'
              f' <= 3, union dev = {dev}',
              floor_ok and crt_ok and union_ok)


# ---------------------------------------------------------- leg D
def leg_d(n_max):
    def collatz(n):
        return n // 2 if n % 2 == 0 else 3 * n + 1

    def syr(n):
        v = 3 * n + 1
        while v % 2 == 0:
            v //= 2
        return v

    def omin(f, n, cap=3000):
        best = n
        for _ in range(cap):
            if n == 1:
                return best
            n = f(n)
            best = min(best, n)
        return None

    ok = True
    for n in range(1, n_max + 1):
        tm = omin(t0, n)
        if tm is None or omin(collatz, n) != tm:
            ok = False
            break
        if n % 2 == 1 and not tm <= omin(syr, n):
            ok = False
            break
        v = n
        while v % 2 == 0:
            v //= 2
        if not tm <= omin(t0, v):
            ok = False
            break
    check(f'D: convention bridge exhaustive n <= {n_max} '
          f'(C==T min, T<=Syr min, odd-part transfer)', ok)


# quick gate (added on filing): --quick shrinks only the enumeration
# sizes / depths / bridge horizon; all four legs keep their structure.
QUICK = '--quick' in sys.argv[1:]
for m in (4, 7, 12):
    leg_a(m, 8000 if QUICK else 40000)
leg_b(10 ** 4 if QUICK else 10 ** 6)
leg_c([10 ** 4] if QUICK else [10 ** 4, 10 ** 5, 10 ** 6])
leg_d(2000 if QUICK else 20000)
print('ALL PASS' if not fails else f'{len(fails)} FAILURES')
sys.exit(0 if not fails else 1)
