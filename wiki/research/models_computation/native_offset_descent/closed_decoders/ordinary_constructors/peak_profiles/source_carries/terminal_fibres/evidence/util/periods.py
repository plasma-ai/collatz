from .checks import require

"""Whole-source-period first test for the unresolved native carry states.

Exactly follows a rational closed source, always labeled rational. Its full
word supplies every requested source bit, as an ordinary closed source would.
Reports all target productions, both counts, first height failure and closure.
It is not ordinary-source coverage.
"""
from fractions import Fraction as F
from pathlib import Path
import json, math

ROOT = Path(__file__).resolve().parent
P = (1, 2, 1, 2, 2)
Q = (1, 2, 1, 2, 1, 2, 2)
MAC = {1: P + Q, 2: P + P + Q}
SEEDS = ((4, 27), (7, 223), (8, 447), (9, 849), (10, 1731), (10, 1761), (11, 3643))


def v2(n):
    if not n:
        raise ValueError('zero production')
    return (abs(n) & -abs(n)).bit_length() - 1


def source(ms):
    n = E = C = 0
    for m in ms:
        nm, em = (5 * m + 7, 8 * m + 11)
        C = 3**nm * C + 2 ** (E + 8 * m)
        n += nm
        E += em
    D = 2**E - 3**n
    if D <= 0:
        return None
    z = F(C, D)
    cuts = []
    orig = []
    x = (93312 * z + 319) / 13
    start = x
    for m in ms:
        cuts.append(z)
        for a in MAC[m]:
            t = 3 * x + 1
            require(
                v2(t.numerator) - v2(t.denominator) == a,
                'required: v2(t.numerator) - v2(t.denominator) == a',
            )
            orig.append(t)
            x = t / 2**a
        z = (3 ** (5 * m + 7) * z + 2 ** (8 * m)) / 2 ** (8 * m + 11)
        require(x == (93312 * z + 319) / 13, 'required: x == (93312 * z + 319) / 13')
    require(x == start and z == cuts[0], 'required: x == start and z == cuts[0]')
    return dict(n=n, E=E, D=D, z=z, cuts=cuts, M=max(orig))


def follow(src, ms, phase, s, b, cap=5000):
    cuts = src['cuts']
    z = cuts[phase]
    y0 = F(2) ** s * z + F(b)
    if y0.denominator % 2 == 0 or y0.numerator % 2 == 0:
        return dict(reason='nonodd_entry')
    d = y0.denominator
    u = y0.numerator
    seen = {}
    S = 0
    maxp = F(0)
    trace = []
    for k in range(cap):
        if u in seen:
            j, oldS = seen[u]
            np = k - j
            ep = S - oldS
            return dict(
                reason='cycle',
                steps=k,
                period=np,
                target_even=ep,
                same_ratio=ep * src['n'] == src['E'] * np,
                complete_max=str(maxp),
                source_max=str(src['M']),
                debt=str(F(S) - F(k * src['E'], src['n'])),
                trace=trace,
            )
        seen[u] = (k, S)
        p = 3 * u + d
        e = v2(p)
        prod = F(p, d)
        maxp = max(maxp, prod)
        if e < 1:
            return dict(reason='nonodd_target')
        if prod >= src['M']:
            return dict(
                reason='height',
                step=k + 1,
                production=str(prod),
                source_max=str(src['M']),
                debt=str(F(S) - F(k * src['E'], src['n'])),
                trace=trace,
            )
        u = p // 2**e
        S += e
        if (k + 1) % src['n'] == 0:
            debt = S - (k + 1) // src['n'] * src['E']
            by = F(u, d) - F(2) ** (s - debt) * z
            trace.append(
                dict(
                    source_returns=(k + 1) // src['n'],
                    debt=debt,
                    offset=str(by),
                    target=str(F(u, d)),
                )
            )
        require(math.gcd(u, d) == 1, 'required: math.gcd(u, d) == 1')
    return dict(
        reason='cap',
        steps=cap,
        trace=trace,
        complete_max=str(maxp),
        source_max=str(src['M']),
    )


def run():
    words = ['AABBBBB', 'ABBABBB', 'ABABBBB', 'AAABBBBBBBB', 'ABBBABBBABB']
    counts = {}
    total = 0
    for letters in words:
        ms = tuple(2 if c == 'A' else 1 for c in letters)
        src = source(ms)
        require(src is not None, 'positive rational complete source')
        for phase in range(len(ms)):
            for s, b in SEEDS:
                row = follow(src, ms, phase, s, b)
                counts[row['reason']] = counts.get(row['reason'], 0) + 1
                total += 1
    require(
        total == 301 and counts == {'height': 185, 'cap': 116},
        'complete rational period tests through 5000 steps',
    )
    bank = json.loads(
        (
            Path(__file__).resolve().parents[1] / 'assets/period_boundaries.json'
        ).read_text()
    )
    reasons = []
    debts = []
    for rec in bank:
        win, s, b = rec['state']
        prefix = tuple(win) + (rec['next'],)
        ms = tuple(2 if c == 'A' else 1 for c in rec['source'])
        require(ms[: len(prefix)] == prefix, 'whole observed source window retained')
        src = source(ms)
        require(
            src is not None and 41 * src['E'] < 65 * src['n'],
            'near-critical rational source',
        )
        row = follow(src, ms, 0, s, b)
        reasons.append(row['reason'])
        if row['reason'] == 'height':
            require(row['step'] == 1028, 'literal boundary height-failure step')
        else:
            debts.append(row['trace'][-1]['debt'])
    require(
        len(reasons) == 6
        and reasons.count('height') == 1
        and reasons.count('cap') == 5,
        'six complete-period boundary tests',
    )
    require(
        min(debts) == 1974 and max(debts) == 2188,
        'rational surviving boundary debt range',
    )
    print('rational whole-period tests:', counts, 'six boundaries:', reasons)
