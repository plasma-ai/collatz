"""Source-bracket shooting followed by exact cyclic branch rectification.

No target is supplied. Every target is reconstructed from a probed source-gap
state, checked for legal word, full D divisibility, ordinary literal edges,
the complete canonical envelope, and strict original primitive ranks.
"""
from fractions import Fraction as F
from pathlib import Path
OWNER = Path(__file__).resolve().parents[1]
from util.arithmetic import profile,require,valuation,primitive_period
from util.cyclic_compatibility import envelope,solve


def dyadic_val(x):
    return valuation(x.numerator)-valuation(x.denominator)

def pow2(q):
    return F(1<<q) if q>=0 else F(1,1<<(-q))

def full_columns(R,q,d,alpha,next_R):
    """No modular truncation: check the zero carry above every finite column."""
    forcing=d*(1<<q); out=next_R*(1<<alpha)
    width=max(R.bit_length()+1,forcing.bit_length(),out.bit_length())+2
    carry=0
    for k in range(width):
        total=((R>>k)&1)+(0 if k==0 else ((R>>(k-1))&1))
        total+=((forcing>>k)&1)+carry
        require(total%2==((out>>k)&1),'every binary full-adder column')
        carry=total//2
    require(carry==0 and out>>width==0,'upper zero carry boundary')

def probe(alpha, d, z, caps):
    t=len(alpha); a=sum(alpha); D=(1<<a)-3**t
    path=[F(z)]; rawq=[]; cores=[]; ev=[]
    for i,e in enumerate(alpha):
        q=dyadic_val(path[-1]); rawq.append(q)
        core=path[-1]/pow2(q)
        require(core.denominator==1 and core>0 and core.numerator%2==1,'ordinary positive physical core')
        cores.append(int(core)); ev.append(valuation(3*int(core)+d))
        path.append((3*path[-1]+d*pow2(q))/(1<<e))
    b=min(rawq); q=[v-b for v in rawq]
    v=[alpha[i]+q[(i+1)%t]-q[i] for i in range(t)]
    result=dict(z=str(z),endpoint=str(path[-1]),displacement=str(path[-1]-z),rawq=rawq,q=q,v=v,
                legal=min(v)>=1,actual_exponents=ev,actual_cores=cores)
    if min(v)<1:return result
    require(min(q)==0 and max(q)<=a-t,'canonical finite height range')
    R=solve(alpha,[d*(1<<h) for h in q])
    E0=(1<<a)*(path[-1]-z)/D
    require(R[0]*pow2(b)-z==E0,'exact cyclic branch correction at probe scale')
    for i in range(t):
        Ai=sum(alpha[:i])
        require(R[i]*pow2(b)-path[i]==F(3**i,1<<Ai)*E0,'whole-phase correction')
    ordinary=all(r.denominator==1 for r in R)
    in_caps=all(1<=r<=c for r,c in zip(R,caps))
    N=D*R[0]
    require(N.denominator==1,'integer forcing numerator')
    require(int(N)%d==0,'literal forcing retained in numerator')
    result.update(R=[str(r) for r in R],N=int(N),unit_N=int(N)//d,
                  residue=int(N)%D,unit_residue=(int(N)//d)%D,
                  ordinary=ordinary,in_caps=in_caps)
    if ordinary:
        ys=[int(R[i])>>q[i] for i in range(t)]
        require(all(R[i]==ys[i]*(1<<q[i]) and ys[i]>0 and ys[i]%2 for i in range(t)),'all odd cores literal')
        for i in range(t):require(3*ys[i]+d==(ys[(i+1)%t]<<v[i]),'full ordinary adjacency and closure')
        for i in range(t):full_columns(int(R[i]),q[i],d,alpha[i],int(R[(i+1)%t]))
        pp=primitive_period(v)
        require(pp<=t<2*t and sum(v[:pp])<=a<2*a,'strict original ranks')
        require(in_caps,'canonical target inside complete envelope')
        result.update(odd=ys,primitive_odd=pp,primitive_shortcut=sum(v[:pp]))
    return result


def shooting(p,d,mode):
    t=p['t']; alpha=p['alpha'][:t]; caps=envelope(p,d)
    require(primitive_period(p['word'])==2*t and t%2==1 and len(set(p['H']))>1,
            'original primitive odd-half changing-height source')
    P=d*p['P'][0]; Q=d*p['Q'][0]
    require(P.denominator==Q.denominator==1,'actual ordinary paired source')
    lo,hi=sorted([int(P),int(Q)])
    cache={}; accepted={}
    def get(z):
        if z not in cache:
            r=probe(alpha,d,z,caps); cache[z]=r
            if r.get('ordinary'): accepted[tuple(r['v'])]=r
        return cache[z]
    def disp(z):return F(get(z)['displacement'])
    require(disp(lo)==hi-lo and disp(hi)==lo-hi,'actual exchanged bracket from both modes')
    trajectory=[]
    while hi-lo>1:
        if mode=='secant':
            # Chord root before rounding; the actual nonlinear path is always recomputed.
            a,b=disp(lo),disp(hi)
            raw=(lo*b-hi*a)/(b-a)
            mid=max(lo+1,min(hi-1,raw.numerator//raw.denominator))
        else:mid=(lo+hi)//2
        r=get(mid); delta=F(r['displacement']); trajectory.append((lo,hi,mid,str(delta)))
        if r.get('ordinary'):
            # Accepted fixed branch is a literal target even when not the probe itself.
            break
        if delta==0:break
        if delta>0:lo=mid
        else:hi=mid
    for z in [lo,hi]:get(z)
    return dict(mode=mode,probes=len(cache),last_bracket=[lo,hi],
                last_values=[get(lo),get(hi)],trajectory=trajectory,
                accepted=list(accepted.values()))
