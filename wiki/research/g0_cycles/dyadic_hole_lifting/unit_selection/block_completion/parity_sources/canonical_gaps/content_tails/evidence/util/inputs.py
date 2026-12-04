"""Literal corpus inputs and validation of every retained finite gap recipe.

Recipes name vectors and branches, not success certificates. Their actual
canonical membership, nonzero values, branches and close gaps are replayed.
"""
from pathlib import Path
import json
import sys

import gmpy2 as g

HOME = Path(__file__).resolve().parents[1]
OUTPUT = HOME / 'output'
OUTPUT.mkdir(exist_ok=True)
GAPS = HOME.parent.parent
PS = GAPS.parent
sys.path.insert(0, str(GAPS / 'evidence/util'))
from sunit_expansion import src, unit, analyze, extend_back, certify_minimum  # noqa: E402,F401
from forms import canonical, val, strip  # noqa: E402

INPUTS = json.loads((HOME / 'assets/recipes.json').read_text())


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def has_records(K, seed):
    return any(row['K'] == K and row['input'] == seed for row in INPUTS)


def records(s, seed):
    matching = [row for row in INPUTS if row['K'] == s['K'] and row['input'] == seed]
    need(len(matching) == 1 and matching[0]['E'] == s['E'], 'unique literal source recipe input')
    n, D = s['n'], s['D']
    A, P, C = [0], [g.mpq(1)], [g.mpq(0)]
    for a in s['w'][:60]:
        A.append(A[-1] + a)
        P.append(3*P[-1]/(1 << a))
        C.append((3*C[-1]+1)/(1 << a))
    result = []
    seen = set()
    for recipe in matching[0]['recipes']:
        row = dict(recipe)
        forms, scales, stripped = [], [], []
        for which, branch in zip(['first', 'second'], row['branches'], strict=True):
            items = row[which]
            cs = dict(items)
            need(len(cs) == len(items) and len(cs) in [2, 3], 'active canonical support size')
            need(all(type(t) is int and 0 <= t < 60 and type(c) is int and c != 0
                     for t, c in items), 'literal integer vector recipe')
            labels = sorted(cs)
            if len(labels) == 2:
                need(s['h'][labels[0]] == s['h'][labels[1]], 'primitive canonical pair has equal heights')
                labels.append(next(t for t in range(60) if t not in cs and s['h'][t] != s['h'][labels[0]]))
            original = {t: int(c) for t, c in canonical(s, labels).items() if c}
            need(cs == original or cs == {t: -c for t, c in original.items()}, 'actual original canonical membership')
            z = sum((c*n[t] for t, c in cs.items()), g.mpz(0))
            need(z != 0 and [val(z, 2), val(z, 3)] == branch, 'actual nonzero value and prime branch')
            forms.append(cs)
            scales.append((1 if z > 0 else -1)*unit(-branch[0], -branch[1]))
            stripped.append(strip(z))
        key = tuple(tuple(sorted(cs.items())) for cs in forms)
        need(key not in seen, 'no duplicate ordered input recipe')
        seen.add(key)
        gap = stripped[1]-stripped[0]
        need(0 < gap < 2*D, 'distinct close norms recomputed from the literal word')
        R = sum((scales[1]*forms[1].get(t, 0)-scales[0]*forms[0].get(t, 0))*P[t]
                for t in set(forms[0]) | set(forms[1]))
        offset = sum((scales[1]*forms[1].get(t, 0)-scales[0]*forms[0].get(t, 0))*C[t]
                     for t in set(forms[0]) | set(forms[1]))
        need(R*n[0]+offset*D == gap and R != 0, 'whole nonalias affine gap')
        ref = min(set(forms[0]) | set(forms[1]))
        row.update(Rr=str(R/P[ref]), Cr=str(offset-R*C[ref]/P[ref]), gap=float(g.mpq(gap, D)))
        result.append(row)
    return dict(examples=result)
