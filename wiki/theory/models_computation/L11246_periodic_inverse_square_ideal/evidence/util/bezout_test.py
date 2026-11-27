"""Exact Hankel Bezout identity and the full balanced-product lift price."""
import importlib.util
import itertools
import json
import math
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

ROOT = Path(__file__).resolve().parents[6]
OWNER = ROOT / 'wiki/theory/models_computation/L11244_cofinal_useful_contact_families'
spec = importlib.util.spec_from_file_location('families9', OWNER / 'evidence/util/families.py')
fam = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fam)


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def primitive(values):
    den = math.lcm(*(int(x.denominator) for x in values))
    nums = [int(x * den) for x in values]
    g = math.gcd(*nums)
    return [x // g for x in nums]


def bezout(u, v):
    n = max(len(u), len(v)) - 1
    u = u + [0] * (n + 1 - len(u))
    v = v + [0] * (n + 1 - len(v))
    out = [[0] * n for _ in range(n)]
    # (x^a y^b - x^b y^a)/(x-y), a>b.
    for a in range(n + 1):
        for b in range(a):
            z = u[a] * v[b] - u[b] * v[a]
            for t in range(a - b):
                out[a - 1 - t][b + t] += z
    return fmpq_mat(out)


def trial(e, j, retained=None):
    c, ps, zs, monos, ls, h = fam.matrices(e, j)
    n, k = j + 1, 2 * j - 1
    hi = fmpq_mat(h).inv()
    # The extra moment can be chosen arbitrarily. Choose zero so the
    # pair depends only on H, and test two more choices below.
    v = [hi[i, n - 1] for i in range(n)]
    for extra in (0, 1, -3):
        tail = fmpq_mat([[e[n + i] if i < n - 1 else extra] for i in range(n)])
        low = -(hi * tail)
        u = [low[i, 0] for i in range(n)] + [1]
        need(bezout(u, v) == hi, 'rational Bezout inverse')
        if extra == 0:
            up, vp = primitive(u), primitive(v)
    bz = bezout(up, vp)
    scale_mat = bz * h
    scale = scale_mat[0, 0]
    need(scale.denominator == 1 and scale != 0, 'integer normalization scalar')
    need(all(scale_mat[a, b] == (scale if a == b else 0)
             for a in range(n) for b in range(n)), 'full integral Bezout identity')
    hu, hv = sum(map(abs, up)), sum(map(abs, vp))
    need(sum(abs(x) for row in bz.tolist() for x in row) <= n * hu * hv,
         'Bezout coefficient bound')
    b = fmpq_mat([[sum(a * e[i + r] for i, a in enumerate(row))
                   for r in range(j)] for row in ls])
    bi = b.inv()
    pairs = list(itertools.combinations_with_replacement(range(j), 2))
    lookup = {pair: i for i, pair in enumerate(pairs)}
    rmat = [[0] * k for _ in pairs]
    for l in range(k):
        a, d = l // 2, (l + 1) // 2
        for i in range(j):
            for m in range(j):
                rmat[lookup[tuple(sorted((i, m)))]][l] += bi[a, i] * bi[d, m]
    rmat = fmpq_mat(rmat)
    t = c * rmat
    need(all(t[a, b] == (1 if a == b else 0) for a in range(k)
             for b in range(a, k)), 'unit lower triangular product jets')
    ni = t - fmpq_mat([[int(a == b) for b in range(k)] for a in range(k)])
    hnil = math.ceil(math.log2(2 * j))
    z = ni
    for _ in range(hnil - 1):
        z = z * ni
    need(not any(z), 'logarithmic nilpotence depth')
    af = rmat * t.inv()
    den = math.lcm(*(int(x.denominator) for row in af.tolist() for x in row))
    ai = fmpz_mat([[int(den * x) for x in row] for row in af.tolist()])
    need(c * ai == den * fmpz_mat([[int(a == b) for b in range(k)] for a in range(k)]),
         'full balanced right inverse')
    sc = fmpz_mat([[0] * c.ncols()] + c.tolist()[:-1])
    cost = 4 * (den + max(fam.norm(col) for m in (ai * c, ai * sc)
                          for col in m.transpose().tolist()))
    index, delta = fam.image_invariants(c)
    out = dict(J=j, word=''.join(map(str,e)), hankel_det=str(h.det()),
               u=up, v=vp, hu=hu, hv=hv, bezout_scalar=str(scale),
               index=str(index), least_scalar=str(delta),
               balanced_scalar=str(den), balanced_payer=str(cost),
               ratio_over_j2_hu_hv=float(cost / (j*j*hu*hv)),
               log2_balanced_payer=math.log2(cost))
    if retained is not None:
        _, _, _, old, _ = fam.family(retained)
        out['retained_payer'] = str(old)
        out['retained_ratio_over_j2_hu_hv'] = old / (j*j*hu*hv)
    return out


OUT = Path(__file__).resolve().parents[1] / 'output'

def main():
    OUT.mkdir(exist_ok=True)
    out = []
    for group in ['native', 'control', 'periodic']:
        cases = json.loads((OWNER / f'evidence/assets/{group}_inverses.json').read_text())
        if isinstance(cases, dict):
            cases = cases.get('cases', cases.get('fixtures', cases))
        for case in cases:
            if case['J'] > 24:
                continue
            item = trial(case['word'], case['J'], case)
            item['group'] = group
            out.append(item)
            print(json.dumps({k:v for k,v in item.items() if k not in ('u','v','word')}), flush=True)
    for word, j in [('011010',2), ('0111011110',3), ('0101111'*3,6)]:
        item = trial(list(map(int,word)), j)
        item['group'] = 'mandatory'
        out.append(item)
        print(json.dumps({k:v for k,v in item.items() if k not in ('u','v','word')}), flush=True)
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2)+'\n')


if __name__ == '__main__':
    main()
