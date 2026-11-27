"""Exact first test of dual-derived cyclic height profiles.

This tests a finite constructor, not ordinary-source coverage.  Native c is
retained in every row.  A candidate pays the whole original G before its
minimum is compared.  No numerical approximation or orbit cutoff is used.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
from profile_locations import ROOT, OUTPUT
import json
import sys

UTIL = ROOT / "wiki/research/g0_cycles/source_context_carries/evidence/util"
sys.path.insert(0, str(UTIL))
from core import need, numerator, source, valuation
from relation_selection import all_relations

HERE = OUTPUT


def dual(word, eps, mult=3):
    p, b = F(1), F(0)
    K = len(word)
    for i, e in enumerate(word):
        p = p * (1 << e) / mult
        b = (b * (1 << e) - eps[(i + 1) % K]) / mult
    z0 = -b / (p - 1)
    z, zs = z0, []
    for i, e in enumerate(word):
        zs.append(z)
        z = (z * (1 << e) - eps[(i + 1) % K]) / mult
    need(z == z0, "exact dual seam")
    need(sum(zs) == 0, "zero total dual charge")
    for i in range(K):
        need((1 << word[i-1]) * zs[i-1] - mult * zs[i] == eps[i],
             "complete transpose equation")
    return zs


def legalize(word, initial):
    """Least cyclic majorant satisfying H_i-H_next <= e_i-1."""
    K = len(word)
    hs = list(initial)
    for _ in range(K + 1):
        changed = False
        for i, e in enumerate(word):
            j = (i + 1) % K
            v = hs[i] - e + 1
            if hs[j] < v:
                hs[j] = v
                changed = True
        if not changed:
            break
    need(not changed, "finite cyclic majorant closes")
    lo = min(hs)
    hs = tuple(h-lo for h in hs)
    need(max(hs) <= sum(word)-K, "normalized height bound")
    need(all(e + hs[(i+1) % K] - hs[i] >= 1 for i,e in enumerate(word)),
         "legal target exponents")
    return hs


def profiles(word, zs):
    """All thresholds; then every normalized height and every ordinal height.

    Both orientations are tested.  No arbitrary target is injected into the
    menu.  Each profile is an explicitly specified function of this dual.
    """
    answer = {}
    for orient in [1, -1]:
        zz = [orient*z for z in zs]
        distinct = sorted(set(zz))
        for cut in distinct[1:]:
            raw = [int(z >= cut) for z in zz]
            hs = legalize(word, raw)
            if max(hs): answer.setdefault(hs, ("threshold", orient, str(cut)))
        lo, hi = min(zz), max(zz)
        need(lo < hi, "nonconstant zero-sum dual")
        ranks = {z:i for i,z in enumerate(distinct)}
        for height in range(1, sum(word)-len(word)+1):
            raw = [int(height*(z-lo)//(hi-lo)) for z in zz]
            hs = legalize(word, raw)
            if max(hs): answer.setdefault(hs, ("metric", orient, height))
            raw = [height*ranks[z]//(len(distinct)-1) for z in zz]
            hs = legalize(word, raw)
            if max(hs): answer.setdefault(hs, ("ordinal", orient, height))
    return answer


def target(word, hs, c, D, G, xs, mult=3):
    K = len(word)
    fw = [e+hs[(i+1)%K]-hs[i] for i,e in enumerate(word)]
    need(min(fw)>=1 and sum(fw)==sum(word), "same-count legal word")
    n = numerator(fw, mult)
    old = numerator(word, mult)
    weights=[]; prefix=0
    for i,e in enumerate(word):
        weights.append(mult**(K-1-i)*(1<<prefix));prefix+=e
    charge=sum(v*((1<<h)-(1<<hs[0])) for v,h in zip(weights,hs))
    need((1<<hs[0])*(n-old)==charge, "exact signed profile identity")
    need((charge % G == 0)==(n % G==0), "full-G condition")
    if n % G:
        return dict(admitted=False, residue=n%G)
    y=c*n//D
    need(c*n % D == 0 and y>0 and y%2==1, "integer positive target")
    ys=[]
    for e in fw:
        ys.append(y);v=mult*y+c
        need(v>0 and valuation(v,2)==e, "actual target valuation")
        y=v>>e
    need(y==ys[0], "actual target seam")
    return dict(admitted=True, word=fw, profile=list(hs),
                minimum=min(ys), maximum=max(ys), start=ys[0],
                lower_min=min(ys)<min(xs), lower_max=max(ys)<max(xs),
                same_cycle=set(ys)==set(xs), states=ys)


def run_case(name, word, eps_list=None, mult=3, sign=1):
    c,xs,D,G=source(word,mult,sign)
    K=len(word)
    if eps_list is None:
        eps_list=[]
        for supp,sgn in all_relations(xs,word):
            eps=[0]*K
            for i,s in zip(supp,sgn):eps[i]=s
            eps_list.append(eps)
    overall={}; relations=[]
    for eps in eps_list:
        need(sum(e*x for e,x in zip(eps,xs))==0, "integer value relation")
        zs=dual(word,eps,mult)
        q=lcm(*(z.denominator for z in zs))
        need(G%q==0, "dual denominator divides original full G")
        # Balanced integer corrections cannot change the fractional class.
        rounded=[z.numerator//z.denominator for z in zs]
        rounded[0]-=sum(rounded)
        new=[z-r for z,r in zip(zs,rounded)]
        need(sum(rounded)==0 and sum(new)==0, "balanced row correction")
        need(lcm(*(z.denominator for z in new))==q, "denominator invariant")
        new_eps=[eps[i]-(1<<word[i-1])*rounded[i-1]+mult*rounded[i]
                 for i in range(K)]
        need(sum(e*x for e,x in zip(new_eps,xs))==0, "correction preserves relation")
        need(dual(word,new_eps,mult)==new, "correction has exact predicted dual")
        cleared=[q*z for z in zs]
        need(all(z.denominator==1 for z in cleared), "actual denominator clearing")
        menu=profiles(word,zs)
        stats=Counter(); good=[]
        for hs, origin in menu.items():
            r=target(word,hs,c,D,G,xs,mult)
            stats['profiles']+=1
            stats['admitted']+=int(r['admitted'])
            if r['admitted']:
                stats['lower_min']+=r['lower_min']
                stats['lower_max']+=r['lower_max']
                stats['same_cycle']+=r['same_cycle']
                if r['lower_min'] or r['lower_max']:
                    good.append(dict(origin=origin, **r))
            overall.setdefault(hs,r)
        relations.append(dict(support=[[i,e] for i,e in enumerate(eps) if e],
                              denominator=q,
                              dual=[str(z) for z in zs],
                              correction_positive_mass=sum(max(e,0) for e in new_eps),
                              correction_negative_mass=sum(max(-e,0) for e in new_eps),
                              cleared_positive_mass=q*sum(max(e,0) for e in eps),
                              stats=dict(stats), successes=good[:3]))
    admitted=[r for r in overall.values() if r['admitted']]
    out=dict(name=name, word=word, multiplier=mult,c=c,D=D,G=G,
             source=xs,relation_count=len(relations),profiles=len(overall),
             admitted=len(admitted),lower_min=sum(r['lower_min'] for r in admitted),
             lower_max=sum(r['lower_max'] for r in admitted),
             same_cycle=sum(r['same_cycle'] for r in admitted),
             relations=relations)
    print({k:v for k,v in out.items() if k not in ['word','source','relations','D']}, flush=True)
    return out


def main():
    words=json.loads((UTIL.parent/'assets/words.json').read_text())
    cases=[run_case('bad40',list(map(int,'2222112211222122211122221112212221122121'))),
           run_case('relation40',words['relation40']),
           run_case('native5',[1,1,3],[[3,-5,2]]),
           run_case('minus17',[1,1,1,2,1,1,4],sign=-1),
           run_case('mult5_13',[1,1,5],[[5,-7,2]],mult=5),
           run_case('ordinary_base',[2],eps_list=[])]
    # No claimed exclusion of controls.  They remain exact closed sources.
    (HERE/'dual_profile_results.json').write_text(json.dumps(cases,indent=2)+'\n')
    print('Exact source, dual, integer-correction and full-G target checks passed.',flush=True)


if __name__=='__main__':main()
