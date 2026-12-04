"""Exact first tests for mixed gaps, surviving units, and full block response.

All products go to ignored output. No finite scan is interpreted as an asymptotic theorem.
"""
import json
import math
import sys
import time
from itertools import combinations
from functools import cache
from pathlib import Path

import gmpy2 as g
from gmpy2 import mpq, mpz

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
OUTPUT = Path(__file__).resolve().parents[1] / "output"
OUTPUT.mkdir(exist_ok=True)
ASSETS = ROOT / "wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/evidence/assets"


def need(ok, text):
    if not ok:
        raise ArithmeticError(text)


def lg(z):
    return None if not z else float(g.log2(abs(z)))


def unit(a, b):
    return mpq(mpz(1) << max(a, 0), mpz(1) << max(-a, 0)) * mpq(mpz(3)**max(b, 0), mpz(3)**max(-b, 0))


def val(z, p):
    return int(g.remove(abs(z), p)[1])


def strip(z):
    return g.remove(g.remove(abs(z), 2)[0], 3)[0]


def build(w):
    K, E = len(w), sum(w)
    D = (mpz(1) << E) - mpz(3)**K
    S, a = mpz(0), 0
    for x in w:
        S = 3*S + (mpz(1) << a)
        a += x
    n = [S]
    for x in w:
        need((3*n[-1]+D) % (1 << x) == 0, "integral literal numerator")
        n.append((3*n[-1]+D) >> x)
    need(n.pop() == S, "literal closure")
    h = []
    for z in n:
        b = int(z.bit_length()-D.bit_length())
        if (z < D << b) if b >= 0 else (z << -b < D):
            b -= 1
        h.append(b)
    return D, n, h


def triangle(n, h, labs):
    H = max(h[t] for t in labs)
    labs = sorted(labs, key=lambda t: (n[t] << (H-h[t]), t))
    a = [H-h[t] for t in labs]
    ww = [1 << x for x in a]
    c = [ww[1]-ww[2], ww[2]-ww[0], ww[0]-ww[1]]
    if not any(c):
        c = [1, -2, 1]
        pcs, d, gg = [[(1, 0)], [(-1, 1)], [(1, 0)]], 0, 1
    else:
        gg = math.gcd(*c)
        d = math.gcd(*a)
        need(gg == (1 << d)-1, "canonical divisor")
        pcs = [[(1, a[(i+1)%3]), (-1, a[(i+2)%3])] if c[i] else [] for i in range(3)]
        c = [x//gg for x in c]
    if sum(bool(x) for x in c) == 2:
        pcs, d, gg = [[(x, 0)] if x else [] for x in c], 0, 1
    return tuple(sorted((t, cc) for t, cc in zip(labs, c) if cc)), (labs, pcs, d, gg)


def subsets(values):
    out = [(mpz(0), 0)]
    for i, v in enumerate(values):
        out += [(x+v, m|(1 << i)) for x, m in out]
    return out


def zero_group(values):
    k = len(values)//2
    left = {}
    for v, m in subsets(values[:k]):
        if v not in left or (m and (not left[v] or m.bit_count() < left[v].bit_count())):
            left[v] = m
    best = None
    for v, m in subsets(values[k:]):
        if -v in left:
            mask = left[-v] | (m << k)
            if mask and (best is None or mask.bit_count() < best.bit_count()):
                best = mask
    return None if best is None else [i for i in range(len(values)) if best >> i & 1]


def analyze(w, D, n, hs, A, mc, pair):
    (z1s, v1, z1, tri1), (z2s, v2, z2, tri2) = pair
    x = lambda t: mpq(n[t], D)
    @cache
    def P(t):
        return unit(-A[t], t)
    rho = unit(-sum(w), len(w))
    branches = [(val(z, 2), val(z, 3)) for z in (z1, z2)]
    us = [(1 if z > 0 else -1)*unit(-s, -t) for z, (s, t) in zip((z1, z2), branches)]
    wt = {}
    for sg, u, v in zip((1, -1), us, (v1, v2)):
        for t, c in v:
            wt[t] = wt.get(t, mpq(0)) + sg*u*c
    wt = {t:c for t,c in wt.items() if c}
    support = sorted(wt)
    Z = mpq(z1s-z2s, D)
    R = sum((c*P(t) for t,c in wt.items()), mpq(0))
    C = Z-R*x(0)
    need(sum((c*x(t) for t,c in wt.items()), mpq(0)) == Z, "actual norm gap")
    terms = []
    G = tri1[3]*tri2[3]
    for i,(sg, z, tri) in enumerate(zip((1,-1), (z1,z2), (tri1,tri2))):
        labs, pcs, dd, gg = tri
        other = (tri2,tri1)[i]
        mul = [(1,0)] if other[3] == 1 else [(1,other[2]),(-1,0)]
        s,t = branches[i]
        for lab, pp in zip(labs,pcs):
            for sign,e in pp:
                for sign2,e2 in mul:
                    terms.append((sg*(1 if z > 0 else -1)*sign*sign2,e+e2-s-A[lab],lab-t,lab,i))
    values = [sg*unit(a,b) for sg,a,b,_,_ in terms]
    need(sum(values,mpq(0)) == G*R, "pure unit expansion")
    factor = unit(min(t[1] for t in terms),min(t[2] for t in terms))
    integers = [(v/factor).numerator for v in values]
    need(all((v/factor).denominator == 1 for v in values), "integer expansion")
    keep = list(range(len(terms)))
    deleted = []
    while True:
        zz = zero_group([integers[j] for j in keep])
        if zz is None:
            break
        jj = [keep[j] for j in zz]
        const = sum((values[j]*(x(terms[j][3])/P(terms[j][3])-x(0)) for j in jj),mpq(0))/G
        deleted.append(dict(indices=jj,constant=str(const)))
        drop = set(jj)
        keep = [j for j in keep if j not in drop]
    need(sum((values[j] for j in keep),mpq(0)) == G*R,"zero deletion preserves R")
    theta = max((abs(values[j]) for j in keep),default=mpq(0))/max(abs(v) for v in values)
    cc = [t for t in support if t < 4*mc]
    dd = [t for t in support if t >= 4*mc]
    lf = None
    short_ratio = None
    if cc and dd:
        aa = sum((wt[t]*P(t) for t in cc),mpq(0))
        bb = sum((wt[t]*P(t) for t in dd),mpq(0))
        lf = lg(R/max(abs(aa),abs(bb))) if R else None
        # Multiply peak leading sum by complementary multiplier exactly.
        U = P(dd[0])/P(cc[0])
        Uv = rho/U
        a, b = aa/P(cc[0]), bb/P(dd[0])
        need(Uv*(a+U*b) == Uv*a+rho*b,"two-arc closing identity")
        short_ratio = lg((Uv*a+b)/b) if b and Uv*a+b else None
    blocks = [(4*j,4*j+4) for j in range(mc)]
    ell = 1 if len(w)%2 else 2
    blocks += [(j,j+2) for j in range(4*mc,len(w)-ell,2)]
    blocks += [(len(w)-ell,len(w))]
    responses = []
    # Full-cycle response for each support-free block; constants are offset differences.
    for j,(a,b) in enumerate(blocks):
        if any(a<=t<b for t in support):
            continue
        left = sum((c*P(t) for t,c in wt.items() if t<a),mpq(0))
        right = R-left
        response = (rho*left+right)/((1-rho)*unit(-A[b],b))
        delta = mpq(24 if b-a==4 else 12,64)
        responses.append((j,lg(response*delta)))
    hactive = [hs[t] for v in (v1,v2) for t,_ in v]
    return dict(first=v1,second=v2,branches=branches,active_min=min(hactive),active_width=max(hactive)-min(hactive),
                log_gap=lg(Z),log_theta=lg(theta),theta=str(theta),terms=len(terms),deleted=deleted,
                log_relative_leading=lf,log_short_ratio=short_ratio,log_closing_defect=lg(1-rho),
                max_log_response=max((v for j,v in responses if v is not None),default=None),
                responses_ge8=sum(v is not None and v>=3 for j,v in responses),
                combined_support=len(support),shared_labels=len(set(t for t,_ in v1)&set(t for t,_ in v2)))


def main():
    K, seed, W = map(int,sys.argv[1:4])
    w = json.loads((ASSETS/f"word_{K}_{seed}.json").read_text())
    E = sum(w)
    D,n,hs = build(w)
    ell = 1 if K%2 else 2
    r = (E%6 or 6) if ell==1 else 2+(E-2)%6
    mc = (K-ell)//2-(E-r)//6
    A=[0]
    for a in w:
        A.append(A[-1]+a)
    results=[]
    for H in map(int,sys.argv[4].split(',')):
        start=time.monotonic()
        labs=[t for t in range(K) if H<=hs[t]<=H+W]
        seen={}
        for labels in combinations(labs,3):
            v,tri=triangle(n,hs,labels)
            if v in seen:
                continue
            z=sum((c*n[t] for t,c in v),mpz(0))
            if z:
                seen[v]=(strip(z),v,z,tri)
        rows=sorted(seen.values(),key=lambda z:z[0])
        candidates=[]
        for a,b in zip(rows,rows[1:]):
            if a[0]!=b[0]:
                candidates.append((b[0]-a[0],a,b))
        candidates.sort(key=lambda v:v[0])
        mixed=[]
        for item in candidates:
            supp=[t for row in item[1:] for t,_ in row[1]]
            if min(supp)<4*mc<=max(supp):
                mixed.append(item)
                if len(mixed)==6:
                    break
        chosen=candidates[:6]+[x for x in mixed if x not in candidates[:6]]
        out=[]
        for gap,a,b in chosen:
            out.append(analyze(w,D,n,hs,A,mc,(a,b)))
        entry=dict(H=H,W=W,forms=len(rows),labels=len(labs),nearest=out,seconds=time.monotonic()-start)
        results.append(entry)
        print(json.dumps(dict(H=H,forms=len(rows),seconds=entry['seconds'],nearest=[{k:v for k,v in x.items() if k not in ('deleted',)} for x in out])),flush=True)
        (OUTPUT/f"window_probe_{K}_{seed}_{W}.json").write_text(json.dumps(results,indent=1))


if __name__ == '__main__':
    main()
