"""Exact GE_bin normalization and the width obstruction; no infinite claim."""
from fractions import Fraction as F
from pathlib import Path
from locations import OUT
import json
P, Q = (243, 128)
dictionary = {'1101110': 287, '1110110': 251}

def literal(x):
    bits = []
    for _ in range(7):
        bits.append(str(x % 2))
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return (''.join(bits), x)
residues = {w: [] for w in dictionary}
for x in range(128):
    w, y = literal(x)
    if w in dictionary:
        residues[w].append(x)
        if not Q * y == P * x + dictionary[w]:
            raise AssertionError('Exact obligation failed: Q * y == P * x + dictionary[w]')
        if not (y + 5) % 9 == 0:
            raise AssertionError('Exact obligation failed: (y + 5) % 9 == 0')
        if literal(y)[0] in dictionary:
            if not (y + 5) % 36 == 0:
                raise AssertionError('Exact obligation failed: (y + 5) % 36 == 0')
if not residues == {'1101110': [91], '1110110': [39]}:
    raise AssertionError("Exact obligation failed: residues == {'1101110': [91], '1110110': [39]}")
v_res = {}
for v in range(1, 129):
    x = 36 * v - 5
    w, y = literal(x)
    r = P * v % Q
    if not (w in dictionary) == (r % 32 in (8, 9)):
        raise AssertionError('Exact obligation failed: (w in dictionary) == (r % 32 in (8, 9))')
    if not (w in dictionary and (y + 5) % 36 == 0) == (r in (8, 9)):
        raise AssertionError('Exact obligation failed: (w in dictionary and (y + 5) % 36 == 0) == (r in (8, 9))')
    if r in (8, 9):
        vv = (y + 5) // 36
        if not (Q * vv == P * v - r and vv > v):
            raise AssertionError('Exact obligation failed: Q * vv == P * v - r and vv > v')
        v_res[r] = v
lo, hi = (F(8, 115), F(9, 115))
width = hi - lo
if not width > F(1, P):
    raise AssertionError('Exact obligation failed: width > F(1, P)')
if not (P * lo - Q * hi < F(7) and P * hi - Q * lo > F(10)):
    raise AssertionError('Exact obligation failed: P * lo - Q * hi < F(7) and P * hi - Q * lo > F(10)')
controls = []
for r, s1 in [(7, hi), (10, lo)]:
    s0 = (r + Q * s1) / P
    if not lo <= s0 <= hi:
        raise AssertionError('Exact obligation failed: lo <= s0 <= hi')
    v = next((v for v in range(1, Q + 1) if P * v % Q == r))
    v1 = (P * v - r) // Q
    theta = F(v) - s0
    if not (F(v1) - theta * F(P, Q) == s1 and theta > 0):
        raise AssertionError('Exact obligation failed: F(v1) - theta * F(P, Q) == s1 and theta > 0')
    if not literal(36 * v - 5)[0] not in dictionary:
        raise AssertionError('Exact obligation failed: literal(36 * v - 5)[0] not in dictionary')
    controls.append({'remainder': r, 'v0': v, 'v1': v1, 's0': str(s0), 's1': str(s1), 'theta': str(theta)})
out = {'x_residues': residues, 'v_residues': v_res, 'error_interval': [str(lo), str(hi)], 'fractional_interval': [str(1 - hi), str(1 - lo)], 'width': str(width), 'Dubickas_width': str(F(1, P)), 'extra_carry_controls': controls}
print(json.dumps(out, indent=2))
(OUT / 'ge_normalization.json').write_text(json.dumps(out, indent=2) + '\n')
