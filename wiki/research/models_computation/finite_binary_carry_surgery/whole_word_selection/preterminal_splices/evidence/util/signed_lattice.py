"""Two-ended splice lattice and its exact complete-height interval."""
from fractions import Fraction as F
from math import floor, ceil
from pathlib import Path
import json
from util.terminal_linkage import data, cycle
from util.splice import splice_certificate
from util.terminal_completion import smallest_completion, backward_pair

def lattice(d, n, w, U, cut):
    source = cycle(n, d)
    if not w == ''.join((str(x % 2) for x in source)):
        raise ValueError("Failed obligation: w == ''.join((str(x % 2) for x in source))")
    R = w[cut:]
    m, M = (source[cut], max(source))
    a, s, q = data(R)
    Au, Su, Qu = data(U)
    Delta = q * Qu - a * Au
    J = Qu * m - Au * n - d * Su
    if not Delta != 0:
        raise ValueError('Failed obligation: Delta != 0')
    h = F(J, Delta)
    phases = []
    for j in range(len(U)):
        Aj, Sj, Qj = data(U[:j])
        phases.append((F(Aj * n + d * Sj, Qj), F(Aj * a, Qj)))
    for j in range(len(R)):
        Aj, Sj, Qj = data(R[:j])
        phases.append((F(Aj * m + d * Sj, Qj), F(Aj * q, Qj)))
    lo = max(((v - M) / b for v, b in phases))
    hi = min((v / b for v, b in phases))
    first, last = (floor(lo) + 1, ceil(hi) - 1)
    for z in range(first - 2, last + 3):
        if not (first <= z <= last) == all((0 < v - b * z < M for v, b in phases)):
            raise ValueError('Failed obligation: (first <= z <= last) == all((0 < v - b * z < M for v, b in phases))')
    target = [v - b * h for v, b in phases]
    if not target[0] == n - a * h:
        raise ValueError('Failed obligation: target[0] == n - a * h')
    if not target[len(U)] == m - q * h:
        raise ValueError('Failed obligation: target[len(U)] == m - q * h')
    A, S, Q = data(U + R)
    if not target[0] == F(d * S, Q - A):
        raise ValueError('Failed obligation: target[0] == F(d * S, Q - A)')
    return dict(d=d, n=n, m=m, w=w, U=U, R=R, M=M, Delta=Delta, J=J, h=h, lower=lo, upper=hi, first=first, last=last, target=target, multipliers=dict(a=a, q=q, Au=Au, Qu=Qu))

def check_fixture(d, n, U, cut, y_expected):
    source = cycle(n, d)
    w = ''.join((str(x % 2) for x in source))
    seed = smallest_completion(U, d, lower=1)
    if not seed['y'] == y_expected:
        raise ValueError("Failed obligation: seed['y'] == y_expected")
    cert = splice_certificate(d, n, w, seed['y'], U, cut)
    if not cert is not None:
        raise ValueError('Failed obligation: cert is not None')
    lat = lattice(d, n, w, U, cut)
    if not lat['h'].denominator == 1:
        raise ValueError("Failed obligation: lat['h'].denominator == 1")
    if not [F(x) for x in cert['target']] == lat['target']:
        raise ValueError("Failed obligation: [F(x) for x in cert['target']] == lat['target']")
    if not lat['lower'] < lat['h'] < lat['upper']:
        raise ValueError("Failed obligation: lat['lower'] < lat['h'] < lat['upper']")
    t = F(cert['E'], cert['Delta'])
    if not (t.denominator == 1 and t >= 1):
        raise ValueError('Failed obligation: t.denominator == 1 and t >= 1')
    h = lat['h']
    if not h != 0:
        raise ValueError('Failed obligation: h != 0')
    a, q, Au, Qu = (lat['multipliers'][k] for k in ('a', 'q', 'Au', 'Qu'))
    M = lat['M']
    if not (a * abs(h) <= M - 1 and q * abs(h) <= M - 1):
        raise ValueError('Failed obligation: a * abs(h) <= M - 1 and q * abs(h) <= M - 1')
    if not (Qu * t <= M - 1 - seed['y'] and Au * t <= M - 1 - seed['c']):
        raise ValueError("Failed obligation: Qu * t <= M - 1 - seed['y'] and Au * t <= M - 1 - seed['c']")
    if not len(U) <= (M - 4).bit_length() - 1:
        raise ValueError('Failed obligation: len(U) <= (M - 4).bit_length() - 1')
    if not len(lat['R']) <= (M - 1).bit_length() - 1:
        raise ValueError("Failed obligation: len(lat['R']) <= (M - 1).bit_length() - 1")
    if not (lat['J'] % lat['Delta'] == 0 and cert['E'] % cert['Delta'] == 0):
        raise ValueError("Failed obligation: lat['J'] % lat['Delta'] == 0 and cert['E'] % cert['Delta'] == 0")
    return dict(lattice=lat, seed=seed, certificate=cert)

def main():
    unit_seed = smallest_completion('101')
    if not (unit_seed['y'], unit_seed['c']) == (113, 128):
        raise ValueError("Failed obligation: (unit_seed['y'], unit_seed['c']) == (113, 128)")
    rows = [check_fixture(5, 1327, '100', 25, 9), check_fixture(13, 431, '101', 3, 445)]
    if not rows[0]['lattice']['h'] == 142:
        raise ValueError("Failed obligation: rows[0]['lattice']['h'] == 142")
    second = rows[1]['lattice']
    if not (second['Delta'], second['J'], second['h']) == (13, -26, -2):
        raise ValueError("Failed obligation: (second['Delta'], second['J'], second['h']) == (13, -26, -2)")
    if not (second['lower'], second['upper']) == (F(-5), F(493, 32)):
        raise ValueError("Failed obligation: (second['lower'], second['upper']) == (F(-5), F(493, 32))")
    if not (second['first'], second['last']) == (-4, 15):
        raise ValueError("Failed obligation: (second['first'], second['last']) == (-4, 15)")
    if not second['target'][3] == 557 > second['m'] == 493:
        raise ValueError("Failed obligation: second['target'][3] == 557 > second['m'] == 493")
    hits = backward_pair()['hits']
    if not len(hits) == 1:
        raise ValueError('Failed obligation: len(hits) == 1')
    if not (hits[0]['b'], hits[0]['e']) == (-17493, 9):
        raise ValueError("Failed obligation: (hits[0]['b'], hits[0]['e']) == (-17493, 9)")
    if not next((e for e in range(1, 13) if pow(2, e, 13) == 1)) == 12:
        raise ValueError('Failed obligation: next((e for e in range(1, 13) if pow(2, e, 13) == 1)) == 12')
    if not [e for e in range(12) if (431 - pow(2, e, 13) * 445) % 13 == 0] == [9]:
        raise ValueError('Failed obligation: [e for e in range(12) if (431 - pow(2, e, 13) * 445) % 13 == 0] == [9]')
    for row in rows:
        lat = row['lattice']
        print('LATTICE', lat['d'], 'h', lat['h'], 'interval', lat['lower'], lat['upper'], 'integer range', lat['first'], lat['last'])
    (Path(__file__).parents[1] / 'output' / 'signed_lattice.json').write_text(json.dumps(rows, default=str, indent=2) + '\n')
    print('ALL CHECKS PASSED')
if __name__ == '__main__':
    main()
