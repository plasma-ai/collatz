"""First tests of the complete-cover consumer and its bounded-depth limit."""
import itertools
import json
import random
from pathlib import Path

from .band_language import numerators, req
from .residue_lifts import word
from .common_level_cover import band_data, run

HERE = Path(__file__).resolve().parent.parent / 'output'


def native_brute(w, m, c):
    r = len(w)
    ids = [j for j in range(1,r) if w[j-1] >= 2]
    found = []
    for vals in itertools.product((0,1),repeat=len(ids)):
        selected = {j for j,v in zip(ids,vals) if v}
        ww = tuple(a+(j in selected)-((j+1) % r in selected)
                   for j,a in enumerate(w))
        D,C = numerators(ww,m)
        if C[0] % D == 0 and c*C[0]//D >= 3:
            found.append((c*C[0]//D,ww))
    return sorted(found), 1 << len(ids)


def fixed_depth(r,A,depth):
    D,C,ids,co,ps,qs = band_data(r,A)
    left,right = 0,len(ids)-1
    order=[]
    for d in range(depth):
        pick = left if d % 2 == 0 else right
        order.append(pick)
        if pick == left:
            left += 1
        else:
            right -= 1
    req(left <= right,'unassigned common middle retained')
    U = sum(co[left:right+1])
    g = (1 << ps[left])*3**qs[right]
    inv = pow(D,-1,g)
    alive = native_checks = 0
    sample = None
    for values in itertools.product((0,1),repeat=depth):
        S = sum(co[j]*v for j,v in zip(order,values))
        low = max(3,-(-(C-S-U)//D))
        high = (C-S)//D
        res = ((C-S)*inv) % g
        req(res % 2,'complete original-unit odd residue')
        h = low+(res-low) % g
        if h > high:
            continue
        alive += 1
        chosen = {ids[j]:v for j,v in zip(order,values)}
        b = [((j+1)*A)//r-(j*A)//r for j in range(r)]
        # All level choices before ids[left] and after ids[right] are fixed.
        # The same integer h realizes both native ends, not separate integers.
        s = [chosen.get(j,0) for j in range(r)]
        a = [b[j]+s[j]-s[(j+1) % r] for j in range(r)]
        x = h
        forward = []
        for j in range(ids[left]-1):
            z = 3*x+1
            req((z & -z) == (1 << a[j]),'actual ordinary forward prefix')
            x = z >> a[j]
            req(h < x <= 3*h+1,'forward signed phase band')
            forward.append(x)
        x = h
        backward = []
        for j in range(r-1,ids[right],-1):
            z = (x << a[j])-1
            req(z % 3 == 0,'same h gives actual ordinary backward suffix')
            x = z//3
            req(x % 2 == 1 and h < x <= 3*h+1,'backward signed phase band')
            backward.append(x)
        native_checks += 1
        if sample is None:
            sample = dict(h=h,modulus=str(g),interval=[low,high],
                          fixed_times=[ids[j] for j in order],values=values,
                          forward=forward,backward=backward)
    return dict(r=r,A=A,depth=depth,branches=1 << depth,alive=alive,
                modulus=str(g),native_checks=native_checks,sample=sample)


def first_tests():
    out = {'native_crosscheck':{},'band_crosscheck':{},'fixed_depth':[]}
    rng = random.Random(291004)
    cases = words = cycles = 0
    for m in (3,5):
        for r in range(2,11):
            for k in range(12):
                w = [rng.randrange(1,5) for _ in range(r)]
                D,_ = numerators(w,m)
                c = 1 if D > 0 else -1
                expected,n = native_brute(w,m,c)
                z = run(r,sum(w),base_word=w,m=m,c=c)
                actual = sorted((t['h'],tuple(t['word'])) for t in z['cycles'])
                req(actual == expected and not z['unresolved'],'exact tree equals complete native family enumeration')
                cases += 1
                words += n
                cycles += len(expected)
    out['native_crosscheck'] = dict(cases=cases,words=words,ordinary_profiles=cycles)
    cases = words = 0
    for r,A in ((3,5),(5,8),(8,13),(17,27),(29,46)):
        D,C,ids,co,ps,qs = band_data(r,A)
        candidates=[]
        for mask in range(1 << len(ids)):
            n = C-sum(co[j] for j in range(len(ids)) if mask >> j & 1)
            if n % D == 0 and n//D >= 3 and (n//D) % 2:
                J = [ids[j]*A % r for j in range(len(ids)) if mask >> j & 1]
                candidates.append((n//D,tuple(word(r,A,J))))
        z=run(r,A)
        req(sorted((t['h'],tuple(t['word'])) for t in z['cycles']) == sorted(candidates),
            'full binary common-J enumeration agrees with tree')
        cases += 1
        words += 1 << len(ids)
    out['band_crosscheck'] = dict(cases=cases,words=words)
    for r,A,d in ((306,485,2),(306,485,4),(15601,24727,4),(15601,24727,8)):
        z=fixed_depth(r,A,d)
        out['fixed_depth'].append(z)
    z=run(15601,24727)
    req(not z['cycles'] and not z['unresolved'],'larger-cell complete cover empty')
    out['larger_cover']=z

    return out
