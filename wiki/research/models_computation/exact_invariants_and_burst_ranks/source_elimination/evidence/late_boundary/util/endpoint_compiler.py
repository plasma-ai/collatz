"""Bounded ordinary endpoints followed by the full native carry tree."""
from fractions import Fraction
import time
from .boundary import need,fixed_case,D,C0,N0,P
from .first_departure import roots

def minus(a):return (3*a-1)//2 if a%2 else a//2

def root_price_guard(N,root,e):
    f,delta,z=root['f'],root['delta'],root['z']
    pmax=f+e;qmax=(5*f+6*e)//10;length=pmax+qmax;h=max(0,-delta)
    bmax=(2**length-1)*3**pmax
    constant=3**pmax*abs(D-C0)+D*(z*2**length+bmax)
    need(N-h>constant.bit_length(),'price domination BEFORE any root or endpoint is pruned')
    need(N-h>(z*2**length+bmax).bit_length(),'all pre-reserve full endpoints stay positive')
    return constant.bit_length()

def odd_boundary_candidates(root,e):
    f,delta,z=root['f'],root['delta'],root['z'];h=max(0,-delta);c=2**(delta+h)*3**f
    pmax=f+e;Q=(5*f+6*e)//10
    while Q>=0 and 3**pmax*2**(36+h)<D*2**(pmax+Q)*c:Q-=1
    if root['kind']=='boundary':
        return dict(Q=Q,endpoint_bound=5,eligible=[dict(a=5,p=0,q=0,word='')],tested=0)
    if Q<0:return dict(Q=Q,endpoint_bound=0,eligible=[],tested=0)
    anchor,minimum=(20,20) if root['kind']=='exit20' else (14,9)
    K=Fraction(1)
    for b in range(minimum,minimum+Q):K*=Fraction(2*b-1,2*b-2)
    bound=1+(Fraction(z*2**(f+Q),3**f)*K).__floor__()
    eligible=[];tested=0
    for a in range(minimum+(minimum%2==0),bound+1,2):
        x=a;p=q=0;w='';seen=set();tested+=1
        while x!=anchor and x not in seen and p<=f and q<=Q:
            seen.add(x)
            if x%2:p+=1;w+='O';x=(3*x-1)//2
            else:q+=1;w+='E';x//=2
        if x==anchor and p==f and q<=Q:
            need(w[0]=='O','boundary is the f-th O')
            eligible.append(dict(a=a,p=p,q=q,word=w[::-1]))
    return dict(Q=Q,endpoint_bound=bound,eligible=eligible,tested=tested)

def carry_search(N,root,entry,e,Q,cap,deadline):
    f,q0=root['f'],entry['q'];delta=root['delta']+f+q0;z=entry['a']-1
    qmax=Q-q0
    if qmax<0:return dict(complete=True,hit=None,nodes=0)
    length=e+qmax;h=max(0,-delta);c=2**(delta+h)
    denoms=[3**p for p in range(e+2)];twos=[2**p for p in range(length+2)]
    cbound=3**e*abs(D-C0)+D*(z*2**length+(2**length-1)*3**e)
    need(N-h>cbound.bit_length(),'exact whole carry price')
    need(N+delta>(z*2**length+(2**length-1)*3**e).bit_length(),'positive actual full ranks')
    v=(pow(2,N+delta,denoms[-1])-z)%denoms[-1]
    stack=[(v,0,0,0,'')];nodes=0;hit=None;complete=True
    while stack:
        v,p,q,b,w=stack.pop();nodes+=1;u=twos[p+q];d=denoms[p]
        if nodes%8192==0 and (nodes>=cap or time.monotonic()>deadline):complete=False;break
        if (not w or w.endswith('O')) and v%3:
            L=d*2**(36+h)-D*u*c;K=d*(D-C0)+D*(z*u+b)
            if L>0 or (L==0 and K>0):
                hit=dict(word=w,p=p,q=q,L=L,K=K,b=b,u=u,denominator=d,
                         whole_residual_word=entry['word']+w,
                         source_clock=N+36,donor_clock=root['prefix_length']+len(entry['word'])+len(w),
                         total_inverse_odds=root['prefix_odds']+f+p)
                break
        if p==e or v%3==1:continue
        if denoms[e]*2**(36+h)<D*twos[e+q]*c:continue
        mod=denoms[e+1-p]
        if q<qmax:stack.append(((2*v-1)%mod,p,q+1,2*b+d,w+'E'))
        if v%3==0:stack.append(((2*v//3)%(mod//3),p+1,q,2*b,w+'O'))
    return dict(complete=complete and hit is None,hit=hit,nodes=nodes,unvisited=len(stack),
                endpoint=entry,delta=delta,z=z,qmax=qmax)

def first_test():
    # The endpoint estimate itself, at every native ordinary prefix.
    count=0
    for anchor,m in [(14,9),(20,20)]:
        stack=[(anchor,0,0,())]
        while stack:
            a,p,q,seen=stack.pop();count+=1
            need(a>=m and a not in seen,'transient ordinary path')
            K=Fraction(1)
            for b in range(m,m+q):K*=Fraction(2*b-1,2*b-2)
            need(a-1<=Fraction((anchor-1)*2**(p+q),3**p)*K,'finite endpoint bound')
            need(K*K<=Fraction(2*m+2*q-3,2*m-3),'telescoping square-root bound')
            if p+q==18:continue
            stack.append((2*a,p,q+1,seen+(a,)))
            if a%3==1:stack.append(((2*a+1)//3,p+1,q,seen+(a,)))
    return count

def decision(e,j=None):
    need(e>=1,'positive odd excess')
    j=fixed_case()['j'] if j is None else j
    N=N0+P*j;A=2*N//3+2
    need(N%6==0 and N>=10*e+3,'finite first-departure regime')
    rr=list(roots(N,A,e));rows=[];nodes=0;hit=None
    for root in rr:
        bits=root_price_guard(N,root,e)
        panel=odd_boundary_candidates(root,e);results=[]
        for entry in panel['eligible']:
            r=carry_search(N,root,entry,e,panel['Q'],10000000,float('inf'))
            nodes+=r['nodes'];results.append(r)
            if r['hit'] is not None:
                hit={'root':root,'entry':entry,'carry':r['hit']};break
            need(r['complete'],'a capped carry search is not an exclusion')
        rows.append({'root':root,'root_price_guard_bits':bits,'panel':panel,'carry_results':results})
        if hit is not None:break
    return dict(j=j,N=N,A=A,excess=e,total_roots=len(rr),visited_roots=len(rows),
                complete=hit is None and len(rows)==len(rr),hit=hit,rows=rows,nodes=nodes,
                ordinary_endpoints_tested=sum(r['panel']['tested'] for r in rows),
                eligible_endpoints=sum(len(r['panel']['eligible']) for r in rows),
                max_endpoint_bound=max(r['panel']['endpoint_bound'] for r in rows))
