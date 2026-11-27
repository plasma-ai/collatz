"""First test of the actual third state and its two-mark block interaction."""
from pathlib import Path
import sys
import json
from itertools import product

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
from lane_carries import A,L,evolve,require


def main():
    eps=A.balanced(17,27)
    _,us,hb=evolve(161,[2]*17,eps,True)
    forcings={}
    for a,b in product((0,1),repeat=2):
        ff=[2*v for v in hb]
        ff[1]+=4*a
        ff[15]+=4*b
        forcings[a,b]=ff
    _,_,upper=A.forced_source(forcings[1,1],eps)
    cap=int(upper[0])
    maps={key:[evolve(v,ff,eps) for v in range(cap+1)] for key,ff in forcings.items()}
    common=[v for v in range(cap+1) if all(table[v]==v for table in maps.values())]
    baseline=[v for v in range(cap+1) if maps[0,0][v]==v]
    candidate=common[0] if common else None
    local=None
    if candidate is not None:
        traces={key:evolve(candidate,ff,eps,True) for key,ff in forcings.items()}
        interaction=[traces[1,1][2][j]-traces[1,0][2][j]-traces[0,1][2][j]+traces[0,0][2][j]
                     for j in range(17)]
        local=dict(candidate=candidate,interaction=interaction,
                   traces={str(k):dict(carries=v[1],state=v[2]) for k,v in traces.items()})
    rows=[]
    for ell,marks,prime,root in [(5,(0,3),5,-3),(17,(6,13),71,25),
                                (65,(16,19),5,-3),(325,(56,39),5,-3),
                                (1645,(64,565),941,-3)]:
        second=[int(j in marks) for j in range(ell)]
        word,ee,ff=L.lane(17,27,1,15,[0,0,1],second)
        h1,u1=A.stabilize([2*v for v in ff],ee)
        h2,u2=A.stabilize([2*v for v in h1],ee)
        boundary=sorted(set(u2[17*j] for j in range(3*ell)))
        replay=None
        if candidate is not None:
            target=[]
            for j in range(3*ell):
                key=(int(j%3==2),int(j%ell in marks))
                target.extend(traces[key][2])
            replay=(target==h2)
        row=dict(ell=ell,K=len(word),marks=marks,prime=prime,root=root,
                 first=L.evaluate(ff,ee,root,prime),
                 second=L.evaluate(h1,ee,root,prime),
                 third=L.evaluate(h2,ee,root,prime),
                 boundary_carries=boundary,local_candidate_replay=replay)
        if ell<=65:
            from flint import fmpz_poly
            x=fmpz_poly([0,1])
            p0=A.polynomial(ff,ee)
            p1=A.polynomial(h1,ee)
            p2=A.polynomial(h2,ee)
            f0=x**len(word)-2**sum(word)
            old=p0.gcd(p1).gcd(f0)
            new=old.gcd(p2)
            row.update(old_cyclic_common_degree=old.degree(),
                       three_state_cyclic_common_degree=new.degree(),
                       lost_cyclic_factor=old.degree()-new.degree())
        rows.append(row)
    result=dict(upper_carry_bound=cap,baseline_fixed=baseline,common_fixed=common,
                local=local,witnesses=rows)
    (OUT/'third_state_probe.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)

    return result


if __name__=='__main__':
    main()
