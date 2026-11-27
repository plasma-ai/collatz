"""Exact local mathematical helpers; failed obligations raise under python -O."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, log
from pathlib import Path
import json
import random
from flint import fmpz_mat, fmpq_mat

def require(condition, message="exact certificate obligation"):
    if not condition:
        raise ValueError(message)

REPO = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
R = Fraction(9, 8)
def Qmat(e, m, n):
    require(len(e) >= m + n, 'exact certificate obligation')
    return fmpz_mat([[e[i + j + 1] - e[i + j] for j in range(n)] for i in range(m)])

def native(g0, N, K):
    e = []
    gs = [g0]
    for _ in range(N):
        digit = -gs[-1] % 8
        if digit > K:
            break
        e.append(digit)
        gs.append((9 * gs[-1] + digit) // 8)
    return (e, gs)

def source(e):
    N = len(e)
    M = 8 ** N
    dep = sum((d * 8 ** i * 9 ** (N - 1 - i) for i, d in enumerate(e)))
    g = -dep * pow(9, -N, M) % M or M
    gs = [g]
    for d in e:
        require((9 * gs[-1] + d) % 8 == 0, 'exact certificate obligation')
        gs.append((9 * gs[-1] + d) // 8)
    return gs
def differences(f):
    rows = [list(f)]
    while len(rows[-1]) > 1:
        rows.append([b - a for a, b in zip(rows[-1], rows[-1][1:])])
    return rows

def filter_roots(c):
    p = len(c) - 1
    A = sum((v * 9 ** j * 8 ** (p - j) for j, v in enumerate(c)))
    require(A, 'exact certificate obligation')
    roots = []
    for e in product(range(2), repeat=p + 1):
        dep = 0
        B = 0
        for j, d in enumerate(e):
            B += c[j] * (dep + 8 ** j * d) * 8 ** (p - j)
            dep = 9 * dep + 8 ** j * d
        g = Fraction(-B, A)
        if g <= 0 or g.denominator != 1:
            continue
        digits, gs = native(int(g), p + 100, 1)
        if digits[:p + 1] != list(e):
            continue
        ff = [b - a for a, b in zip(gs, gs[1:])]
        hs = [sum((v * ff[i + j] for j, v in enumerate(c))) for i in range(len(ff) - p)]
        roots.append(dict(g=int(g), digits=digits, states=gs, filter_values=hs))
    return roots

def variation():
    c = [1, -3, 3, -1]
    roots = filter_roots(c)
    escaped = [v for v in roots if any(v['filter_values'])]
    require(len(escaped) == 1 and escaped[0]['g'] == 1927, 'exact certificate obligation')
    require(escaped[0]['filter_values'] == [0, -1], 'exact certificate obligation')
    d = [-1, 4, -6, 4, -1]
    exits = []
    for e in product(range(2), repeat=5):
        z = sum((v * x for v, x in zip(d, e)))
        if abs(z) != 8:
            continue
        h = z // 8
        successors = []
        for new in range(2):
            zp = sum((v * x for v, x in zip(d, list(e[1:]) + [new])))
            successors.append(dict(new=new, z=zp, numerator=9 * h + zp, integral=(9 * h + zp) % 8 == 0))
        require(not any((v['integral'] for v in successors)), 'exact certificate obligation')
        exits.append(dict(pattern=e, z=z, h=h, successors=successors))
    return dict(c=c, roots=roots, first_escapes=exits)

def newton():
    minima = {}
    count = 0
    for N in range(2, 15):
        for e in product(range(2), repeat=N):
            gs = source(e)
            ff = [b - a for a, b in zip(gs, gs[1:])]
            ds = differences(ff)
            count += 1
            require(all((v >= 0 for row in ds[:4] for v in row)), 'exact certificate obligation')
            for k, row in enumerate(ds):
                lo = min(row)
                if k not in minima or lo < minima[k]['value']:
                    minima[k] = dict(value=lo, N=N, g=gs[0], word=''.join(map(str, e)), at=row.index(lo), increments=ff)
            if N <= 10 and any((v < 0 for row in ds for v in row)):
                ee, gg = native(gs[0], N + 30, 1)
                require(ee[:N] == list(e), 'exact certificate obligation')
                for k, row in enumerate(ds):
                    if min(row) < 0:
                        rec = minima[k]
                        if rec['g'] == gs[0] and rec['N'] == N:
                            rec['full_digits'] = ''.join(map(str, ee))
                            rec['full_states'] = gg
        pass
    mixed_count = 0
    for g in (56, 1927, 173248, 137, 1):
        ee, gg = native(g, 80, 1 if g not in (137, 1) else 7)
        if g in (137, 1):
            continue
        ff = [b - a for a, b in zip(gg, gg[1:])]
        for a, b, c in product(range(1, 5), repeat=3):
            for start in range(len(ff) - a - b - c):
                val = sum(((-1) ** (3 - sum(bits)) * ff[start + sum((d * z for d, z in zip((a, b, c), bits)))] for bits in product((0, 1), repeat=3)))
                require(val >= 0, 'exact certificate obligation')
                mixed_count += 1
    return dict(cases=count, minima=minima, mixed_cases=mixed_count)

def negative_cones():
    """All positive sources with a negative kth initial difference, k<=11.

    A cylinder of k+1 digits has modulus 8**(k+1). Adding one modulus
    adds exactly one to Delta**k f_0; all negative lifts are therefore
    explicitly exhausted. Continuing each lift keeps that source fixed.
    """
    records = []
    for k in range(4, 12):
        N = k + 1
        modulus = 8 ** N
        c = [(-1) ** (k - j) * comb(k, j) for j in range(N)]
        cases = 0
        worst = None
        sign_exit = None
        max_negative = 0
        for e in product(range(2), repeat=N):
            gs = source(e)
            ff = [b - a for a, b in zip(gs, gs[1:])]
            v = sum((a * b for a, b in zip(c, ff)))
            max_negative = max(max_negative, -v)
            for lift in range(max(0, -v)):
                g = gs[0] + lift * modulus
                ee, gg = native(g, 4 * k + 50, 1)
                require(ee[:N] == list(e), 'exact certificate obligation')
                require(len(ee) < 4 * k + 50, 'Unresolved survivor; retain it.')
                f = [b - a for a, b in zip(gg, gg[1:])]
                vals = [sum((cj * f[i + j] for j, cj in enumerate(c))) for i in range(len(f) - k)]
                require(vals[0] == v + lift < 0, 'exact certificate obligation')
                cases += 1
                rec = dict(g=g, k=k, digits=''.join(map(str, ee)), states=gg, values=vals, lifetime=len(ee), initial=v + lift)
                if worst is None or len(ee) > worst['lifetime']:
                    worst = rec
                if sign_exit is None and any((x >= 0 for x in vals[1:])):
                    sign_exit = rec
        records.append(dict(k=k, cases=cases, max_negative=max_negative, worst=worst, sign_exit=sign_exit))
        pass
    return dict(records=records)

def polynomial_source():
    w = [1]
    records = []
    for k in range(65):
        require(all(((1 if x > 0 else -1) == (-1) ** (k - i) for i, x in enumerate(w))), 'exact certificate obligation')
        variation = sum(map(abs, w))
        require(sum(w) == 1, 'exact certificate obligation')
        require(17 * variation == 16 ** (k + 1) + (-1) ** k, 'exact certificate obligation')
        negative = sum((-x for x in w if x < 0))
        require(negative == (variation - 1) // 2, 'exact certificate obligation')
        records.append(dict(k=k, negative_mass=negative, negative_source_bound=negative - 8 ** (k + 1)))
        if k <= 12:
            for e in product(range(2), repeat=k + 1):
                gs = source(e)
                f = [b - a for a, b in zip(gs, gs[1:])]
                a = differences(f)[k][0]
                require(8 ** (k + 1) * a == gs[0] + sum((x * d for x, d in zip(w, e))), 'exact certificate obligation')
                require(a >= -(2 ** k // 17), 'exact certificate obligation')
                if a < 0:
                    require(gs[0] <= negative - 8 ** (k + 1), 'exact certificate obligation')
        nw = [0] * (len(w) + 1)
        for j, x in enumerate(w):
            nw[j] -= 8 * x
            nw[j + 1] += 8 * x
        nw[0] += 1
        w = nw
    ee, gg = native(42432, 30, 1)
    require(''.join(map(str, ee)) == '001000', 'exact certificate obligation')
    require(differences([b - a for a, b in zip(gg, gg[1:])])[5][0] == -1, 'exact certificate obligation')
    controls = []
    for g in (1, 137):
        e, gs = native(g, 200, 7)
        ff = [b - a for a, b in zip(gs, gs[1:])]
        ds = differences(ff[:25])
        first = next((dict(k=k, at=i, value=v) for k, row in enumerate(ds) for i, v in enumerate(row) if v < 0), None)
        require(first is not None, 'exact certificate obligation')
        controls.append(dict(g=g, first_negative=first, late_fourth_min=min(differences(ff[150:])[4])))
    return dict(records=records, eight_digit_controls=controls)

def innovation():
    data=json.loads((Path(__file__).resolve().parents[1]/'assets/innovation.json').read_text())
    m=data['m'];n=data['n'];e=list(map(int,data['digits']))
    require(m==8 and n==512 and len(e)==m+n+1 and set(e)<={0,1})
    gs=source(e);require(gs[0]==data['g'])
    f = [b - a for a, b in zip(gs, gs[1:])]
    require(min(differences(f)[4]) >= 0, 'exact certificate obligation')
    F = fmpz_mat([[f[i + j] for j in range(n)] for i in range(m + 1)])
    Fp = fmpz_mat([[f[i + j] for j in range(n)] for i in range(m + 2)])
    H = int((F * F.transpose()).det())
    Hp = int((Fp * Fp.transpose()).det())
    require(H==data['gram'] and Hp==data['next_gram'] and Hp > H > 0, 'exact certificate obligation')
    denominator_num = (9 ** n - 8 ** n) * (gs[0] + 1) + 2 * n * 8 ** n
    require(8 ** (m + n) < denominator_num, 'exact certificate obligation')
    return dict(seed=40931, m=m, n=n, g=gs[0], digits=''.join(map(str, e)), gram=H, next_gram=Hp, ratio_decimal=float(Fraction(Hp, H)), innovation_squared_decimal=float(64 * Fraction(Hp, H)), affordable=False, fourth_difference_nonnegative=True)

def strict_cubic():
    cases = 0
    for N in range(5, 11):
        for e in product(range(2), repeat=N):
            gs = source(e)
            f = [b - a for a, b in zip(gs, gs[1:])]
            ds = differences(f)
            if N >= 6:
                require(ds[3][0] > 0, 'exact certificate obligation')
            for a, b, c in product(range(1, 4), repeat=3):
                if a + b + c + 1 > N or (a, b, c) == (1, 1, 1):
                    continue
                value = sum(((-1) ** (3 - sum(bits)) * f[sum((d * z for d, z in zip((a, b, c), bits)))] for bits in product((0, 1), repeat=3)))
                require(value > 0, 'exact certificate obligation')
                cases += 1
    return dict(mixed_strict_cases=cases, max_native_digits=10)
