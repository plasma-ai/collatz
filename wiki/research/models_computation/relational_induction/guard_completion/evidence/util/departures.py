"""Exact certificates for two unbounded even-departure mergers.

No finite test below asserts universal Collatz termination.  The main proof
uses the displayed affine identities and the finite positive valuation of
x+1.  Tests replay native words and certify their full congruence guards.
"""
from .check import require, WORDS

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

def affine(w, mult=3, add=1):
    a, c = (1, 0)
    for i, e in enumerate(w):
        if e == 'O':
            a *= mult
            c = mult * c + add * 2 ** i
    return (a, c, 2 ** len(w))

def guard(w, slope, offset):
    a, c, d = affine(w)
    r = -c * pow(a, -1, d) % d
    g = gcd(slope, d)
    require((r - offset) % g == 0, 'departures.py: (r - offset) % g == 0')
    modulus = d // g
    return ((r - offset) // g * pow(slope // g, -1, modulus) % modulus, modulus)

def run(n, w, mult=3, add=1):
    states = [n]
    for c in w:
        require((n % 2 == 1) == (c == 'O'), "departures.py: (n % 2 == 1) == (c == 'O')")
        n = (mult * n + add) // 2 if c == 'O' else n // 2
        states.append(n)
    return (n, states)

def v2(n):
    require(n > 0, 'departures.py: n > 0')
    return (n & -n).bit_length() - 1

def both_guard(p, q):
    gp = guard(p, 3, -17)
    gq = guard(q, 4, -17)
    small, large = sorted((gp, gq), key=lambda v: v[1])
    require(large[0] % small[1] == small[0], 'departures.py: large[0] % small[1] == small[0]')
    return large
PREFIXES = [('OOEOOEEEOOE', 'OOOOOOOOEOEEEE', 708, 4374, 751, 1), ('OOEOEEOEOOOE', 'OOOOOOEOEOEOEE', 2996, 6561, 4792, 0)]

def certificates():
    rows = []
    for p, q, residue, ax, bx, offset in PREFIXES:
        require(both_guard(p, q) == (residue, 4096), 'departures.py: both_guard(p, q) == (residue, 4096)')
        a, c, d = affine(p)
        b, e, f = affine(q)
        require(3 * a * 4096 == ax * d, 'departures.py: 3 * a * 4096 == ax * d')
        require(3 * a * residue - 17 * a + c == bx * d, 'departures.py: 3 * a * residue - 17 * a + c == bx * d')
        lam = F(9, 2) if offset else F(3)
        require(F(4 * b, f) == lam * F(3 * a, d), 'departures.py: F(4 * b, f) == lam * F(3 * a, d)')
        require(F(-17 * b + e + f, f) == lam * F(-17 * a + c + d, d), 'departures.py: F(-17 * b + e + f, f) == lam * F(-17 * a + c + d, d)')
        successes = failures = 0
        examples = []
        for u in range(1024):
            Y = 4096 * u + residue
            x, _ = run(3 * Y - 17, p)
            y, _ = run(4 * Y - 17, q)
            require(x == ax * u + bx, 'departures.py: x == ax * u + bx')
            s = v2(x + 1)
            require(s >= offset, 'departures.py: s >= offset')
            w = (x + 1) // 2 ** s
            z = 3 ** s * w - 1
            xs, _ = run(x, 'O' * s)
            ys, _ = run(y, 'O' * (s - offset))
            require((xs, ys) == (z, 3 * z + 2), 'departures.py: (xs, ys) == (z, 3 * z + 2)')
            if z % 4 == 2:
                end1, states1 = run(x, 'O' * s + 'EO')
                end2, states2 = run(y, 'O' * (s - offset) + 'EE')
                require(end1 == end2 == (3 * z + 2) // 4, 'departures.py: end1 == end2 == (3 * z + 2) // 4')
                successes += 1
                if len(examples) < 4:
                    examples.append(dict(Y=Y, s=s, w=w, merger=end1))
            else:
                require(z % 4 == 0, 'departures.py: z % 4 == 0')
                h = z // 4
                require(h > 0, 'departures.py: h > 0')
                require(run(z, 'EE')[0] == h, "departures.py: run(z, 'EE')[0] == h")
                require(run(3 * z + 2, 'EO')[0] == 9 * h + 2, "departures.py: run(3 * z + 2, 'EO')[0] == 9 * h + 2")
                failures += 1
        long_runs = []
        for s in sorted(set([offset, offset + 1, 3, 4, 20, 100, 1000])):
            if s < offset:
                continue
            modulus = 2 ** (s + 2 - offset)
            unit = ax // 2 ** offset
            constant = (bx + 1) // 2 ** offset
            rhs = 2 ** (s - offset) * pow(3, s + 1, 4) - constant
            u = rhs * pow(unit, -1, modulus) % modulus
            Y = 4096 * u + residue
            x, _ = run(3 * Y - 17, p)
            y, _ = run(4 * Y - 17, q)
            require(v2(x + 1) == s, 'departures.py: v2(x + 1) == s')
            e1, _ = run(x, 'O' * s + 'EO')
            e2, _ = run(y, 'O' * (s - offset) + 'EE')
            require(e1 == e2, 'departures.py: e1 == e2')
            guard_depth = 12 + s + 2 - offset
            require(both_guard(p + 'O' * s + 'EO', q + 'O' * (s - offset) + 'EE') == (Y, 2 ** guard_depth), "departures.py: both_guard(p + 'O' * s + 'EO', q + 'O' * (s - offset) + 'EE') == (Y, 2 ** guard_depth)")
            long_runs.append(dict(s=s, Y_bits=Y.bit_length(), guard_depth=guard_depth))
        seedY = 708 if offset else 64436
        x, _ = run(3 * seedY - 17, p)
        s = v2(x + 1)
        w1 = p + 'O' * s + 'EO'
        w2 = q + 'O' * (s - offset) + 'EE'
        _, source = run(3 * seedY - 17, w1)
        _, upper = run(4 * seedY - 17, w2)
        require(min(upper[1:]) > upper[0], 'departures.py: min(upper[1:]) > upper[0]')
        for k in range(1, len(w2) + 1):
            ac, bc, dc = affine(w2[:k])
            require(ac > dc and ac * (4 * seedY - 17) + bc > dc * (4 * seedY - 17), 'departures.py: ac > dc and ac * (4 * seedY - 17) + bc > dc * (4 * seedY - 17)')
        rows.append(dict(prefix_lower=p, prefix_upper=q, guard=[residue, 4096], x_on_progression=[ax, bx], offset=offset, finite_sample=[successes, failures], examples=examples, long_runs=long_runs, seed_Y=seedY, seed_words=[w1, w2], seed_merger=source[-1]))
    return rows

def return_macros():
    cases = []
    for Y0, d, A, C in [(204, 9, 729, -748), (2048, 11, 2187, 0)]:

        def word(n):
            w = ''
            for _ in range(d):
                odd = n % 2
                w += 'O' if odd else 'E'
                n = (3 * n + 1) // 2 if odd else n // 2
            return w
        p = word(3 * Y0 - 17)
        q = word(4 * Y0 - 17)
        r, m = both_guard(p, q)
        require(m == 2 ** d and r == Y0 % m, 'departures.py: m == 2 ** d and r == Y0 % m')
        for slope, w in [(3, p), (4, q)]:
            a, c, den = affine(w)
            require(a == A and den == 2 ** d and (c - 17 * a == slope * C - 17 * den), 'departures.py: a == A and den == 2 ** d and (c - 17 * a == slope * C - 17 * den)')
        require(A > 2 ** d and (A - 2 ** d) * 6 + C > 0, 'departures.py: A > 2 ** d and (A - 2 ** d) * 6 + C > 0')
        require(min(run(4 * Y0 - 17, q)[1][1:]) > 4 * Y0 - 17, 'departures.py: min(run(4 * Y0 - 17, q)[1][1:]) > 4 * Y0 - 17')
        cases.append(dict(r=r, depth=d, lower=p, upper=q, A=A, C=C))
    witnesses = []
    for k in (12, 30, 100):
        mod = 2 ** (k + 1)
        u = (748 + 2 ** k) * pow(217 * 2187, -1, mod) % mod
        Y = 2048 * u
        Z = 2187 * u
        require(Y >= 6 and v2(217 * Y - 748) == 2 and (v2(217 * Z - 748) == k), 'departures.py: Y >= 6 and v2(217 * Y - 748) == 2 and (v2(217 * Z - 748) == k)')
        require(Z > Y, 'departures.py: Z > Y')
        u = (2 ** k - 289) * pow(729, -1, mod) % mod
        Y2 = 512 * u + 204
        Z2 = 729 * u + 289
        require(v2(Y2) == 2 and v2(Z2) == k and (Z2 > Y2), 'departures.py: v2(Y2) == 2 and v2(Z2) == k and (Z2 > Y2)')
        require(v2(217 * Z2 - 748) == 2 and v2(217 * Y2 - 748) == 11, 'departures.py: v2(217 * Z2 - 748) == 2 and v2(217 * Y2 - 748) == 11')
        witnesses.append(dict(k=k, f0_input_bits=Y.bit_length(), f9_input_bits=Y2.bit_length()))
    return dict(macros=cases, recharge_tests=witnesses)

def control_orbit(n, mult, add):
    seen = {}
    path = []
    while n not in seen:
        seen[n] = len(path)
        path.append(n)
        n = (mult * n + add) // 2 if n % 2 else n // 2
        require(len(path) < 200, 'departures.py: len(path) < 200')
    return set(path[seen[n]:])

def lift_to_original_price():
    V = 'OOOOEOOOEEE'
    B = 'EO' + V * 5
    data = json.loads(WORDS.read_text())
    blocks = data['first_blocks']
    if isinstance(blocks[0], dict):
        raise AssertionError('inspect the recorded word field before consuming it')
    head_run = ''.join(blocks)
    require(len(head_run) == 399, 'departures.py: len(head_run) == 399')
    A = 3 ** 36
    D = 2 ** 57
    cc = 19 * 3 ** 34
    r = 37
    q = 7
    Ybase = 3 ** (7 * r)
    nbase = F(2 ** (11 * r + 3) - 47, 3)
    tested = 0
    for word in [B] + [row[0] for row in PREFIXES]:
        for k in range(1, len(word) + 1):
            a, c, d = affine(word[:k])
            require(F(3 * a * Ybase, d) > F(2 ** (11 * r + 3), 3), 'departures.py: F(3 * a * Ybase, d) > F(2 ** (11 * r + 3), 3)')
            require(F(a * (3 * Ybase - 17) + c, d) > nbase, 'departures.py: F(a * (3 * Ybase - 17) + c, d) > nbase')
            tested += 1
    for p, *_ in PREFIXES:
        a, c, d = affine(p)
        require(F(3 * a * Ybase, 2 * d) > F(2 ** (11 * r + 3), 3), 'departures.py: F(3 * a * Ybase, 2 * d) > F(2 ** (11 * r + 3), 3)')
        require(F(a * (3 * Ybase - 17) + c, 2 * d) > nbase, 'departures.py: F(a * (3 * Ybase - 17) + c, 2 * d) > nbase')
    aq, cq, dq = (1, 0, 1)
    for _ in range(q):
        aq, cq, dq = (A * aq, A * cq + cc * dq, D * dq)
    lifts = []
    for p, hp, R, _, _, offset in PREFIXES:
        target = 708 if offset else 64436
        G = 17
        modulus = 2 ** (57 * q + G)
        wr = (dq * target - cq) * pow(aq * 3 ** (7 * r), -1, modulus) % modulus
        ternary = 47 * pow(2 ** (11 * r + 3), -1, 27) % 27
        j = (ternary - wr) * pow(modulus, -1, 27) % 27
        w = wr + modulus * j
        require(w > 0 and w % 2, 'departures.py: w > 0 and w % 2')
        n = (2 ** (11 * r + 3) * w - 47) // 3
        h = (8 * n + 27) // 9
        require(3 * n == 2 ** (11 * r + 3) * w - 47 and 9 * h == 8 * n + 27 and (0 < h < n), 'departures.py: 3 * n == 2 ** (11 * r + 3) * w - 47 and 9 * h == 8 * n + 27 and (0 < h < n)')
        Yq = (aq * 3 ** (7 * r) * w + cq) // dq
        require(dq * Yq == aq * 3 ** (7 * r) * w + cq and Yq % 2 == 0 and (Yq % 2 ** G == target), 'departures.py: dq * Yq == aq * 3 ** (7 * r) * w + cq and Yq % 2 == 0 and (Yq % 2 ** G == target)')
        lower_prefix = 'OOE' + V * r + B * q
        head_prefix = 'OOEO' + V * r + head_run
        require(run(n, lower_prefix)[0] == 3 * Yq - 17, 'departures.py: run(n, lower_prefix)[0] == 3 * Yq - 17')
        require(run(h, head_prefix)[0] == 4 * Yq - 17, 'departures.py: run(h, head_prefix)[0] == 4 * Yq - 17')
        x = run(3 * Yq - 17, p)[0]
        s = v2(x + 1)
        require(s == (4 if offset else 3), 'departures.py: s == (4 if offset else 3)')
        wl = lower_prefix + p + 'O' * s + 'EO'
        wh = head_prefix + hp + 'O' * (s - offset) + 'EE'
        end1, states = run(n, wl)
        end2, _ = run(h, wh)
        require(end1 == end2 and min(states[1:]) > n, 'departures.py: end1 == end2 and min(states[1:]) > n')
        lifts.append(dict(r=r, t=q // 7, n_bits=n.bit_length(), w_bits=w.bit_length(), s=s, source_length=len(wl), head_length=len(wh), merger_ratio_lower_integer=end1 // n))
    p, hp, *_ = PREFIXES[0]
    pbad = p + 'O' + 'EE' + 'EO'
    qbad = hp + 'EO' + 'EE'
    require(both_guard(pbad, qbad) == (4804, 2 ** 16), 'departures.py: both_guard(pbad, qbad) == (4804, 2 ** 16)')
    ka, kc, kd = affine(pbad)
    ja, jc, jd = affine(qbad)
    require(F(4 * ja, jd) == 3 * F(3 * ka, kd), 'departures.py: F(4 * ja, jd) == 3 * F(3 * ka, kd)')
    require(F(-17 * ja + jc, jd) == 3 * F(-17 * ka + kc, kd) - 1, 'departures.py: F(-17 * ja + jc, jd) == 3 * F(-17 * ka + kc, kd) - 1')
    target = 4804
    G = 16
    modulus = 2 ** (57 * q + G)
    wr = (dq * target - cq) * pow(aq * 3 ** (7 * r), -1, modulus) % modulus
    j = (ternary - wr) * pow(modulus, -1, 27) % 27
    w = wr + modulus * j
    n = (2 ** (11 * r + 3) * w - 47) // 3
    h = (8 * n + 27) // 9
    Yq = (aq * 3 ** (7 * r) * w + cq) // dq
    require(run(n, 'OOE' + V * r + B * q)[0] == 3 * Yq - 17, "departures.py: run(n, 'OOE' + V * r + B * q)[0] == 3 * Yq - 17")
    require(run(h, 'OOEO' + V * r + head_run)[0] == 4 * Yq - 17, "departures.py: run(h, 'OOEO' + V * r + head_run)[0] == 4 * Yq - 17")
    k = run(3 * Yq - 17, pbad)[0]
    require(run(4 * Yq - 17, qbad)[0] == 3 * k - 1, 'departures.py: run(4 * Yq - 17, qbad)[0] == 3 * k - 1')
    require(k > n > (n + 1) // 2, 'departures.py: k > n > (n + 1) // 2')
    unpaid = dict(terminal_guard=[4804, 2 ** 16], words=[pbad, qbad], parameter_coefficients=[3 * ka, kc - 17 * ka, kd], source_bits=n.bit_length(), call_ratio_lower_integer=k // n)
    return dict(finite_prefix_price_checks=tested + 2, lifts=lifts, unpaid_repair=unpaid)
