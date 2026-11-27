"""Independent small cyclic tilings and literal three-run bridge formula."""
from fractions import Fraction as F
from pathlib import Path
import json
import random
import sys

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT
import affine_guard as ag
import parse_controls as pc
import context_compression as cc


def brute(word,h=None):
    K=len(word); best=K+1
    for root in range(K):
        w=word[root:]+word[:root]
        def visit(pos,types):
            nonlocal best
            if pos==K:
                runs=1 if all(types) else sum(t and not types[j-1] for j,t in enumerate(types))
                best=min(best,runs); return
            if w[pos]==1:
                visit(pos+1,types+[True])
            if h is None:
                if w[pos]>=2:
                    visit(pos+1,types+[False])
                if pos+7<=K and sum(w[pos:pos+7])==12:
                    visit(pos+7,types+[False])
            else:
                S=A=0
                for j in range(min(h,K-pos)):
                    S=3*S+(1<<A); A+=w[pos+j]
                    d=(1<<A)-3**(j+1)
                    if d>0 and cc.D*S<=cc.SMAX*d:
                        visit(pos+j+1,types+[False])
        visit(0,[])
    return best


def main():
    rng=random.Random(20261028); tested=0
    words=[[1]*n for n in range(1,10)]+[[2]*n for n in range(1,10)]
    words += [[rng.choice([1,1,1,2,3,4]) for _ in range(rng.randrange(2,10))] for _ in range(180)]
    for w in words:
        ag.require(pc.parse(w)['minimum_unabsorbed_runs']==brute(w),'literal cyclic dictionary tiling')
        for h in [3,5,7]:
            ag.require(cc.parse(w,h)['minimum_unabsorbed_runs']==brute(w,h),'literal cyclic context tiling')
        tested+=1
    bridge=json.loads((OUTPUT/'closed_bridge.json').read_text())
    ag.require(bridge['prefix']==[1]*7+[3,2]+[1]*2+[2],'actual bridge prefix decomposition')
    runs=[7,2,bridge['L']-1]
    cores=[[3,2],[2],[bridge['E']+1]+bridge['suffix']]
    ag.require(all(e>=2 for group in cores for e in group),'all bridge cores contract individually')
    multipliers=[]; forcings=[]
    for length,w in zip(runs,cores):
        a,s=F(1),F(0)
        for e in w:
            a,s=3*a/(1<<e),(3*s+1)/(1<<e)
        fixed=s/(1-a)
        ag.require(0<fixed<=1,'single-step core convex fixed-point ceiling')
        multipliers.append(a*F(3,2)**length)
        forcings.append((1-a)*(fixed+1))
    lam=F(1)
    for x in multipliers:
        lam*=x
    ag.require(lam==F(3**bridge['K'],1<<bridge['A']),'entire two-seam multiplier')
    ag.require(0<lam<1,'positive complete source multiplier')
    aa,bb=F(1),F(0)
    for l,e in zip(multipliers,forcings):
        aa,bb=l*aa,l*bb+e
    z=bb/(1-aa); states=[]
    for l,e in zip(multipliers,forcings):
        states.append(z); z=l*z+e
    ag.require(z==states[0] and min(states)<F(6)/(1-lam),'actual closed macro height')
    # Native ordinary run congruences would force this inequality. It fails
    # on the exact closed source, without using its conductor or S/D as a
    # height bound. The source is rational, so no ordinary counterexample.
    L=sum(runs); delta=1-lam
    ordinary_necessary=delta**7*(1<<(L+3)) <= 6**7
    ag.require(not ordinary_necessary,'three-run certificate rejects bridge ordinarity')
    out={'independent_small_words':tested,'parsing_checks':4*tested,
         'bridge_runs':runs,'bridge_core_odd_counts':list(map(len,cores)),
         'bridge_total_L':L,'bridge_macro_forcing_ceiling':2,
         'literal_closure_verified':True,'ordinary_necessary_inequality':ordinary_necessary,
         'smallest_run_start_display':float(min(states)-1),
         'macro_height_upper_display':float(F(6)/(1-lam)-1)}
    (HERE/'check_parsing_and_bridge.json').write_text(json.dumps(out,indent=2))
    print('PASS',out,flush=True)


if __name__=='__main__':
    main()
