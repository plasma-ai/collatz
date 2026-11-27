"""Full-carry affine transport, its native dead-branch family, and first tests.

All computations use actual parity words.  The finite stress construction
never substitutes its bounded-word closure for the full ancestry function.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys
from locations import ROOT, PAID, OUT, ASSETS
BASE = OUT
from repetition_audit import affine, path

def inverse(word, y):
    p, q, b = affine(word)
    if (q * y - b) % p:
        return None
    x = (q * y - b) // p
    if not x > 0:
        raise AssertionError('Exact obligation failed: x > 0')
    xs, cs, bd, ws = path(x, len(word))
    if not (xs[-1] == y and ws == [word]):
        raise AssertionError('Exact obligation failed: xs[-1] == y and ws == [word]')
    return x

def main():
    output = {'identities': [], 'dead_family': [], 'stress_transports': []}
    for code, v in [('ABA', '111100'), ('AABB', '111110010')]:
        w = ''.join(('1' if c == 'A' else '110' for c in code))
        p, q, b = affine(w)
        pp, qq, bb = affine(v)
        if not (p == pp and qq == 2 * q and (2 * b - bb == p)):
            raise AssertionError('Exact obligation failed: p == pp and qq == 2 * q and (2 * b - bb == p)')
        output['identities'].append({'code': code, 'word': w, 'alternative': v, 'P': p, 'Q': q, 'B': b, 'alternative_B': bb})
    for r in (1, 2, 4, 8, 16, 32, 64):
        m = 12 * 8 ** r - 5
        n = 12 * 9 ** r - 5
        xs, cs, bd, ws = path(m, 3 * r)
        if not (xs[-1] == n and ws == ['110'] * r):
            raise AssertionError("Exact obligation failed: xs[-1] == n and ws == ['110'] * r")
        xx, cc, bdd, wss = path(n, 5)
        if not wss == ['1', '110', '1']:
            raise AssertionError("Exact obligation failed: wss == ['1', '110', '1']")
        alt = 2 * n + 1
        if not (alt % 3 == 0 and inverse('111100', xx[-1]) == alt):
            raise AssertionError("Exact obligation failed: alt % 3 == 0 and inverse('111100', xx[-1]) == alt")
        output['dead_family'].append({'r': r, 'original': str(m), 'gadget_input': str(n), 'endpoint': str(xx[-1]), 'alternative_parent': str(alt), 'A_input_lower': r + 1, 'A_alternative_exact': 1})
    source = json.loads((PAID / 'evidence/assets/repetition_avoider.json').read_text())
    m = int(source['moving_source'])
    all_closures = json.loads((BASE / 'restricted_ancestry_32.json').read_text())['closures']
    paid_rows = json.loads((BASE / 'overlap_control.json').read_text())
    for u in (256, 512):
        xs, cs, bd, ws = path(m, u)
        closure = next((r for r in all_closures if r['u'] == u))
        alternatives = {}
        for n, z, v in closure['edges']:
            alternatives.setdefault(int(z), []).append((int(n), v))
        local = []
        for j in range(1, len(bd)):
            for n, v in alternatives.get(xs[bd[j]], []):
                if v == ws[j - 1]:
                    continue
                ov = v.count('1')
                oi = 0
                i = j
                while i > 0 and oi < ov:
                    i -= 1
                    oi += ws[i].count('1')
                if oi != ov:
                    continue
                w = ''.join(ws[i:j])
                p, q, b = affine(w)
                pp, qq, bb = affine(v)
                if not (p == pp and qq % q == 0):
                    raise AssertionError('Exact obligation failed: p == pp and qq % q == 0')
                a = qq // q
                c = (a * b - bb) // p
                if not ((a * b - bb) % p == 0 and n == a * xs[bd[i]] + c):
                    raise AssertionError('Exact obligation failed: (a * b - bb) % p == 0 and n == a * xs[bd[i]] + c')
                pu, qu, bu = affine(''.join(ws[:i]))
                admitted = ((a - 1) * bu + qu * c) % pu == 0
                if admitted:
                    new_original = a * m + ((a - 1) * bu + qu * c) // pu
                    uy, uc, ub, uw = path(new_original, bd[i])
                    if not (uy[-1] == n and uw == ws[:i]):
                        raise AssertionError('Exact obligation failed: uy[-1] == n and uw == ws[:i]')
                copied = 0
                y = n
                for t in range(i - 1, -1, -1):
                    parent = inverse(ws[t], y)
                    if parent is None:
                        break
                    y = parent
                    copied += 1
                if not admitted == (copied == i):
                    raise AssertionError('Exact obligation failed: admitted == (copied == i)')
                local.append({'i': i, 'j': j, 'a': a, 'c': c, 'alternative_word': v, 'available_prefix_N': i, 'copied_suffix_N': copied, 'whole_prefix_admitted': admitted})
        row = {'u': u, 'gadget_count': len(local), 'max_copied_prefix': max((r['copied_suffix_N'] for r in local), default=0), 'whole_prefix_copies': sum((r['whole_prefix_admitted'] for r in local)), 'transports': local}
        paid = next((r for r in paid_rows if r['u'] == u))
        if not (int(paid['m']) == m and int(paid['endpoint']) == xs[-1]):
            raise AssertionError("Exact obligation failed: int(paid['m']) == m and int(paid['endpoint']) == xs[-1]")
        certificate = max(F(paid['best']['bound']), F(paid['overlap']['bound']))
        if not certificate > closure['ancestor_count']:
            raise AssertionError("Exact obligation failed: certificate > closure['ancestor_count']")
        ratio = F(8, 5) ** len(ws) / max(certificate, F(closure['ancestor_count']))
        if not ratio == F(paid['price_over_combined']):
            raise AssertionError("Exact obligation failed: ratio == F(paid['price_over_combined'])")
        row['price_over_bounded_mixed'] = str(ratio)
        output['stress_transports'].append(row)
        print('stress', u, 'local gadgets', len(local), 'max copied old primitive letters', row['max_copied_prefix'], 'whole prefix copies', row['whole_prefix_copies'], flush=True)
    for d in range(1, 257):
        val = 2 ** d - 1
        actual = 0
        while val % 3 == 0:
            val //= 3
            actual += 1
        if d % 2:
            predicted = 0
        else:
            s = d // 2
            predicted = 1
            while s % 3 == 0:
                s //= 3
                predicted += 1
        if not actual == predicted:
            raise AssertionError('Exact obligation failed: actual == predicted')
    (BASE / 'transport_check.json').write_text(json.dumps(output, indent=2) + '\n')
if __name__ == '__main__':
    main()
