"""Constructive first test and finite checks of the exact-mode obstruction."""
import sys,json,itertools
from pathlib import Path
from fractions import Fraction as Q
from simulation_core import *

ROOT=next(p for p in Path(__file__).resolve().parents
          if (p/'pyproject.toml').is_file() and (p/'wiki').is_dir())
UTIL=ROOT/'wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/evidence/util'
sys.path.insert(0,str(UTIL))
from lift_core import N,A0,B0,K0,state_mod,price,affine_sign
OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)


def layer(state,depth):
    rows={state:''}
    for _ in range(depth):
        nxt={}
        for (a,b,k),word in rows.items():
            nxt[(2*a,2*b,k)]=word+'E'
            if state_mod((a,b,k),1)==2:
                nxt[(2*a,2*b-3**k,k+1)]=word+'O'
        rows=nxt
    return rows


def main():
    checks=0
    calibrations=[]
    for mult,c in [(3,1),(3,-1),(5,1)]:
        mode=Mode(Q(1),Q(0))
        residue=(c*pow(2,-1,mult))%mult
        edges=[Edge(0,'E',1,0,'E',0),Edge(0,'O',mult,residue,'O',0)]
        checks+=verify([mode],edges,mult,c)
        bad=edges[:-1]
        try: verify([mode],bad,mult,c)
        except ValueError as e: calibrations.append({'map':[mult,c],'missing_O_rejected':str(e)})
        else: raise RuntimeError('missing branch accepted')
        bad=[Edge(0,'E',1,0,'',0),edges[1]]
        try: verify([mode],bad,mult,c)
        except ValueError as e: calibrations[-1]['bad_affine_return_rejected']=str(e)
        else: raise RuntimeError('wrong affine return accepted')
    need(replay(121,'E'+'O'*5)==31 and replay(31,'EOO')==27<30,'positive fixture')
    checks+=1

    # b in Z[1/mult] never maps to zero under an inverse word unless b=0
    # and the word has no O. Written proof uses the last O's odd numerator.
    nozero=0
    for mult,c in [(3,1),(3,-1),(5,1)]:
        for length in range(8):
            for w in map(''.join,itertools.product('EO',repeat=length)):
                a,b=affine(w,mult,c)
                for exponent in range(4):
                    for m in range(-20,21):
                        if m==0: continue
                        need(a*Q(m,mult**exponent)+b!=0,'nonzero odd-local intercept')
                        nozero+=1

    # Full actual frontier, not a substituted small source.
    full=layer((A0,B0,K0),12)
    need(len(full)==35,'actual complete frontier12')
    need(all(price(s)>=0 for s in full),'all entries unpaid')
    live={s:w for s,w in full.items() if state_mod(s,1)!=0}
    ordered=sorted(live,key=lambda s:(Q(s[0],3**s[2]),Q(s[1],3**s[2])))
    pairs=[]
    for i,x in enumerate(ordered):
        for y in ordered[i+1:]:
            ax,bx=Q(x[0],3**x[2]),Q(x[1],3**x[2])
            ay,by=Q(y[0],3**y[2]),Q(y[1],3**y[2])
            need(affine_sign(ay-ax,by-bx)>0,'actual strict order')
            a,b=ax/ay,bx-(ax/ay)*by
            need(b.denominator%2==1,'intercept dyadically integral')
            pairs.append({'left':list(map(str,x)),'right':list(map(str,y)),
                          'left_word':full[x],'right_word':full[y],
                          'a':str(a),'b':str(b),'zero_intercept':b==0})
    # A selected one-mode trial must actually be put to the verifier.
    rejected=[]
    for p in pairs[:10]:
        a,b=Q(p['a']),Q(p['b'])
        d=3**8
        y=tuple(map(int,p['right']))
        r=state_mod(y,8)
        lower=max(1,1-int(b/a),1+int(b/(1-a)) if a<1 else 1)
        m=Mode(a,b,d,r,lower)
        ed=[Edge(0,'E',d,r,'E',0)]
        if r%3==2:ed.append(Edge(0,'O',d,r,'O',0))
        try:verify([m],ed)
        except ValueError as e:rejected.append({**p,'failure':str(e)})
        else:raise RuntimeError('unexpected one-mode cover')

    # Whole known counterexample fixture is reconstructed, not searched away.
    z=59273317
    f={z:''}
    for _ in range(8):
        nf={}
        for y,w in f.items():
            nf[2*y]=w+'E'
            if y%3==2:nf[(2*y-1)//3]=w+'O'
        f=nf
    kept={v for r in range(3) for v in sorted(y for y in f if y%3==r)[:3]}
    target=replay(z,'E'*7+'O')
    need(len(f)==15 and len(kept)==9 and target not in kept,'whole discarded fixture')
    need(replay(target,'E'+'O'*16)==15400959<z,'discarded paying continuation')
    out={'checks':checks,'intercept_nonzero_checks':nozero,'calibrations':calibrations,
         'frontier_size':len(full),'live_size':len(live),'ordered_pairs':len(pairs),
         'zero_intercept_pairs':sum(p['zero_intercept'] for p in pairs),
         'pairs':pairs,'one_mode_rejections':rejected,
         'fixture':{'source':z,'full':sorted(f),'kept':sorted(kept),'discarded':target,'payer':15400959},
         'scope':'Exact progression verifier calibrations; complete frontier12; finite intercept panel. Universal obstruction is a separate written argument.'}
    (OUT/'first_tests.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('pairs','one_mode_rejections','fixture')}))
    print(json.dumps({'example':pairs[0],'first_rejection':rejected[0]}))


if __name__=='__main__':main()
