"""Exact author evidence; failures raise under optimized Python too."""

from pathlib import Path
import sys
REPO = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BANK = REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'assets'
sys.path.insert(0, str(REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'util'))
D = Path(__file__).resolve().parents[1] / 'assets'
O = Path(__file__).resolve().parents[1] / 'output'
O.mkdir(exist_ok=True)

from fractions import Fraction
from pathlib import Path
import json

def need(p, msg):
    if not p:
        raise AssertionError(msg)

def T(n, a=3, c=1):
    return (a * n + c) // 2 if n % 2 else n // 2

def path(n, k, a=3, c=1):
    vals = [n]
    w = ''
    for _ in range(k):
        need(vals[-1] > 1, 'ordinary halt guard')
        w += str(vals[-1] % 2)
        vals.append(T(vals[-1], a, c))
    return (w, vals)

def embed(p, q, S, A, B, words, charges):
    allmaps = []
    for w, e, r in zip(words, charges, S):
        need((p * r + e) % q == 0 and 0 <= e < q, 'ceiling charge')
        pp, cc, qq = (1, 0, 1)
        for b in w:
            if b == '1':
                pp, cc = (3 * pp, 3 * cc + qq)
            qq *= 2
        need((pp, qq) == (p, q), 'block multiplier')
        need(cc == (q - p) * B + A * e, 'affine conjugacy')
        base = A * r + B
        count = 0
        for k in range(32):
            g = r + q * k
            if g <= 0 or A * g + B <= 1:
                continue
            n = A * g + B
            ww, vals = path(n, len(w))
            gp = (p * g + e) // q
            need(ww == w and vals[-1] == A * gp + B, 'literal whole block')
            need(gp == (p * g + q - 1) // q, 'ceiling')
            count += 1
        for g in range(q):
            n = A * g + B
            need(((p * (A * g + B) + cc - q * B) % (q * A) == 0) == (g % q == r), 'reverse integral guard')
        allmaps.append({'word': w, 'charge': e, 'residue': r, 'affine_numerator': cc, 'literal_checks': count})
    return {'p': p, 'q': q, 'S': S, 'n_A': A, 'n_B': B, 'maps': allmaps}
report = {}
report['A3'] = embed(9, 8, [0, 7], 2, -5, ['110', '101'], [0, 1])
report['A11'] = embed(2187, 2048, [0, 221], 128, -17, ['11110111000', '11110110100'], [0, 1])
report['GE_bin'] = embed(243, 128, [87, 18], 36, 31, ['1101110', '1110110'], [107, 106])
for n in range(3, 1003, 2):
    w, vs = path(n, 3) if n not in (5,) else ('', [])
    if w in ('110', '101') and vs[-1] % 2:
        g = (n + 5) // 2
        need(g % 8 in (0, 7), 'A3 continuing residues')
for n in [2031, 1647]:
    need(n % 128 == 111, 'A11 entry lattice')
need([r for r in range(36) if r % 9 == 4 and r % 4 == 3] == [31], 'GE entry lattice')
for p, q in [(9, 8), (2187, 2048)]:
    need(q < p < 2 * q, 'correct Z range')
lam = Fraction(9, 7)
gp = Fraction(7, 3) * lam
need(0 <= lam - 1 < Fraction(1, 3) and gp == 3, 'local scope witness')
report['Z_scope_witness'] = {'p': 7, 'q': 3, 'lambda': str(lam), 'g': 1, 'fractional_part': str(lam - 1), 'next_g': 3, 'rounding_charge': 2, 'scope': 'two-time local counterexample only; not an infinite Z-number'}

def v2(n):
    need(n > 0, 'positive valuation')
    return (n & -n).bit_length() - 1
flip = []
for s in [-1, 1]:
    for mu in range(1, 20001, 2):
        nu = 256 * mu + s
        if nu < 98 or nu % 115 != 98:
            continue
        z = 243 * mu + s
        h = v2(z)
        if h % 7 or h < 7:
            continue
        j = h // 7 - 1
        m = 2 * mu
        start = nu
        nu = (243 * nu - 115 * s) // 128
        need(nu % 128 == -s % 128, 'first flip')
        for _ in range(j):
            need(nu % 128 == -s % 128 and nu % 115 == 98, 'same original orbit')
            nu = (243 * nu + 115 * s) // 128
        mu2 = 243 ** j * (z >> h)
        need(nu == 256 * mu2 - s, 'compressed return')
        need(mu2 > mu, 'positive return grows')
        flip.append({'mu': mu, 'sign': s, 'j': j, 'mu_next': mu2, 'nu': start, 'nu_next': nu})
report['flip_examples'] = flip
large = []
for s in [-1, 1]:
    for j in range(8):
        h = 7 * (j + 1)
        mod2 = 2 ** (h + 1)
        r2 = (2 ** h - s) * pow(243, -1, mod2) % mod2
        r115 = (98 - s) * pow(256, -1, 115) % 115
        mu = r2 + mod2 * ((r115 - r2) * pow(mod2, -1, 115) % 115)
        if mu == 0:
            mu += mod2 * 115
        need(mu % 2 == 1 and v2(243 * mu + s) == h, 'exact j CRT')
        nu = 256 * mu + s
        nu2 = (243 * nu - 115 * s) // 128
        for _ in range(j):
            nu2 = (243 * nu2 + 115 * s) // 128
        mu2 = 243 ** j * ((243 * mu + s) // 2 ** h)
        need(nu2 == 256 * mu2 - s and nu % 115 == 98 and (nu2 % 115 == 98), 'same-source return')
        large.append({'mu': mu, 'sign': s, 'j': j, 'mu_next': mu2})
report['arbitrary_return_length_samples'] = large
controls = []
for a, c, start in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
    vals = [start]
    odd = 0
    for _ in range(100):
        need(vals[-1] > 1, 'control avoids halt')
        odd += vals[-1] % 2
        vals.append(T(vals[-1], a, c))
        if vals[-1] == start:
            break
    need(vals[-1] == start and odd > 0, 'complete native control loop')
    controls.append({'a': a, 'c': c, 'start': start, 'orbit': vals, 'odd_edges': odd})
report['native_controls'] = controls
json.dump(report, open(O / 'structural.json', 'w'), indent=2)
print('PASS exact stopped-ceiling identities, ordinary guards, flip compression and native cycles')
print('flip samples', len(flip), 'large return samples', len(large))
for k in ['A3', 'A11', 'GE_bin']:
    print(k, report[k])
