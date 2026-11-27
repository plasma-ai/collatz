"""Exact source cost of copying an old prefix, and the long-gadget repair.

The only complete endpoint check is 91, a named image of the -1 shadow.
It tests its 90 possible smaller positive ancestors; no larger graph census
is made.  Original-source and native multiplier/sign controls are included.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys
from locations import ROOT, PAID, OUT, ASSETS
BASE = OUT
from repetition_audit import affine, path
from restricted_ancestry import closure

def target_91():
    records = []
    hits = []
    for n in range(1, 91):
        x = n
        p = q = 1
        w = ''
        for t in range(10000):
            bit = x & 1
            w += str(bit)
            x = (3 * x + 1) // 2 if bit else x // 2
            p *= 3 if bit else 1
            q *= 2
            if p < q:
                break
            if x == 91:
                hits.append([n, t + 1, w])
        else:
            raise AssertionError("The named finite target's candidate did not finish")
        records.append({'source': n, 'first_dip': t + 1, 'word': w, 'last': x})
    if not [h[0] for h in hits] == [27, 31, 47, 63, 71]:
        raise AssertionError(hits)
    depths = []
    for n, t, w in hits:
        xx, cc, bb, ww = path(n, t)
        if not xx[-1] == 91:
            raise AssertionError('Exact obligation failed: xx[-1] == 91')
        depths.append(len(ww))
    return {'target': 91, 'A_exact': 6, 'D_exact': max(depths), 'max_ancestor_odd': max((w.count('1') for n, t, w in hits)), 'tested_candidates': 90, 'hits': hits, 'traces': records}

def cylinder_control(m, t, multiplier=3, sign=1):
    x = m
    xx = m + 2 ** t
    p = q = 1
    b = 0
    bits = []
    for j in range(t):
        bit = x & 1
        if not xx & 1 == bit:
            raise AssertionError('Exact obligation failed: xx & 1 == bit')
        bits.append(str(bit))
        if bit:
            x = (multiplier * x + sign) // 2
            xx = (multiplier * xx + sign) // 2
            p, b = (multiplier * p, multiplier * b + sign * q)
        else:
            x //= 2
            xx //= 2
        q *= 2
        if not p >= q:
            raise AssertionError('Exact obligation failed: p >= q')
    if not xx - x == p:
        raise AssertionError('Exact obligation failed: xx - x == p')
    if not F(p, q) * m + F(b, q) == x:
        raise AssertionError('Exact obligation failed: F(p, q) * m + F(b, q) == x')
    if not abs(F(b, p)) <= F(t, multiplier):
        raise AssertionError('Exact obligation failed: abs(F(b, p)) <= F(t, multiplier)')
    if not F(p, 1) / F(p, q) == 2 ** t:
        raise AssertionError('Exact obligation failed: F(p, 1) / F(p, q) == 2 ** t')
    return {'m': str(m), 't': t, 'multiplier': multiplier, 'sign': sign, 'parity': ''.join(bits), 'endpoint': str(x), 'copy_endpoint': str(xx), 'source_difference': str(2 ** t), 'endpoint_translation': str(p), 'carry_over_coefficient': str(F(b, p))}

def main():
    named = target_91()
    controls = []
    inputs = json.loads((PAID / 'evidence/assets/inputs.json').read_text())
    for case in inputs['finite_optima']:
        controls.append(cylinder_control(case['m'], case['peak_u']))
    controls.append(cylinder_control(-5, 24))
    controls.append(cylinder_control(1365, 12, 5, 1))
    row = json.loads((BASE / 'gadget_summary.json').read_text())['first_new'][0]
    w = ''.join(('1' if c == 'A' else '110' for c in row['AB_word']))
    p, q, b = affine(w)
    pp, qq, bb = affine(row['word'])
    if not (p == pp and qq // q == 128 and ((128 * b - bb) // p == 219)):
        raise AssertionError('Exact obligation failed: p == pp and qq // q == 128 and ((128 * b - bb) // p == 219)')
    residue = row['source'] % q
    examples = []
    for r in (4, 8, 16, 32, 64):
        mod3 = 3 ** r
        x = residue + q * ((-1 - residue) * pow(q, -1, mod3) % mod3)
        if not (x > 0 and x % q == residue and ((x + 1) % mod3 == 0)):
            raise AssertionError('Exact obligation failed: x > 0 and x % q == residue and ((x + 1) % mod3 == 0)')
        ancestor = 2 ** r * (x + 1) // mod3 - 1
        if not ancestor > 0:
            raise AssertionError('Exact obligation failed: ancestor > 0')
        ax, ac, ab, aw = path(ancestor, r)
        if not (ax[-1] == x and aw == ['1'] * r):
            raise AssertionError("Exact obligation failed: ax[-1] == x and aw == ['1'] * r")
        endpoint = path(x, len(w))[0][-1]
        y = 128 * x + 219
        if not path(y, len(row['word']))[0][-1] == endpoint:
            raise AssertionError("Exact obligation failed: path(y, len(row['word']))[0][-1] == endpoint")
        if not (y - 91) % mod3 == 0:
            raise AssertionError('Exact obligation failed: (y - 91) % mod3 == 0')
        examples.append({'r': r, 'gadget_input': str(x), 'unary_ancestor': str(ancestor), 'gadget_parent': str(y), 'endpoint': str(endpoint), 'shadow_precision': r, 'maximum_complete_catalogue_odd_budget': max(0, r - named['max_ancestor_odd'])})
        if r >= 16:
            budget = min(32, r - named['max_ancestor_odd'])
            closed = closure(y, budget)
            if not closed['ancestor_count'] == 6:
                raise AssertionError("Exact obligation failed: closed['ancestor_count'] == 6")
            examples[-1]['checked_catalogue_budget'] = budget
            examples[-1]['checked_ancestor_count'] = closed['ancestor_count']
            examples[-1]['closure_edges'] = closed['edges']
    out = {'target_91': named, 'controls': controls, 'long_gadget_shadow': examples}
    (BASE / 'copy_cost.json').write_text(json.dumps(out, indent=2) + '\n')
    print('A(91)=6; D', named['D_exact'], 'max ancestor odd', named['max_ancestor_odd'], 'by', len(named['traces']), 'complete candidate traces; max stopping time', max((r['first_dip'] for r in named['traces'])))
    print('source/sign/five controls', len(controls), 'long gadget shadow examples', len(examples))
if __name__ == '__main__':
    main()
