"""Exact first-departure certificates; no inferred bound from a depth census.

All-one cases commute with each individual exponent-one edge.  For rotations
of 1113, retain one full period before a departure and only strip older copies.
Outputs leaves and genuinely unresolved nodes, including every forced bit.
"""
from tools import Checker
_CHECKER = Checker(quiet=True)

def require(condition, message):
    if not _CHECKER.check(str(message), bool(condition)):
        raise ArithmeticError(str(message))
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
BASE = Path(__file__).resolve().parents[1] / 'output'
from vw_tree import admissible, forced_word, mod2, x_class

def v2(q):
    n, d = (q.numerator, q.denominator)
    if n == 0:
        return 100000
    return (abs(n) & -abs(n)).bit_length() - (d & -d).bit_length()

def certificate(w, m, up, limit=35):
    pw = Q(3 ** len(w), 2 ** sum(w))
    cw = Q(0)
    for e in w:
        cw = (3 * cw + 1) / 2 ** e
    phi = cw / (1 - pw)
    p = 2 ** m
    lam = (p * pw - 1) / (p - 1) if up else (p - pw) / (p - 1)
    v = v2(lam)
    if all((e == 1 for e in w)):
        keep = max(0, -v)
        require(len(w) >= keep, 'len(w) >= keep')
        seeds = [(1,) * keep + (3,)]
        period = (1,)
    else:
        period = tuple(w)
        twice = period * 2
        seeds = [twice[:j] + (4 - twice[j],) for j in range(len(w), 2 * len(w))]
    stack = [(s, len(s) - 1, sum(s[:-1])) for s in seeds if admissible(s)]
    leaves, opens = ([], [])
    while stack:
        u, before, pref_exp = stack.pop()
        x, bits = x_class(u)
        precision = bits + v
        if precision > 0:
            yq = lam * (x - phi) + phi
            require(yq.denominator % 2 == 1, 'yq.denominator % 2 == 1')
            y = mod2(yq, precision)
            letters, status, need = forced_word(y, precision)
            if status == 'bad':
                require(need <= precision, 'need <= precision')
                leaves.append(dict(u=list(u), y=list(letters), need=need, sigma=need - 1 - pref_exp))
                continue
        if len(u) >= limit:
            opens.append(list(u))
            continue
        for e in (1, 3):
            if admissible(u + (e,)):
                stack.append((u + (e,), before, pref_exp))
    return dict(w=list(w), m=m, lam=str(lam), phi=str(phi), v=v, max_sigma=max((d['sigma'] for d in leaves), default=None), max_length=max((len(d['u']) for d in leaves), default=0), leaves=leaves, open=opens)

def main():
    cases = [((1,), 1, True), ((1, 1), 1, True), ((1, 1), 2, True), ((1, 1, 1), 1, True), ((1, 1, 1, 1), 2, True), ((1, 1, 1, 1), 3, True)]
    cases += [(w, 1, True) for w in [(1, 1, 1, 3), (1, 1, 3, 1), (1, 3, 1, 1), (3, 1, 1, 1)]]
    result = []
    for w, m, up in cases:
        row = certificate(w, m, up)
        result.append(row)
        print(json.dumps({k: len(v) if k in ('leaves', 'open') else v for k, v in row.items()}), flush=True)
    (BASE / 'relative_cert.json').write_text(json.dumps(result, indent=2))
if __name__ == '__main__':
    main()
