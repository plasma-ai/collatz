"""Exact normalized full-conductor peak profiles, source words only."""
from pathlib import Path
from triple_spans import source, charge, require, fixtures
from rounding_profiles import corridor
import json

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def solve(word,g,cap):
    word,x,c,d=source(word,g)
    k=len(word); mod=d//c
    require(0<cap<=sum(word)-k and mod<=2000000,'finite normalized domain')
    weights=[]; a=0
    for i,e in enumerate(word):
        weights.append(g**(k-1-i)*2**a); a+=e
    mask=(1<<mod)-1
    def shift(bits,amount):
        amount%=mod
        return bits if not amount else ((bits<<amount)&mask)|(bits>>(mod-amount))
    states={(cap,False):1<<((weights[0]*((1<<cap)-1))%mod)}
    layers=[states]
    for i in range(1,k):
        new={}
        for h in range(cap+1):
            for zero in (False,True):
                bits=0
                for (p,z),bb in states.items():
                    if word[i-1]+h-p>=1 and (z or h==0)==zero:
                        bits|=bb
                if bits:
                    new[h,zero]=shift(bits,weights[i]*((1<<h)-1))
        states=new; layers.append(states)
    finals=[hh for hh in states if hh[1] and states[hh]&1
            and word[-1]+cap-hh[0]>=1]
    out={'word':word,'multiplier':g,'forcing':c,'modulus':mod,'cap':cap,
         'source_minimum':x[0],'outcome':'no_peak_profile'}
    if not finals: return out
    h,zero=finals[0]; residue=0; hs=[0]*k
    for i in range(k-1,0,-1):
        hs[i]=h; prior=(residue-weights[i]*((1<<h)-1))%mod
        pp=[(p,z) for (p,z),bits in layers[i-1].items()
            if word[i-1]+h-p>=1 and (z or h==0)==zero and (bits>>prior)&1]
        require(bool(pp),'height predecessor')
        h,zero=pp[0]; residue=prior
    hs[0]=h
    require(h==cap and not zero and residue==weights[0]*((1<<cap)-1)%mod,'anchor')
    total=sum(w*((1<<h)-1) for w,h in zip(weights,hs))
    require(total%mod==0,'full native admission')
    u=[total//mod]
    for e,h in zip(word,hs):
        n=g*u[-1]+c*((1<<h)-1)
        require(n%(1<<e)==0,'integer carry')
        u.append(n>>e)
    require(u.pop()==u[0],'closed carry')
    require(min(hs)==0 and max(hs)==cap and hs[0]==cap,'normalized peak')
    require(0<u[0]<((1<<cap)-1)*x[0],'strict anchored potential')
    require(all((xx+v)%(1<<h)==0 for xx,v,h in zip(x,u,hs)),'dyadic integers')
    y=[(xx+v)>>h for xx,v,h in zip(x,u,hs)]
    f=[e+hs[(i+1)%k]-hs[i] for i,e in enumerate(word)]
    require(min(f)>=1 and all(yy>0 and yy%2 for yy in y),'legal odd output')
    require(charge(f,y,g)==[c]*k and y[0]<x[0],'literal target')
    order=sorted(range(k),key=x.__getitem__)
    pairs=[(i,j) for ai,i in enumerate(order) for j in order[ai+1:]]
    fit,bad=corridor(x,u,c,pairs)
    return {**out,'outcome':'strict','heights':hs,'carry':u,'target_word':f,
            'target_states':y,'target_minimum':min(y),'target_maximum':max(y),
            'rounding_fit':fit,'rounding_obstruction':bad}


def main():
    special=json.loads((HERE/'rounding_census.json').read_text())['no_binary']
    cases=[('no_binary18',r['word'],3) for r in special]
    cases.append(('native_terminal17',[1]*8+[2,2]+[1]*5+[3,7],3))
    cases.extend((name,word,g) for name,word,g,sign in fixtures() if name.startswith('five'))
    out=[]
    for name,word,g in cases:
        for h in range(1,sum(word)-len(word)+1):
            row={'name':name,**solve(word,g,h)}; out.append(row)
            print(json.dumps({k:v for k,v in row.items() if k not in
                ('word','heights','carry','target_word','target_states','rounding_obstruction','rounding_fit')}),flush=True)
            if row['outcome']=='strict': break
    (HERE/'peak_profiles.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
