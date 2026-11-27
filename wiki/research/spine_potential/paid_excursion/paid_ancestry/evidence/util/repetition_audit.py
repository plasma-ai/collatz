"""Replay retained chains and pay each repetition at its true terminal.

No endpoint census.  Bounds use exact integer divisibility and the complete
affine suffix; optional prefix-source data are printed, never reset.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from locations import ROOT, PAID, OUT, ASSETS

def step(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2

def affine(w):
    p, q, b = (1, 1, 0)
    for c in w:
        if c == '1':
            p, b = (3 * p, 3 * b + q)
        q *= 2
    return (p, q, b)

def path(m, u):
    xs, cs, bits = ([m], [F(1)], [])
    x = m
    for _ in range(u):
        bit = x & 1
        bits.append(str(bit))
        cs.append(cs[-1] * (F(3, 2) if bit else F(1, 2)))
        x = step(x)
        xs.append(x)
    if not all((c > 1 for c in cs[1:])):
        raise AssertionError('Exact obligation failed: all((c > 1 for c in cs[1:]))')
    bd = [i for i in range(u) if cs[i] < min(cs[i + 1:])] + [u]
    w = ''.join(bits)
    return (xs, cs, bd, [w[a:b] for a, b in zip(bd, bd[1:])])

def certify(m, u, count=None):
    xs, cs, bd, ws = path(m, u)
    n = len(ws)
    rep = []
    for i in range(n):
        for r in range(1, (n - i) // 2 + 1):
            v = ws[i:i + r]
            p, q, b = affine(''.join(v))
            d = p - q
            if not d > 0:
                raise AssertionError('Exact obligation failed: d > 0')
            for s in range(2, (n - i) // r + 1):
                j = i + s * r
                if ws[j - r:j] != v:
                    break
                if not (d * xs[bd[j]] + b) % p ** s == 0:
                    raise AssertionError('Exact obligation failed: (d * xs[bd[j]] + b) % p ** s == 0')
                lower = max(1, (p ** s - b + d - 1) // d)
                if not lower <= xs[bd[j]]:
                    raise AssertionError('Exact obligation failed: lower <= xs[bd[j]]')
                sp, sq, sb = affine(''.join(ws[j:]))
                terminal = F(sp * lower + sb, sq)
                weak_terminal = F(sp, sq) * F(5, 6) * 3 ** (r * (s - 1))
                if not terminal <= xs[-1]:
                    raise AssertionError('Exact obligation failed: terminal <= xs[-1]')
                rep.append({'i': i, 'r': r, 's': s, 'odd_period': sum((w.count('1') for w in v)), 'bound': terminal + 1, 'coarse': weak_terminal + 1, 'words': v, 'entry': xs[bd[i]], 'exit': xs[bd[j]]})
    best = max(rep, key=lambda a: a['bound'], default={'bound': F(1)})
    co = max((a['coarse'] for a in rep), default=F(1))
    price = F(8, 5) ** n
    word = ''.join(ws)
    offsets = [F(x) - c * m for x, c in zip(xs, cs)]
    overlap = {'source_lower': 1, 'i': None, 'j': None, 'length': 0}
    for ai, i in enumerate(bd[:-1]):
        for j in bd[ai + 1:-1]:
            k = 0
            while j + k < u and word[i + k] == word[j + k]:
                k += 1
            if not k:
                continue
            if not (xs[j] > xs[i] and cs[j] > cs[i]):
                raise AssertionError('Exact obligation failed: xs[j] > xs[i] and cs[j] > cs[i]')
            if not (xs[j] - xs[i]) % 2 ** k == 0:
                raise AssertionError('Exact obligation failed: (xs[j] - xs[i]) % 2 ** k == 0')
            lower = (2 ** k - (offsets[j] - offsets[i])) / (cs[j] - cs[i])
            lower = max(1, -(-lower.numerator // lower.denominator))
            if not lower <= m:
                raise AssertionError('Exact obligation failed: lower <= m')
            if lower > overlap['source_lower']:
                overlap = {'source_lower': lower, 'i': i, 'j': j, 'length': k}
    overlap['bound'] = cs[-1] * overlap['source_lower'] + offsets[-1] + 1
    if not overlap['bound'] <= xs[-1] + 1:
        raise AssertionError("Exact obligation failed: overlap['bound'] <= xs[-1] + 1")
    combined = max(best['bound'], overlap['bound'], F(count or 0))
    row = {'m': m, 'u': u, 'endpoint': xs[-1], 'N': n, 'words': ws, 'A': count, 'price': str(price), 'best': {k: str(v) if isinstance(v, F) else v for k, v in best.items()}, 'overlap': {k: str(v) if isinstance(v, F) else v for k, v in overlap.items()}, 'price_over_combined': str(price / combined), 'price_over_exact_repeat': str(price / best['bound']), 'price_over_coarse_repeat': str(price / co), 'full_dichotomy_ratio': str(price / max(F(count or 0), best['bound']))}
    return row

from locations import ROOT, PAID, OUT, ASSETS
TMP = OUT

def main():
    inputs = json.loads((PAID / 'evidence/assets/inputs.json').read_text())
    cases = inputs['finite_optima']
    rows = [certify(r['m'], r['peak_u']) | {'H': r['H']} for r in cases]
    for expected in json.loads((ASSETS / 'chains.json').read_text()):
        row = certify(expected['m'], expected['u'])
        if any(row[k] != expected[k] for k in ('endpoint', 'N')):
            raise AssertionError(('retained literal chain', expected))
        rows.append(row)
    if not all(F(r['price_over_combined']) <= 1 for r in rows):
        raise AssertionError('A named original fails the complete paid certificate')
    (OUT / 'repetition_audit.json').write_text(json.dumps(rows, indent=2) + '\n')
    return rows
