"""Exact integer and rational obligations; failures remain active under -O."""

from collections import Counter
from fractions import Fraction
from pathlib import Path
import json

def orbit(n, a, c, N):
    xs = [n]
    for _ in range(N):
        x = xs[-1]
        xs.append(x // 2 if x % 2 == 0 else (a * x + c) // 2)
    return xs

def grouped_energy(ys, groups):
    E = len(ys) ** 2
    for h in range(1, len(ys)):
        C = Counter((ys[t + h] - ys[t] for t in range(len(ys) - h) if groups[t + h] == groups[t]))
        E += 2 * sum((c * c for c in C.values()))
    return E

def polynomial(terms):
    return Counter(terms)

def norm_density(terms):
    return Counter(((t - v, y - z) for t, y in terms for v, z in terms))

def pairing(n, a, c, N):
    xs = orbit(n, a, c, N)
    head = []
    B = []
    A0 = []
    A1 = []
    C = []
    t = 0
    while t < N and xs[t] % 2 == 0:
        head.append((t + 1, xs[t + 1]))
        t += 1
    while t < N:
        if not xs[t] % 2:
            raise ArithmeticError('Failed obligation: xs[t] % 2')
        B.append((t + 1, xs[t + 1]))
        t += 1
        j = 0
        while t < N and xs[t] % 2 == 0:
            j += 1
            (A1 if j % 2 else A0).append((t + 1, xs[t + 1]))
            t += 1
        if j % 2:
            C.append((t, xs[t]))
    if not polynomial(A1) == polynomial([(t - 1, 2 * y) for t, y in A0]) + polynomial(C):
        raise ArithmeticError('Failed obligation: polynomial(A1) == polynomial([(t - 1, 2 * y) for t, y in A0]) + polynomial(C)')
    if not polynomial(head + B + A0 + A1) == polynomial([(t + 1, xs[t + 1]) for t in range(N)]):
        raise ArithmeticError('Failed obligation: polynomial(head + B + A0 + A1) == polynomial([(t + 1, xs[t + 1]) for t in range(N)])')
    paired_terminal = 0
    Cint = []
    BC = []
    Cpair = []
    K = []
    terminal_boundary = []
    Bset = set(B)
    for t, x in C:
        if t == N:
            terminal_boundary.append((t, x))
            continue
        if not x % 2:
            raise ArithmeticError('Failed obligation: x % 2')
        if not (t + 1, (a * x + c) // 2) in Bset:
            raise ArithmeticError('Failed obligation: (t + 1, (a * x + c) // 2) in Bset')
        paired_terminal += 1
        Cint.append((t, x))
        BC.append((t + 1, (a * x + c) // 2))
        if t + 2 <= N and (a * x + c) // 2 % 2 == 0:
            Cpair.append((t, x))
            K.append((t + 2, (a * x + c) // 4))
            if not xs[t + 2] == (a * x + c) // 4:
                raise ArithmeticError('Failed obligation: xs[t + 2] == (a * x + c) // 4')
    for t, y in A0:
        if t < N and y % 2:
            if not (t + 1, (a * y + c) // 2) in Bset:
                raise ArithmeticError('Failed obligation: (t + 1, (a * y + c) // 2) in Bset')
    if not polynomial([(t, 2 * y) for t, y in BC]) == polynomial([(t + 1, a * y + c) for t, y in Cint]):
        raise ArithmeticError('Failed obligation: polynomial([(t, 2 * y) for t, y in BC]) == polynomial([(t + 1, a * y + c) for t, y in Cint])')
    if not polynomial([(t, 4 * y) for t, y in K]) == polynomial([(t + 2, a * y + c) for t, y in Cpair]):
        raise ArithmeticError('Failed obligation: polynomial([(t, 4 * y) for t, y in K]) == polynomial([(t + 2, a * y + c) for t, y in Cpair])')
    DC = norm_density(Cint)
    DB = norm_density(BC)
    if not DB == Counter({(h, a * d // 2): v for (h, d), v in DC.items()}):
        raise ArithmeticError('Failed obligation: DB == Counter({(h, a * d // 2): v for (h, d), v in DC.items()})')
    DP = norm_density(Cpair)
    DK = norm_density(K)
    if not all((d % 4 == 0 for h, d in DP)):
        raise ArithmeticError('Failed obligation: all((d % 4 == 0 for h, d in DP))')
    if not DK == Counter({(h, a * d // 4): v for (h, d), v in DP.items()}):
        raise ArithmeticError('Failed obligation: DK == Counter({(h, a * d // 4): v for (h, d), v in DP.items()})')
    return dict(n=str(n), a=a, c=c, N=N, head=len(head), B=len(B), A1=len(A1), A0=len(A0), unpaired_odd_halving_terminals=len(C), terminal_odd_successors_retained=paired_terminal, terminal_odd_then_even_pairs=len(Cpair), terminal_boundary=terminal_boundary)

def formal(m):
    ds = [6 * j + 5 for j in range(m)] + [6 * (10 * m + 2 * j) + 5 for j in range(m)]
    ys = []
    groups = []
    B = []
    A0 = []
    A1 = []
    large = 10 ** 9
    for j, d in enumerate(ds):
        for k in range(3):
            y = 6 * (large + (3 * j + k + 1) ** 2) + 5
            ys.append(y)
            groups.append(1)
            B.append((len(ys), y))
        ys.append(4 * d)
        groups.append(1)
        B.append((len(ys), 4 * d))
        ys.append(2 * d)
        groups.append(0)
        A1.append((len(ys), 2 * d))
        ys.append(d)
        groups.append(0)
        A0.append((len(ys), d))
    if not len(set(ys)) == len(ys):
        raise ArithmeticError('Failed obligation: len(set(ys)) == len(ys)')
    if not polynomial(A1) == polynomial([(t - 1, 2 * y) for t, y in A0]):
        raise ArithmeticError('Failed obligation: polynomial(A1) == polynomial([(t - 1, 2 * y) for t, y in A0])')
    for t in range(1, len(ys)):
        if not groups[t] == ys[t - 1] % 2:
            raise ArithmeticError('Failed obligation: groups[t] == ys[t - 1] % 2')
        if groups[t] == 0:
            if not ys[t] == ys[t - 1] // 2:
                raise ArithmeticError('Failed obligation: ys[t] == ys[t - 1] // 2')
    odd_fail = sum((groups[t] == 1 and ys[t] != (3 * ys[t - 1] + 1) // 2 for t in range(1, len(ys))))
    rz = [y % 3 for y in ys]
    EZ = grouped_energy(ys, groups)
    EU = grouped_energy(ys, rz)
    return dict(m=m, N=len(ys), odd=4 * len(ds), even=2 * len(ds), A0=len(ds), A1=len(ds), C=0, distinct_outputs=True, energy_difference=EU - EZ, count_difference=6 * len(ds) ** 2, energy_Z=EZ, energy_U=EU, odd_forcing_failures=odd_fail)

def run():
    xs = orbit(81, 3, 1, 16)
    if not xs == [81, 122, 61, 92, 46, 23, 35, 53, 80, 40, 20, 10, 5, 8, 4, 2, 1]:
        raise ArithmeticError('Failed obligation: xs == [81, 122, 61, 92, 46, 23, 35, 53, 80, 40, 20, 10, 5, 8, 4, 2, 1]')
    if not len(set(xs)) == len(xs):
        raise ArithmeticError('Failed obligation: len(set(xs)) == len(xs)')
    P = [x % 2 for x in xs[:-1]]
    R = [x % 3 for x in xs[1:]]
    EZ = grouped_energy(xs[1:], P)
    EU = grouped_energy(xs[1:], R)
    if not EU - EZ == -4:
        raise ArithmeticError('Failed obligation: EU - EZ == -4')
    counts = Counter(P)
    Zmax = sum((v * v for v in counts.values()))
    r = 9
    lam = Fraction(1, 4 ** r)
    lower = 4 * lam ** 2 - lam ** 3 * Zmax * EZ
    if not lower > 3 * lam ** 2:
        raise ArithmeticError('Failed obligation: lower > 3 * lam ** 2')
    certificate = dict(n=81, N=16, states=xs, counts=dict(counts), residues=dict(Counter(R)), energy_Z=EZ, energy_U=EU, Z_max=Zmax, r=r, lambda_value=str(lam), reassociation_lower_bound=str(lower), strictly_above=str(3 * lam ** 2), terminal_full_pd=True)
    rows = []
    for n, a, c, N in [(27, 3, 1, 16), (27, 3, 1, 72), (81, 3, 1, 16), (26, 3, 1, 8), (2 ** 200, 3, 1, 205), ((4 ** 30 - 1) // 3, 3, 1, 65), (2 ** 200 - 1, 3, 1, 1024), (2081751768559, 3, 1, 512), (5, 3, -1, 300), (17, 3, -1, 300), (13, 5, 1, 300), (7, 5, 1, 512)]:
        row = pairing(n, a, c, N)
        rows.append(row)
    controls = []
    for m in (8, 16, 32, 64, 128):
        row = formal(m)
        controls.append(row)
        if row['energy_difference'] < 0:
            break
    if not controls[-1]['energy_difference'] < 0:
        raise ArithmeticError("Failed obligation: controls[-1]['energy_difference'] < 0")
    last = controls[-1]
    flam = Fraction(1, 4 ** 11)
    fmax = last['odd'] ** 2 + last['even'] ** 2
    flower = -last['energy_difference'] * flam ** 2 - flam ** 3 * fmax * last['energy_Z']
    if not flower > 0:
        raise ArithmeticError('Failed obligation: flower > 0')
    last['positive_reassociation_certificate'] = dict(r=11, lower=str(flower))
    return dict(certificate=certificate, pairing_tests=rows, formal_controls=controls)
