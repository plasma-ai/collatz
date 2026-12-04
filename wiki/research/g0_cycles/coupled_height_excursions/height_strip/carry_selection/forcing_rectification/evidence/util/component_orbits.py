"""Exact component tests and source-derived orbit probes after a two-edge jump."""
from fractions import Fraction as F
from math import gcd

from util.branch_shooting import OWNER, profile, envelope, require, valuation, full_columns
from util.cyclic_compatibility import solve, q_for_word
from util.arithmetic import primitive_period
from util.branch_phases import odd_neighbors
from util.literal_blocks import predecessors
from util.detached_repairs import legal_envelopes


def component_orbit(n,d,steps=3000,max_bits=2048):
    values=[];exponents=[];seen={}
    while n not in seen and len(values)<steps and n.bit_length()<=max_bits:
        seen[n]=len(values);values.append(n)
        e=valuation(3*n+d);exponents.append(e);n=(3*n+d) >> e
    if n in seen:
        k=seen[n]
        return dict(closed=True,preperiod=k,period=len(values)-k,
                    values=values,exponents=exponents,cycle=values[k:],word=exponents[k:])
    return dict(closed=False,steps=len(values),last=str(n),bits=n.bit_length())


def root_orbits(p,d,project_conductor=False):
    t=p['t'];alpha=p['alpha'][:t];caps=envelope(p,d)
    B=[int(d*max(p['P'][i],p['Q'][i])) for i in range(t)]
    require(all(d*max(p['P'][i],p['Q'][i])==B[i] for i in range(t)), 'ordinary source maximum')
    raw_q=[valuation(x) for x in B]
    require(min(raw_q)==0 and all(alpha[i]+raw_q[(i+1)%t]-raw_q[i]>=1 for i in range(t)),
            'the actual maximum selector gives a canonical legal half word')
    crossings=0
    for i in range(t):
        cross=p['U'][i]*p['U'][i+1]<0;crossings+=cross
        delta=(B[(i+1)%t] << alpha[i])-3*B[i]-d*(1 << raw_q[i])
        expected=(1 << alpha[i])*d*abs(p['U'][i+1]) if cross else 0
        require(delta==expected and delta>=0, 'exact nonnegative crossing defect of the source selector')
    require(crossings%2==1,'actual antiperiodic source has an odd number of crossings')
    seeds={}
    k=d//gcd(d,p['D']) if project_conductor else 1
    for side,q in legal_envelopes(alpha,raw_q):
        require(tuple(raw_q)==q,'legalization leaves the canonical source selector unchanged')
        Z=solve(alpha,[d*(1 << x) for x in q])
        for i in range(t):
            for raw_n in odd_neighbors(Z[i]/((1 << q[i])*k)):
                n=k*raw_n
                if n>0 and n%3 and (n << q[i])<=caps[i]:
                    seeds.setdefault(n,dict(phase=i,q=q,side=side,root=[str(x) for x in Z],
                                            conductor_multiple=k))
    source={int(x) for x in p['x']};trials=[]
    for n,origin in sorted(seeds.items()):
        r=component_orbit(n,d);trial=dict(seed=n,origin=origin,orbit=r,target=None)
        if r['closed']:
            source_component=bool(source.intersection(r['cycle']))
            r['source_component']=source_component
            if source_component:
                require(set(r['cycle'])==source and r['period']==2*t,'old component has the source cycle')
            if t % r['period']==0 and sum(r['word'])*(t//r['period'])==p['a']:
                # Rotate the physical word into the seed's actual phase after its preperiod.
                phase=(origin['phase']+r['preperiod'])%t
                v=r['word']*(t//r['period'])
                v=v[-phase:]+v[:-phase] if phase else v
                q=q_for_word(alpha,v);R=solve(alpha,[d*(1 << x) for x in q])
                require(all(x.denominator==1 for x in R),'full D target integrality')
                R=list(map(int,R));require(all(1<=x<=c for x,c in zip(R,caps)),'complete envelope')
                require(all(valuation(x)==h for x,h in zip(R,q)),'exact target valuations')
                for i in range(t):full_columns(R[i],q[i],d,alpha[i],R[(i+1)%t])
                N=sum(c*(1 << x) for c,x in zip(p['c'],q))
                require(d*N==p['D']*R[0], 'full literal conductor')
                require(not source_component and not source.intersection(r['cycle']), 'different cycle and component')
                pp=primitive_period(v)
                require(pp<=t<2*t and sum(v[:pp])<=p['a']<2*p['a'], 'strict original primitive ranks')
                E=[F(R[i%t])-d*p['P'][i] for i in range(t+1)]
                charge=sum(p['c'][i]*d*((1 << q[i])-(1 << p['ell'][i])) for i in range(t))
                charge-=(1 << p['a'])*d*p['U'][0]
                require(p['D']*E[0]==charge and E[-1]-E[0]==d*p['U'][0], 'source charge and seam')
                require(charge!=0,'nonzero correction charge')
                trial['target']=dict(q=q,v=v,R=R,unit_N=N,unit_residue=N%p['D'],
                                     source_charge=str(charge),primitive_odd=pp,primitive_shortcut=sum(v[:pp]))
        trials.append(trial)
    return trials


def local_inverse_test():
    # Full positive ordinary unit edges, but deliberately no claimed cyclic closure.
    P,Q=329,328; alpha=2
    Pn=(3*P+(P & -P)) >> alpha;Qn=(3*Q+(Q & -Q)) >> alpha
    require((Pn,Qn)==(247,248),'actual ordinary unit crossing')
    require(all(x>1 and x%3 for x in [P,Q,Pn,Qn]),'source-coordinate filters')
    raw=list(predecessors(248,2,1,1000,avoid_three=False))
    filtered=list(predecessors(248,2,1,1000))
    require(raw==[330,328] and filtered==[328], 'complete literal predecessor list')
    require(330%3==0 and 328<P,'no admissible dominating predecessor after removing multiples of three')
    require(list(predecessors(247,2,1,1000))==[329], 'nonmonotone filtered inverse')
    two=list(predecessors(328,3,1,1000))
    require(two==[874,872], 'two-edge repair choices retained exactly')
    require((3*874+2)//8==328 and (3*328+8)//4==248,'both literal repair edges')
    return dict(source=[P,Q],next=[Pn,Qn],alpha=alpha,raw_predecessors=raw,
                filtered_predecessors=filtered,two_edge_repair=[874,328,248])
