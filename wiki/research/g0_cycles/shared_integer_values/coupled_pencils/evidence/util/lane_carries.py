"""Exact separated-mark construction for the retained two-lane family.

Construct the maps, common persistent carry, and literal isolated responses.
Reconstruct both long retained sources, with no independent-carry assumption.
"""
from pathlib import Path
import importlib.util
import json

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
SRC=ROOT/'residual_shadows/evidence/util/arithmetic.py'
SPEC=importlib.util.spec_from_file_location('lane_arithmetic',SRC)
L=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(L)
A=L.A


def require(ok,msg):
    if not ok:
        raise ArithmeticError(msg)


def evolve(start,forcing,eps,trace=False):
    carry=start
    carries=[carry]
    output=[]
    for f,e in zip(forcing,eps):
        nxt=(3*carry+f)//2**e
        output.append(3*carry+f-2**e*nxt)
        carry=nxt
        carries.append(carry)
    return (carry,carries,output) if trace else carry


def main():
    eps0=A.balanced(17,27)
    eps=eps0*3
    forcing=[2]*51
    forcing[2*17+1]=4
    base=[evolve(v,forcing,eps) for v in range(831)]
    require(max(base)<=830, 'base invariant interval')
    fixed=[v for v,z in enumerate(base) if v==z]
    relax=[]
    times=[]
    for v in range(831):
        z=v
        count=0
        while base[z]!=z:
            z=base[z]
            count+=1
            require(count<=831,'background convergence')
        relax.append(z)
        times.append(count)
    maps={}
    for r in range(3):
        ff=forcing.copy()
        ff[17*r+15]=4
        direct=[evolve(v,ff,eps) for v in range(831)]
        require(max(direct)<=830, 'marked invariant interval')
        maps[r]=dict(direct=direct,induced=[relax[direct[v]] for v in fixed])
        require(all(z>=v for z,v in zip(maps[r]['induced'],fixed)), 'positive mark cannot lower fixed carry')
    common=[v for i,v in enumerate(fixed) if all(maps[r]['induced'][i]==v for r in range(3))]
    require(bool(common),'common persistent carry')
    c=min(common)
    _,bc,bh=evolve(c,forcing,eps,True)
    defects={}
    for r in range(3):
        ff=forcing.copy()
        ff[17*r+15]=4
        z,cc,hh=evolve(c,ff,eps,True)
        blocks=1
        while z!=c:
            z,cs,hs=evolve(z,forcing,eps,True)
            cc.extend(cs[1:])
            hh.extend(hs)
            blocks+=1
            require(blocks<=21, 'isolated response reset')
        delta=[v-bh[i%51] for i,v in enumerate(hh)]
        udiff=[v-bc[i%51] for i,v in enumerate(cc)]
        support=[i for i,x in enumerate(delta) if x]
        defects[r]=dict(blocks=blocks,delta=delta,carry_difference=udiff,
                        support=support,nonzero_delta=[[i,delta[i]] for i in support])
    lower_chains={}
    for r,v in ((0,131),(1,148)):
        chain=[v,maps[r]['direct'][v]]
        while base[chain[-1]]!=chain[-1]:
            chain.append(base[chain[-1]])
        lower_chains[f'{r}:{v}']=chain
    all_patterns=0
    for q in (1,2,4,5,7,8):
        for mask in range(1,2**q):
            ee=eps0*(3*q)
            ff=[2]*len(ee)
            for block in range(3*q):
                if block%3==2:
                    ff[17*block+1]=4
                if mask>>(block%q)&1:
                    ff[17*block+15]=4
            hh,uu=A.stabilize(ff,ee)
            expected=(bh*q)[:]
            for block in range(3*q):
                if mask>>(block%q)&1:
                    expected[17*block+15]+=2
            require(hh==expected and uu==(bc[:-1]*q), 'all-pattern exact carry')
            all_patterns+=1
    # Exact full stabilization and independent local-splice reconstruction.
    witnesses=[]
    for q,marks in ((5,(0,3)),(125,(28,81)),(625,(240,313)),(625,(356,339)),
                    (101,(10,45)),(1001,(120,540))):
        first=[0,0,1]
        second=[int(k in marks) for k in range(q)]
        word,ee,f=L.lane(17,27,1,15,first,second)
        h,u=A.stabilize([2*v for v in f],ee)
        k=len(word)
        events=sorted((block//3,block%3) for block in range(3*q) if block%q in marks)
        gaps=[(events[(i+1)%len(events)][0]-events[i][0]-1)%q for i in range(len(events))]
        safe=len({a for a,b in events})==len(events) and min(gaps)>=max(times)
        target=(bh*q)[:]
        for block,r in events:
            for j,dx in enumerate(defects[r]['delta']):
                target[(51*block+j)%k]+=dx
        equal=target==h
        if safe:
            require(equal,'separated reconstruction equals actual legal stabilization')
        witnesses.append(dict(q=q,marks=marks,K=k,events=events,gaps=gaps,separated=safe,
                              least_at_zero=u[0],reconstruction_equal=equal))
    result=dict(fixed=fixed,maximum_relaxation=max(times),common_fixed=common,
                selected=c,background_carries=bc,background_state=bh,
                induced={r:maps[r]['induced'] for r in maps},defects=defects,witnesses=witnesses,
                lower_chains=lower_chains,all_nonempty_patterns=all_patterns)
    (OUT/'lane_carries.json').write_text(json.dumps(result,indent=2)+'\n')
    small={k:v for k,v in result.items() if k not in ('defects','background_carries','background_state')}
    small['defects']={r:{k:v for k,v in d.items() if k not in ('delta','carry_difference')}
                      for r,d in defects.items()}
    print(json.dumps(small,indent=2),flush=True)

    return result


if __name__=='__main__':
    main()
