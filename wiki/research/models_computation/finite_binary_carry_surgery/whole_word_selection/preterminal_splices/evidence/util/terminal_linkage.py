"""Exact first tests of terminal linkage; all cutoffs are physical caps."""
from collections import Counter
from fractions import Fraction
from math import gcd
import json
from pathlib import Path
OUT = Path(__file__).parents[1] / 'output'

def step(x, d=1, a=3):
    return (a * x + d) // 2 if x % 2 else x // 2

def oddpart(x):
    if not x > 0:
        raise ValueError('Failed obligation: x > 0')
    return x >> (x & -x).bit_length() - 1

def data(w, a=3):
    A, S, Q = (1, 0, 1)
    for c in w:
        if c == '1':
            A, S = (a * A, a * S + Q)
        Q *= 2
    return (A, S, Q)

def cycle(x, d=1, a=3):
    z, ph = (x, [])
    while z not in ph:
        ph.append(z)
        z = step(z, d, a)
    if not z == x:
        raise ValueError('Failed obligation: z == x')
    return ph

def path(y, N, d=1, a=3):
    z, seen, ph = (y, {}, [])
    while z < N and z not in seen:
        seen[z] = len(ph)
        ph.append(z)
        z = oddpart(a * z + d)
    if z >= N:
        return ('exit', ph, z)
    return ('pure' if z == y else 'tail', ph, z)

def full_prefix(y, end, d):
    z, w = (y, '')
    while z != end:
        w += str(z % 2)
        z = step(z, d)
    return w

def family(x, d):
    ph = cycle(x, d)
    odds = [n for n in ph if n % 2]
    X, N = (min(ph), max(odds))
    R = min(X // d - 1, (N // d - 1) // 2)
    counts = Counter()
    destinations = Counter()
    examples = {}
    accepted = []
    for n in odds:
        for b in range(-R, R + 1):
            y = oddpart(n - d * b)
            if not d < y < N:
                continue
            e = ((n - d * b) // y).bit_length() - 1
            kind, op, z = path(y, N, d)
            counts[kind] += 1
            row = dict(n=n, b=b, e=e, y=y, kind=kind, end=z)
            if kind != 'exit':
                target = cycle(z, d)
                c = min(target)
                u = full_prefix(y, c, d)
                A, S, Q = data(u)
                if not A * y + d * S == Q * c:
                    raise ValueError('Failed obligation: A * y + d * S == Q * c')
                if not A * n == d * A * b + (1 << e) * (Q * c - d * S):
                    raise ValueError('Failed obligation: A * n == d * A * b + (1 << e) * (Q * c - d * S)')
                row.update(c=c, u=u, h=u.count('1'), t=len(u), S=S, target_word=''.join((str(t % 2) for t in cycle(c, d))), target_max=max(target))
                destinations[kind, c, max(target)] += 1
            examples.setdefault(kind, row)
            if kind == 'pure':
                accepted.append(row)
    return dict(d=d, X=X, N=N, M=max(ph), R=R, w=''.join((str(t % 2) for t in ph)), counts=counts, examples=examples, accepted=accepted, destinations=[dict(kind=key[0], minimum=key[1], maximum=key[2], count=cnt) for key, cnt in sorted(destinations.items())])

def lower_cycles(N, d):
    done = bytearray((N - 1) // 2)
    cycles = []
    for s in range(1, N, 2):
        if done[s // 2]:
            continue
        seen, ps, z = ({}, [], s)
        while z < N and (not done[z // 2]) and (z not in seen):
            seen[z] = len(ps)
            ps.append(z)
            z = oddpart(3 * z + d)
        if z in seen:
            cyc = cycle(min(ps[seen[z]:]), d)
            cycles.append(dict(min=min(cyc), max=max(cyc), p=len(cyc), k=sum((n % 2 for n in cyc)), gcd=gcd(min(cyc), d)))
        for v in ps:
            done[v // 2] = 1
    return sorted(cycles, key=lambda c: c['max'])

def main():
    rows = [family(7055, 29), family(23, 5), family(10339, 2617)]
    rows[0]['all_lower_cycles'] = lower_cycles(rows[0]['N'], 29)
    for row in rows:
        for cert in [v for v in row['examples'].values() if v['kind'] != 'exit'] + row['accepted']:
            d, c, u, v = (row['d'], cert['c'], cert['u'], cert['target_word'])
            A, S, Q = data(u)
            for r in range(1, 9):
                Ar, Sr, Qr = data(u + v * r)
                if not Fraction(Q * c - d * S, A) == Fraction(Qr * c - d * Sr, Ar) == cert['y']:
                    raise ValueError("Failed obligation: Fraction(Q * c - d * S, A) == Fraction(Qr * c - d * Sr, Ar) == cert['y']")
    for y in [1, 3, 5, 7, 9, 13, 17, 21, 27, 85]:
        u = full_prefix(y, 1, 1)
        A, S, Q = data(u)
        for r in range(1, 9):
            Ar, Sr, Qr = data(u + '10' * r)
            if not Qr - Sr == 3 ** r * (Q - S):
                raise ValueError('Failed obligation: Qr - Sr == 3 ** r * (Q - S)')
            if not Fraction(Qr - Sr, Ar) == y:
                raise ValueError('Failed obligation: Fraction(Qr - Sr, Ar) == y')
    (OUT / 'terminal_linkage.json').write_text(json.dumps(rows, indent=2) + '\n')
    for row in rows:
        print(json.dumps(row))
    print('ALL CHECKS PASSED')
if __name__ == '__main__':
    main()
