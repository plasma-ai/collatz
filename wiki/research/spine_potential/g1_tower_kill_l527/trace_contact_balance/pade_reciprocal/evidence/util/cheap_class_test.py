"""Exact retained finite checks; output is diagnostic, never a premise."""
from common import ASSETS, OUTPUT, require, load_basis
from pathlib import Path
import sys, json
from math import gcd, log2
from flint import fmpz_poly
HERE = ASSETS
from pencil import coords, polypair
from common import egcd
sys.set_int_max_str_digits(0)

def main(k):
    T = 4 ** k - 1
    c = (T - 1) // 2
    b = 2 * k + 21
    h = c + b
    dat = json.loads((ASSETS / f'pencil_{k}.json').read_text())
    d = int(dat['d'])
    m0, m1, n0, n1 = map(int, dat['pencil'])
    ri = pow((m0 * n1 - m1 * n0) % d, -1, d)
    U1, U2 = [tuple((fmpz_poly(p) for p in V)) for V in dat['minimal_pair']]
    raw = load_basis(k)['P']
    rows = list(raw)
    for a, bb in zip(raw, raw[1:]):
        for s in (1, -1):
            rows.append([x + s * y for x, y in zip(a, bb)])
    ps = []
    logs = []
    for row in rows:
        vv = coords(polypair(row, h), U1, U2, T, b)
        require(all((x % 2 == 0 for x in vv)), 'all((x % 2 == 0 for x in vv))')
        vv = [x // 2 for x in vv]
        aa = [ri * (n1 * vv[i] - m1 * vv[b + i]) % d for i in range(b)]
        zz = [ri * (-n0 * vv[i] + m0 * vv[b + i]) % d for i in range(b)]
        require(zz[0] == aa[-1] == 0 and zz[1:] == aa[:-1], 'zz[0] == aa[-1] == 0 and zz[1:] == aa[:-1]')
        ps.append(aa[:-1])
        logs.append(0.5 * log2(sum((x * x for x in row))))
    matches = []
    primitive = 0
    for i, p in enumerate(ps):
        p = p[::-1]
        gg = d
        bez = [0] * len(p)
        for j, x in enumerate(p):
            new, s, t = egcd(gg, x)
            bez = [s * y for y in bez]
            bez[j] += t
            gg = new
        if gg != 1:
            continue
        primitive += 1
        for j, q in enumerate(ps):
            scalar = sum((x * y for x, y in zip(bez, q))) % d
            if gcd(scalar, d) == 1 and all(((y - scalar * x) % d == 0 for x, y in zip(p, q))):
                matches.append([i, j, str(scalar)])
    result = {'k': k, 'basis_size': len(raw), 'pool_size': len(rows), 'primitive_classes_tested': primitive, 'pool_log_norm_min': min(logs), 'pool_log_norm_max': max(logs), 'unit_projective_reciprocal_matches': matches, 'scope': 'basis rows and sums/differences of adjacent rows only; no exhaustion of a short ball'}
    OUTPUT.joinpath((HERE / f'cheap_classes_{k}.json').name).write_text(json.dumps(result, indent=2) + '\n')
    print(result, flush=True)
if __name__ == '__main__':
    main(int(sys.argv[1]))
