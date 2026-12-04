"""Source-conditioned replacement by a literal preterminal prefix.

Finite first tests on two specified native sources, not a unit supplier.
"""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import json
from util.terminal_linkage import cycle, data, oddpart, path, step, family
from util.local_repairs import rational_phases

def splice_certificate(d, n, w, y, u, ell):
    source = cycle(n, d)
    if not ''.join((str(t % 2) for t in source)) == w:
        raise ValueError("Failed obligation: ''.join((str(t % 2) for t in source)) == w")
    if not 0 < ell < len(w):
        raise ValueError('Failed obligation: 0 < ell < len(w)')
    P, R = (w[:ell], w[ell:])
    m = source[ell]
    Au, Su, Qu = data(u)
    ar, sr, qr = data(R)
    c = F(Au * y + d * Su, Qu)
    if not c.denominator == 1:
        raise ValueError('Failed obligation: c.denominator == 1')
    c = int(c)
    Delta = qr * Qu - ar * Au
    E = qr * (n - y) - ar * (m - c)
    A, S, Q = data(u + R)
    if not Delta == Q - A:
        raise ValueError('Failed obligation: Delta == Q - A')
    if not d * S - Delta * y == Qu * E:
        raise ValueError('Failed obligation: d * S - Delta * y == Qu * E')
    if Delta <= 0 or E <= 0 or E % Delta:
        return None
    z = y + Qu * E // Delta
    ph = rational_phases(u + R, d)
    if not (ph[0] == z and all((v.denominator == 1 for v in ph))):
        raise ValueError('Failed obligation: ph[0] == z and all((v.denominator == 1 for v in ph))')
    if max(ph) >= max(source):
        return None
    return dict(d=d, n=n, m=m, y=y, c=c, w=w, u=u, R=R, ell=ell, Delta=Delta, E=E, z=z, target=[int(v) for v in ph], minimum=int(min(ph)), maximum=int(max(ph)), source_maximum=max(source), positive_window=min(ph) > d, endpoint=F(Au * z + d * Su, Qu).__str__())

def finite_first_test(x, d):
    source = cycle(x, d)
    w = ''.join((str(t % 2) for t in source))
    N = max((n for n in source if n % 2))
    M = max(source)
    X = min(source)
    Rbound = min(X // d - 1, (N // d - 1) // 2)
    counts = Counter()
    successes = []
    cache = {}
    for i, n in enumerate(source):
        if n % 2 == 0:
            continue
        wr = w[i:] + w[:i]
        for b in range(-Rbound, Rbound + 1):
            raw = n - d * b
            y = oddpart(raw)
            if not d < y < N:
                continue
            if y not in cache:
                kind, op, end = path(y, N, d)
                anchors = []
                if kind == 'tail' and 1 in op:
                    z, u = (y, '')
                    while z != 1:
                        if z & z - 1 == 0:
                            if not z < M:
                                raise ValueError('Failed obligation: z < M')
                            anchors.append((z, u))
                        u += str(z % 2)
                        z = step(z, d)
                    anchors.append((1, u))
                cache[y] = anchors
            for c, u in cache[y]:
                counts['anchor_occurrences'] += 1
                for ell in range(1, len(w)):
                    counts['splice_occurrences'] += 1
                    cert = splice_certificate(d, n, wr, y, u, ell)
                    if cert is not None:
                        cert.update(b=b, e=(raw // y).bit_length() - 1)
                        successes.append(cert)
                        counts['capped_integral'] += 1
                        if cert['positive_window']:
                            counts['positive_window'] += 1
    unique = {(r['u'] + r['R'], r['z']): r for r in successes}
    return dict(d=d, x=x, source=source, R=Rbound, counts=counts, unique_successes=list(unique.values()))

def main():
    source = cycle(1327, 5)
    w = ''.join((str(t % 2) for t in source))
    if not (w[-2:] == '11' and source[-2:] == [587, 883]):
        raise ValueError("Failed obligation: w[-2:] == '11' and source[-2:] == [587, 883]")
    if not 1327 - 5 * 35 == 128 * 9:
        raise ValueError('Failed obligation: 1327 - 5 * 35 == 128 * 9')
    cert = splice_certificate(5, 1327, w, 9, '100', 25)
    if not cert is not None:
        raise ValueError('Failed obligation: cert is not None')
    if not (cert['Delta'], cert['E'], cert['z']) == (5, 25, 49):
        raise ValueError("Failed obligation: (cert['Delta'], cert['E'], cert['z']) == (5, 25, 49)")
    if not cert['target'] == [49, 76, 38, 19, 31]:
        raise ValueError("Failed obligation: cert['target'] == [49, 76, 38, 19, 31]")
    if not (cert['maximum'] == 76 < 4162 and cert['minimum'] == 19 > 5):
        raise ValueError("Failed obligation: cert['maximum'] == 76 < 4162 and cert['minimum'] == 19 > 5")
    if not cycle(4, 5) == [4, 2, 1]:
        raise ValueError('Failed obligation: cycle(4, 5) == [4, 2, 1]')
    if not data('001') == (3, 4, 8):
        raise ValueError("Failed obligation: data('001') == (3, 4, 8)")
    if not 32 * 8 - 27 * 3 == 175 > 25:
        raise ValueError('Failed obligation: 32 * 8 - 27 * 3 == 175 > 25')
    trace = [9]
    while trace[-1] != 1:
        trace.append(step(trace[-1], 5))
    if not trace == [9, 16, 8, 4, 2, 1]:
        raise ValueError('Failed obligation: trace == [9, 16, 8, 4, 2, 1]')
    if not path(9, 2773, 5)[0] == 'tail':
        raise ValueError("Failed obligation: path(9, 2773, 5)[0] == 'tail'")
    print('EXPLICIT CERTIFICATE', json.dumps(cert))
    rows = [finite_first_test(187, 5), finite_first_test(283, 13)]
    pure13 = family(283, 13)
    lower13 = cycle(319, 13)
    if not lower13 == [319, 485, 734, 367, 557, 842, 421, 638]:
        raise ValueError('Failed obligation: lower13 == [319, 485, 734, 367, 557, 842, 421, 638]')
    if not max(lower13) == 842 < max(rows[1]['source']) == 986:
        raise ValueError("Failed obligation: max(lower13) == 842 < max(rows[1]['source']) == 986")
    if not not [v for v in pure13['accepted'] if v['c'] > 13]:
        raise ValueError("Failed obligation: not [v for v in pure13['accepted'] if v['c'] > 13]")
    rows[1]['smaller_native_cycle'] = lower13
    rows[1]['pure_family_counts'] = dict(pure13['counts'])
    dest = Path(__file__).parents[1] / 'output' / 'splice.json'
    dest.write_text(json.dumps(dict(certificate=cert, tests=rows), indent=2) + '\n')
    for row in rows:
        print('FIRST TEST', row['d'], row['x'], dict(row['counts']), 'unique', len(row['unique_successes']))
        if row['d'] == 13:
            for r in row['unique_successes'][:3]:
                print(json.dumps(r))
    print('ALL CHECKS PASSED')
if __name__ == '__main__':
    main()
