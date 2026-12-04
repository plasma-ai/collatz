"""Complete K1 first test: lower word has zero/one 3, exit word is 3.

The compact-set separation bounds all loop lengths; for every remaining length
the complete affine-map decoder checks the unique possible initial word.
Actual AMP and complete-source heights remain additional conditions if a K1
hit is found. This script makes no actual-source existence claim.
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
from k1_search import adm0
from r2_finite_bound import affine
from r2_gap_prune import separation

def strip3(n):
    while n % 3 == 0:
        n //= 3
    return n

def decode(A, E, z):
    n = z * 2 ** E
    if n.denominator != 1 or n <= 0:
        return None
    n = int(n)
    out = []
    for r in range(A, 1, -1):
        delta = n - 3 ** (r - 1)
        if delta <= 0:
            return None
        e = (delta & -delta).bit_length() - 1
        if e not in (1, 3):
            return None
        out.append(e)
        n = delta // 2 ** e
        E -= e
    if n != 1 or E not in (1, 3):
        return None
    out.append(E)
    return out

def main():
    p = 2 ** 18
    D = p - 1
    hits = []
    families = lengths = ternary_possible = 0
    maxL = 0
    rows = []
    for kw, ns in ((0, (30, 31, 32)), (1, (33, 34, 35))):
        for n in ns:
            for q in (8, 10, 12, 14, 16):
                k = (22 - q) // 2 - kw
                M = (p * Q(3 ** n, 2 ** (n + 2 * kw)) - 1) / D
                U = Q(3, 2) ** (1 + q - n) / 4 ** k
                rt = Q(9, 32) / (M * U)
                delta, nodes, mp = separation(rt, k)
                for pos in range(n) if kw else (-1,):
                    w = [1] * n
                    if pos >= 0:
                        w[pos] = 3
                    pw, cw = affine(w)
                    H = Q(3, 4) - Q(p, D) * (cw - pw + 1)
                    eps = H / (M * U)
                    Lcut = 0
                    error = abs(eps)
                    while error >= delta:
                        Lcut += 1
                        error *= Q(2, 3)
                    families += 1
                    maxL = max(maxL, Lcut)
                    for L in range(7, Lcut):
                        A = L + 1 + q - n
                        if A < 4 * (k - 1) + 1:
                            continue
                        lengths += 1
                        R = rt + eps * Q(2, 3) ** L
                        if strip3(R.denominator) != 1:
                            continue
                        ternary_possible += 1
                        zA = Q(3, 2) ** A / 4 ** k * R - 1
                        u = decode(A, A + 2 * k, zA)
                        if u is None or not adm0(u + w):
                            continue
                        require(u.count(3) == k, 'u.count(3) == k')
                        target = (Q(3, 4) * Q(3, 2) ** L - 1) * Q(3, 8) + Q(1, 8)
                        zB = pw * zA + cw
                        require((p * zB - zA) / D == target, '(p * zB - zA) / D == target')
                        hits.append(dict(n=n, pos=pos, q=q, k=k, L=L, initial=u, lower=w, B0=str(target)))
                rows.append(dict(kw=kw, n=n, q=q, k=k, nodes=nodes, maxpos=mp))
    result = dict(families=families, finite_lengths=lengths, ternary_possible=ternary_possible, max_Lcut=maxL, hits=hits, scope='AB has at most one 3; g=1^L 3 with L>=7', separation=rows)
    (BASE / 'r2_one_defect.json').write_text(json.dumps(result, indent=2))
    print(json.dumps({k: v for k, v in result.items() if k != 'separation'}))
if __name__ == '__main__':
    main()
