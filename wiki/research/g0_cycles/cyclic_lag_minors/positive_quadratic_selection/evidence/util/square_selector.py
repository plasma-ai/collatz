"""Positive quadratic repair of pair-product failures.

All pair differences are normalized by their exact native parts. Selection
uses the 64 smallest distinct absolute normalized values and all unordered
triples with repetition. This is a declared finite test, not uniform coverage.
"""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd, lcm, log2
from pathlib import Path
import json
import sys
from support import OUTPUT as HERE
from exact_pairs import ROOT, labels, norm, sources, vp
from shortcut_pairs import shortcut
from mixed_pairs import controls

def normalized_pairs(w, mu, c):
    D, ns, ph = shortcut(w, mu, c)
    by_value = {}
    for i in range(len(ns)):
        for j in range(i + 1, len(ns)):
            delta = ns[i] - ns[j]
            if not delta:
                continue
            u, v = (vp(delta, 2), vp(delta, mu))
            native = 2 ** u * mu ** v
            a = abs(delta) // native
            rec = dict(phases=[i, j], odd_coordinates=[ph[i], ph[j]], u=u, v=v, normalized_numerator=a, normalization=native)
            if a not in by_value or native < by_value[a]['normalization']:
                by_value[a] = rec
    return (D, [by_value[k] for k in sorted(by_value)], ns)

def run(name, w, mu, c, limit=64):
    D, pairs, ns = normalized_pairs(w, mu, c)
    pairs = pairs[:limit]
    best = None
    wins = 0
    count = 0
    for inds in combinations_with_replacement(range(len(pairs)), 3):
        ss = sum((pairs[i]['normalized_numerator'] ** 2 for i in inds))
        r = norm(ss, D * D, mu)
        count += 1
        wins += r < 1
        if best is None or r < best[0]:
            best = (r, inds, ss)
    if best is None:
        return dict(name=name, no_pair=True)
    r, inds, ss = best
    selected = [pairs[i] for i in inds]
    L = lcm(*(p['normalization'] for p in selected))
    coeffs = [(L // p['normalization']) ** 2 for p in selected]
    P = sum((coef * (ns[p['phases'][0]] - ns[p['phases'][1]]) ** 2 for coef, p in zip(coeffs, selected)))
    if not (P == L * L * ss and P > 0):
        raise AssertionError('P == L * L * ss and P > 0')
    if not norm(P, D * D, mu) == r:
        raise AssertionError('norm(P, D * D, mu) == r')
    ordinary = all((n % D == 0 for n in ns))
    if ordinary:
        if not (r >= 1 and (not wins)):
            raise AssertionError('r >= 1 and (not wins)')
    q = abs(D) // gcd(D, ns[0])
    cleared = Fraction(q * q * P, D * D)
    if not cleared.denominator == 1:
        raise AssertionError('cleared.denominator == 1')
    if not norm(cleared.numerator, 1, mu) >= 1:
        raise AssertionError('norm(cleared.numerator, 1, mu) >= 1')
    if not norm(cleared.numerator, 1, mu) == q * q * r:
        raise AssertionError('norm(cleared.numerator, 1, mu) == q * q * r')
    out = dict(name=name, mu=mu, c=str(c), word=w, shortcut_states=len(ns), D=str(D), q=str(q), ordinary=ordinary, selected_pool=len(pairs), triples=count, strict_triples=wins, ratio=str(r), log2_ratio=log2(r.numerator) - log2(r.denominator), smallest_pair_ratios=[str(Fraction(p['normalized_numerator'], abs(D))) for p in pairs[:10]], selection=selected, clearing=str(L), integer_coefficients=list(map(str, coeffs)), coefficient_l1_bits=sum(coeffs).bit_length(), normalized_quadratic_value=str(Fraction(ss, D * D)), normalized_two_valuation=vp(ss, 2), normalized_native_valuation=vp(ss, mu), cleared_ratio_bits=(q * q * r).numerator.bit_length() - (q * q * r).denominator.bit_length())
    return out

def main():
    out = []
    for name, w, mu, c in sources():
        rec = run(name, w, mu, c)
        out.append(rec)
        print(name, 'quadratic log2', rec['log2_ratio'], 'strict', rec['strict_triples'], 'v', rec['normalized_native_valuation'], 'coefficient bits', rec['coefficient_l1_bits'], 'pairs', [p['phases'] for p in rec['selection']], flush=True)
    for name, w, mu, c in controls():
        rec = run(name, w, mu, c, limit=24)
        if not (rec.get('no_pair') or rec['ordinary']):
            raise AssertionError("rec.get('no_pair') or rec['ordinary']")
        out.append(rec)
    (HERE / 'square_selector.json').write_text(json.dumps(out, indent=2) + '\n')
    print('31 controls passed', flush=True)
if __name__ == '__main__':
    main()
