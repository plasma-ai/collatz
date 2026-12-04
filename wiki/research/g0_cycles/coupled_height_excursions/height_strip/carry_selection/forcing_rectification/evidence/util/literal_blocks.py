"""Integrality-first cyclic forcing repair with exact, bounded block moves.

No target or target word is supplied. Every state is an ordinary periodic row;
the defect is its failure to use the actual lowest-bit unit injection. Block
updates keep the exterior endpoints and use exact literal inverse edges.
"""
from fractions import Fraction as F

from util.branch_shooting import OWNER, profile, envelope, require, valuation, full_columns


def defect(R, alpha, d):
    return [(R[(i+1)%len(R)] << alpha[i])-3*r-d*(r & -r)
            for i,r in enumerate(R)]


def score(R, alpha, d):
    delta=defect(R,alpha,d)
    return sum(x != 0 for x in delta), sum(map(abs,delta))


def predecessors(y, alpha, d, cap, avoid_three=True):
    N=y << alpha
    for q in range(N.bit_length()):
        numerator=N-d*(1 << q)
        if numerator <= 0:
            break
        if numerator % 3:
            continue
        x=numerator//3
        if x > cap or (x & -x) != 1 << q:
            continue
        if avoid_three and x % 3 == 0:
            continue
        yield x


def moves(R, alpha, d, caps, width):
    t=len(R)
    for right in range(t):
        frontier=[(R,())]
        for k in range(1,min(width,t-1)+1):
            j=(right-k)%t; nxt=(j+1)%t; new=[]
            for state,changed in frontier:
                for x in predecessors(state[nxt],alpha[j],d,caps[j]):
                    copy=list(state);copy[j]=x;copy=tuple(copy)
                    new.append((copy,changed+(j,)))
                    yield copy,dict(right=right,width=k,changed=changed+(j,))
            frontier=new


def check_state(R, p, d, caps):
    t=p['t'];alpha=p['alpha'][:t]
    require(all(isinstance(x,int) and 1<=x<=c for x,c in zip(R,caps)),
            'every integer coordinate inside the complete envelope')
    f=[(R[(i+1)%t] << alpha[i])-3*R[i] for i in range(t)]
    require(p['D']*R[0] == sum(c*x for c,x in zip(p['c'],f)),
            'full D compatibility of every intermediate forcing row')
    E=[F(R[i%t])-d*p['P'][i] for i in range(t+1)]
    require(E[-1]-E[0] == d*p['U'][0], 'actual source seam')
    charge=sum(p['c'][i]*(f[i]-d*(1 << p['ell'][i])) for i in range(t))
    charge-=(1 << p['a'])*d*p['U'][0]
    require(p['D']*E[0] == charge,'complete signed source charge')
    return f


def descend(p,d,width=3,seed=None):
    t=p['t'];alpha=p['alpha'][:t];caps=envelope(p,d)
    B=[int(d*max(p['P'][i],p['Q'][i])) for i in range(t)]
    require(all(d*max(p['P'][i],p['Q'][i]) == B[i] for i in range(t)),
            'the maximum of both ordinary source coordinates')
    clipped=any(x>c for x,c in zip(B,caps))
    if seed is None:
        R=tuple(min(x,c) for x,c in zip(B,caps))
        R=tuple(x-1 if x%3==0 else x for x in R)
    else:
        R=tuple(seed)
    initial=R;path=[]
    while True:
        f=check_state(R,p,d,caps);old=score(R,alpha,d)
        if old[0]==0:
            break
        best=None
        for other,move in moves(R,alpha,d,caps,width):
            sc=score(other,alpha,d)
            if sc < old and (best is None or (sc,other)<(best[0],best[1])):
                best=(sc,other,move)
        if best is None:
            break
        sc,new,move=best
        changed=set(move['changed'])
        require(all(R[j]==new[j] for j in range(t) if j not in changed),
                'both exterior endpoints and every unmodified coordinate retained')
        require(all(defect(new,alpha,d)[j]==0 for j in changed),
                'all rebuilt block edges literal, including its right endpoint')
        path.append(dict(before=R,after=new,score_before=old,score_after=sc,move=move))
        R=new
    result=dict(initial=initial,clipped=clipped,width=width,path=path,final=R,
                score=score(R,alpha,d),defect=defect(R,alpha,d),forcing=f)
    if result['score'][0]==0:
        b=min(valuation(x) for x in R);R=tuple(x >> b for x in R)
        q=[valuation(x) for x in R]
        v=[alpha[i]+q[(i+1)%t]-q[i] for i in range(t)]
        require(min(q)==0 and min(v)>=1 and max(q)<=p['a']-t,'legal canonical target')
        N=sum(c*(1 << z) for c,z in zip(p['c'],q))
        require(d*N==p['D']*R[0], 'literal full D closure')
        require(all(R[i] <= caps[i] for i in range(t)), 'canonical complete envelope')
        for i in range(t):full_columns(R[i],q[i],d,alpha[i],R[(i+1)%t])
        from util.arithmetic import primitive_period
        pp=primitive_period(v)
        require(pp<=t<2*t and sum(v[:pp])<=p['a']<2*p['a'],'strict primitive ranks')
        result['target']=dict(R=R,q=q,v=v,unit_N=N,unit_residue=N%p['D'],
                              primitive_odd=pp,primitive_shortcut=sum(v[:pp]))
    return result
