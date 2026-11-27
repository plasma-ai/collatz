"""Reconstruct the same complete originals and the full window kernels."""
from pathlib import Path
from math import gcd
import json

from flint import fmpz_mat
import balanced
from codewords import codes
from common import need

ROOT = Path(__file__).resolve().parents[1] / 'assets'
A, B, d = 3**40, 2**63, 3**19
M = A-B
c0 = 8*d+2**33


def read(name):
    return json.loads((ROOT / (name+'.json')).read_text())


def vp2(x):
    return (abs(x) & -abs(x)).bit_length()-1 if x else None


def original(bits, saved):
    actual = balanced.source_test(bits, replay=True)
    need(actual == saved, 'unchanged original, companion and source height reconstructed')
    reserves = [9]+[r for e in bits for r in ((9, 10) if e else (10, 9))]+[9]
    src = balanced.m.make_source(reserves, ['A']*(len(reserves)-1))
    zs = [8**r*(t//3) for r, t in zip(reserves[1:], src['ts'][1:])]
    need(all(z % 2**27 == 0 for z in zs[::2]), 'integral actual sections')
    ys = [z//2**27 for z in zs[::2]]
    values = [M*y+c0 for y in ys]
    need(all(B*values[i+1] == A*values[i]+M*d*e for i,e in enumerate(bits)),
         'unchanged source affine recurrence')
    need(values[0]+d < 7*M*src['R'], 'complete original height bound')
    return values


native = read('controls')['native']
affine = read('affine')
words = codes(640)
for item in read('actual_sources'):
    name = item['code']
    bits = words[name][:item['L']]
    values = original(bits, item['source'])
    R = int(item['source']['R'])
    w, D, coeffs = item['w'], item['D'], item['coefficients']
    need(all(bits[D+j] == sum(c*bits[i+j] for i,c in enumerate(coeffs))
             for j in range(w)), 'monic actual target relation')
    Z = values[D]-sum(c*values[i] for i,c in enumerate(coeffs))
    need(str(values[0]) == item['Y0'] and str(values[D]) == item['Y_D']
         and str(Z) == item['Z'], 'literal monic source form')
    need(0 < Z and Z % B**w == 0 and vp2(Z) == item['Z_valuation'],
         'literal monic divisibility and positivity')
    need(Z*B**D < 2*A**D*(values[0]+d), 'monic source upper bound')
    need(item['atom_numerator'] == 4 and int(item['atom_denominator']) == R*R,
         'monic original atom retained')
    for row in (next(x for x in native if x['code'] == name),
                next(x for x in affine['native'] if x['code'] == name)):
        need(row['source'] == item['source'] and row['atom_numerator'] == 4
             and int(row['atom_denominator']) == R*R, 'detectors use the same original atom')
        cert = row['certificate']
        if cert is None:
            continue
        cc = cert.get('coefficients', cert.get('selected'))
        zz = sum(c*values[i] for i,c in enumerate(cc))
        need(str(zz) == row['Z'], 'detector evaluated on the same literal sections')
        H = sum(map(abs,cc))
        degree = max(i for i,c in enumerate(cc) if c)
        s = cert.get('s', 0)
        need(B**(16+degree)*2**s <= H*A**degree*(values[0]+d),
             'full original source margin remains nonpositive')

periodic = read('periodic_source')
word = read('large_index')[1]['word']
bits = (word*((periodic['L']+len(word)-1)//len(word)))[:periodic['L']]
values = original(bits, periodic['source'])
p, precision = periodic['period'], periodic['precision']
Z = values[p]-values[0]
need(str(Z) == periodic['Z'] and str(values[0]) == periodic['Y0'], 'periodic actual source')
need(Z > 0 and vp2(Z) == periodic['actual_v2'] >= periodic['required_v2'] == 63*precision,
     'positive periodic source divisibility')
need(B**(precision+p) <= A**p*(values[0]+d), 'periodic margin retains the source height')


def kernel(prefix, w, N):
    V = fmpz_mat([prefix[i:i+w] for i in range(N)])
    H, U = V.hnf(transform=True)
    need(U*V == H and abs(int(U.det())) == 1, 'unimodular full-kernel certificate')
    rows = [[int(U[i,j]) for j in range(N)] for i in range(N)
            if all(H[i,j] == 0 for j in range(w))]
    need(len(rows) == N-V.rank(), 'full integral kernel dimension')
    return rows


for row in read('boundary').values():
    w, N = row['w'], row['N']
    rows = kernel(row['prefix'], w, N)
    content = gcd(*(sum(c*row['prefix'][i+w] for i,c in enumerate(v)) for v in rows))
    need(content == row['content'], 'exact boundary ideal content')
for row in affine['panels'].values():
    rows = kernel(row['prefix'], row['w'], row['N'])
    need(gcd(*(sum(v) for v in rows)) == row['charge_content'], 'exact coefficient-sum ideal')

for row in read('native_constant_control'):
    y = int(row['y0'])
    values = [M*y+c0]
    inverse = pow(d, -1, B)
    for bit in row['prefix']:
        need(bit == (-(A*y+c0)*inverse) % B, 'same-constant enlarged-alphabet digit')
        y = (A*y+c0+d*bit)//B
        need(y > 0, 'same-constant control positive integer')
        values.append(M*y+c0)
    need(str(values[0]) == row['Y0'] and int(row['source_cap']) == values[0]+d*(B-1),
         'same-constant control pays its full alphabet height')
    cert = row['affine']
    need(sum(c*values[i] for i,c in enumerate(cert['coefficients'])) == int(cert['Z']),
         'same-constant affine control is a literal integer form')

print('Complete originals, persistent atoms, full kernels and same-constant paths reconstructed.')
