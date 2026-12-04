"""Exact conductor seam characters, joint contents, and fixed-term repairs.

Checks complete small ordinary cells, five pinned coprime cycles, two rational
unit controls, and native-map scope. All arithmetic is exact. Used by the
owning evidence/main.py; generated JSON is disposable, not an input.
"""

from fractions import Fraction as F
from functools import reduce
from math import gcd
from pathlib import Path
import json

from .splices import ex, need, OUT

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
BASE = ROOT / "wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts"


def prod(values):
    out = F(1)
    for value in values:
        out *= value
    return out


def pfree(z, modulus):
    """Remove all primes of modulus from a nonzero rational, without factoring."""
    z = F(z)
    need(z != 0, "nonzero p-free input")
    n, q = z.numerator, z.denominator
    while (g := gcd(n, modulus)) > 1:
        n //= g
    while (g := gcd(q, modulus)) > 1:
        q //= g
    return F(n, q)


def residue(z, modulus):
    z = F(z)
    return z.numerator * pow(z.denominator, -1, modulus) % modulus


def seam_row(vals, word, d, label, m=3):
    n, K = len(word), sum(word)
    need(n % 2 == K % 2 == 0, "even-even totals")
    t, a = n // 2, K // 2
    A, T = m**t, 2**a
    D, M = T - A, T + A
    need(D > 1, "positive nontrivial conductor")
    if m == 3 and a >= 2:
        need((-1)**((D-1)//2) == (-1)**(t+1), "D image of quadratic sign")
        need((-1)**((M-1)//2) == (-1)**t, "M image of quadratic sign")
    xs = list(map(F, vals))
    need(all(m * xs[i] + d == 2**word[i] * xs[(i + 1) % n]
             for i in range(n)), "exact ordinary/rational full cycle")
    hs = [sum((word + word)[i:i+t]) - a for i in range(n)]
    ell = [max(-h, 0) for h in hs]
    rr = [max(h, 0) for h in hs]
    U = [2**ell[i] * xs[i] - 2**rr[i] * xs[(i+t) % n] for i in range(n)]
    S = [2**ell[i] * xs[i] + 2**rr[i] * xs[(i+t) % n] for i in range(n)]
    need(all(U), "primitive tested sources have nonzero seams")
    need(all(U[(i+t) % n] == -U[i] for i in range(n)), "actual antiperiodic seam")
    b = [2**ell[i] - 2**rr[i] for i in range(n)]
    bplus = [2**ell[i] + 2**rr[i] for i in range(n)]
    alpha = [word[i] + ell[i] - ell[(i+1) % n] for i in range(n)]
    need(all(v >= 1 for v in alpha), "positive normalized letters")
    need(sum(alpha[:t]) == a, "periodic normalized clock")
    for i in range(n):
        need(2**alpha[i] * U[(i+1) % n] == m*U[i] + d*b[i], "affine seam recurrence")
        need(2**alpha[i] * S[(i+1) % n] == m*S[i] + d*bplus[i], "periodic sum recurrence")
    ratios = [U[(i+1) % n] / U[i] for i in range(n)]
    need(prod(ratios) == 1, "full rational product")
    need(all(prod((ratios + ratios)[i:i+t]) == -1 for i in range(n)), "half rational products")
    ordinary = all(x.denominator == 1 for x in xs)
    integral_U = all(u.denominator == 1 for u in U)
    if ordinary:
        need(all(int(u) % 2 == (h != 0) for u, h in zip(U, hs)), "seam parity by height")
    content = None
    if integral_U:
        g = reduce(gcd, (abs(int(u)) for u in U))
        B = reduce(gcd, (abs(v) for v in b))
        need((F(d)*B/F(g)).denominator == 1, "content divides forcing times height content")
        content = dict(U=g, b=B, gcd_heights=reduce(gcd, map(abs, hs)),
                       gcd_S=reduce(gcd, (abs(int(s)) for s in S)) if all(s.denominator == 1 for s in S) else None)
        if ordinary and F(d).denominator == 1 and d > 0 and gcd(int(xs[0]),int(d)) == 1:
            gs = content['gcd_S']
            plus = reduce(gcd,bplus)
            dD,dM = gcd(int(d),D),gcd(int(d),M)
            need(dD*dM == d, "coprime forcing divides the full conductor")
            need(g % dD == gs % dM == 0, "missing D/M factors enter opposite seam contents")
            need(B % (g//dD) == plus % (gs//dM) == 0, "residual contents divide height contents")
            need(gcd(g,gs) == 1, "joint seam contents are coprime")
            content.update(bplus=plus,dD=dD,dM=dM,residual_U=g//dD,residual_S=gs//dM)
    mods = {}
    for name, C in [("D", D), ("M", M), ("DM", D*M)]:
        unit = [gcd(u.numerator, C) == gcd(u.denominator, C) == 1 for u in U]
        raw_ratios = [residue(r, C) if gcd(r.denominator, C) == 1 else None for r in ratios]
        ratio_unit = [gcd(r.numerator,C) == gcd(r.denominator,C) == 1 for r in ratios]
        reduced_half = None
        if all(ratio_unit):
            reduced_half = prod(raw_ratios[:t]).numerator % C
            need(reduced_half == C-1, "rationally cancelled conductor product")
        # A reduced ratio can exist while a vertex is not a unit. The original
        # proposed group-valued cocycle requires every vertex to be a unit.
        raw_half = None
        if all(unit):
            raw_half = prod(raw_ratios[:t]).numerator % C
            need(raw_half == C-1, "raw conductor half product")
        free = [pfree(u, C) for u in U]
        removed = [u/v for u, v in zip(U, free)]
        free_ratios = [residue(free[(i+1) % n] / free[i], C) for i in range(n)]
        need(all(prod((free_ratios + free_ratios)[i:i+t]).numerator % C == C-1 for i in range(n)),
             "valuation-stripped conductor half products")
        need(all(prod((removed[(j+1) % n] / removed[j]) for j in [(i+k) % n for k in range(t)]) == 1
                 for i in range(n)), "removed valuation parts telescope to one")
        mods[name] = dict(modulus=C, vertex_unit=unit, raw_ratios=raw_ratios,
                          raw_half=raw_half, rational_ratio_unit=ratio_unit,
                          rationally_cancelled_half=reduced_half,
                          pfree_ratios=free_ratios, pfree_half=C-1)
    # Rational regularization tests values, pair cancellation and its z=0 value.
    z = 2*max(abs(u) for u in U) + 1
    regular = []
    for i in range(n):
        R = prod((z + U[(i+k+1) % n]) / (z + U[(i+k) % n]) for k in range(t))
        need(R == (z-U[i])/(z+U[i]), "regularized half telescoping")
        partner = (z+U[i])/(z-U[i])
        need(R + partner == 2*(z*z+U[i]*U[i])/(z*z-U[i]*U[i]), "regularized swap pair")
        regular.append(R)
    need(sum(2/u for u in U) == 0, "regularizer derivative cancels on roots")
    return dict(label=label,m=m,d=str(d),t=t,a=a,D=D,M=M,word=word,
                values=list(map(str,xs)),ordinary=ordinary,integral_U=integral_U,
                integral_S=all(s.denominator == 1 for s in S),heights=hs,
                nonconstant_abs_height=len(set(map(abs,hs)))>1,
                U=list(map(str,U)),S=list(map(str,S)),b=b,alpha=alpha,
                content=content,moduli=mods,regularizer_z=str(z),
                regularizer_sum=str(sum(regular)),regularizer_at_zero=-n,
                sign_change_half=sum(U[i]*U[i+1]<0 for i in range(t)))


def cell(t, a, d):
    bound, cycles = ex.fixed_cell(2*t, 2*a, d)
    half_bound, half = ex.fixed_cell(t, a, d)
    rows = []
    for xs, w in cycles:
        need(len(w) == 2*t, "complete test cells have primitive full words")
        rows.append(seam_row(xs,w,d,f"{t},{a},{d}:{xs[0]}"))
    return dict(t=t,a=a,d=d,bound=bound,half_bound=half_bound,
                rooted_full=sum(len(w) for xs,w in cycles),
                rooted_half=sum(len(w) for xs,w in half),
                nonconstant_roots=sum(2*t for row in rows if row['nonconstant_abs_height']),
                rows=rows)


def native_control(m, d, x, n, K):
    w, xs, y = [], [], x
    for _ in range(n):
        xs.append(y)
        y = m*y+d
        k = (y & -y).bit_length()-1
        w.append(k)
        y >>= k
    need(y == x and sum(w) == K and len(set(xs)) == n, "native primitive control")
    # Doubling gets even-even totals but forces every seam to be zero.
    ww, xx = w+w, xs+xs
    need(all(sum((ww+ww)[i:i+n]) == K and xx[i] == xx[i+n] for i in range(n)),
         "doubled native controls have repeated word and zero seams")
    return dict(m=m,d=d,values=xs,word=w,primitive_totals=[n,K],
                primitive_even_even=n%2 == K%2 == 0,doubled_seams="all zero")


def main():
    fixtures=json.loads((BASE/'inverse_digits/evidence/assets/inputs.json').read_text())
    out={'cells':[cell(*c) for c in [(3,5,1),(3,5,59),(4,7,1),(4,7,11)]],
         'coprime_controls':[], 'rational_unit_controls':[], 'native_controls':[]}
    need([r['rooted_full'] for r in out['cells']] == [0,36,0,8], "required complete full cells")
    need(all(r['rooted_half'] == 0 for r in out['cells']), "required empty half cells")
    for d,t,a,x,*_ in fixtures['controls']:
        xs,w=ex.path(x,2*t,d)
        need(xs[-1] == x and sum(w) == 2*a and gcd(x,d)==1, "pinned coprime source")
        _,half=ex.fixed_cell(t,a,d)
        need(not half, "complete coprime control half cell empty")
        row=seam_row(xs[:-1],w,d,f"coprime d={d}")
        row['half_targets']=0
        out['coprime_controls'].append(row)
    rational=json.loads((BASE/'canonical_phase/evidence/assets/inputs.json').read_text())['words']
    for name in ['W1016','W2337']:
        w=rational[name]
        delta=2**sum(w)-3**len(w)
        xs=[F(ex.rho(w[i:]+w[:i]),delta) for i in range(len(w))]
        row=seam_row(xs,w,1,name)
        need(row['integral_U'] and not row['integral_S'] and not row['ordinary'], "exact rational control scope")
        out['rational_unit_controls'].append(row)
    for row in fixtures['native']:
        out['native_controls'].append(native_control(*row))
    # An actual fixed word tests the extension at the singular seam. It is the
    # standard unit cycle, at a=2t, outside the commissioned strict-slope class.
    fixed_word=[2,2,2,2]
    fixed_values=[1,1,1,1]
    need(all(3*fixed_values[i]+1 == 2**fixed_word[i]*fixed_values[(i+1)%4]
             for i in range(4)), "actual fixed-word fixture")
    fixed_seams=[fixed_values[i]-fixed_values[(i+2)%4] for i in range(4)]
    need(all(u == 0 for u in fixed_seams), "fixed-word zero seams")
    need(prod(F(7+fixed_seams[i+1],7+fixed_seams[i]) for i in range(2)) == 1,
         "regularizer fixed contribution")
    out['regularizer_fixed_fixture']=dict(word=fixed_word,values=fixed_values,
        t=2,a=4,primitive_period=1,half_regularized_weight=1,scope='outside strict slope')
    need([r['nonconstant_roots'] for r in out['cells']] == [0,30,0,8],
         "exact nonconstant-height source domains")
    for cell_row in out['cells']:
        for row in cell_row['rows']:
            need(all(all(row['moduli'][C]['vertex_unit']) for C in ['D','M']),
                 "all small-cell seam vertices are conductor units")
    expected_contents = [(133,3,59,3,5),(149,1,59,1,1),(181,3,59,3,1),
                         (185,1,59,1,1),(217,1,59,1,1),(221,1,59,1,1)]
    observed_contents = [(int(r['values'][0]),r['content']['U'],r['content']['gcd_S'],
                          r['content']['b'],r['content']['bplus']) for r in out['cells'][1]['rows']]
    need(observed_contents == expected_contents, "complete forcing-59 content table")
    for row in out['coprime_controls']:
        d = int(row['d'])
        expected = (191,1) if d == 191 else (1,d)
        need((row['content']['U'],row['content']['gcd_S']) == expected
             and row['content']['b'] == row['content']['bplus'] == 1,
             "pinned coprime content table")
    for row, counts in zip(out['rational_unit_controls'],[(20,16,16),(38,42,34)],strict=True):
        need(tuple(sum(row['moduli'][C]['vertex_unit']) for C in ['D','M','DM']) == counts,
             "rational control conductor-unit counts")
    r59 = next(r for r in out['cells'][1]['rows'] if r['values'][0] == '149')
    r11 = out['cells'][3]['rows'][0]
    need(r59['moduli']['D']['raw_ratios'][:3] == [3,2,4]
         and r59['moduli']['M']['raw_ratios'][:3] == [45,31,45], "forcing-59 ratio fixture")
    need(r11['moduli']['D']['raw_ratios'][:4] == [31,7,14,36]
         and r11['moduli']['M']['raw_ratios'][:4] == [139,7,120,53], "forcing-11 ratio fixture")
    need((r11['content']['U'],r11['content']['gcd_S'],r11['content']['b'],r11['content']['bplus'])
         == (1,11,1,1), "forcing-11 content fixture")
    (OUT/'seams.json').write_text(json.dumps(out,indent=2)+'\n')
    for c in out['cells']:
        print('CELL',c['t'],c['a'],c['d'],'full',c['rooted_full'],'half',c['rooted_half'],
              'nonconstant',c['nonconstant_roots'])
    for r in [z for c in out['cells'] for z in c['rows']]+out['coprime_controls']+out['rational_unit_controls']:
        print('ROW',r['label'],'U',r['U'],'content',r['content'])
        print('MODS',[(name,sum(v['vertex_unit']),len(v['vertex_unit']),v['raw_half'],v['pfree_half'])
                      for name,v in r['moduli'].items()])
    print('PASS: complete cells, exact rational seam products, valuation/content repair, regularization, native scope')
