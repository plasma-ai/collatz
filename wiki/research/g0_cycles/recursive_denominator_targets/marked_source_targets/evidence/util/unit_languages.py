"""Finite first test: products of at most three explicit S-unit factors.

Intermediate polynomials need not be word-shaped. All computations are integral;
global powers of theta, 2 and 3 are removed, because they do not change the
existence or cyclic word of a word-shaped companion.
"""
from checks import *


def imul(v,w):
    k=len(v)
    ans=[0]*k
    for i,x in enumerate(v):
        if not x: continue
        for j,y in enumerate(w):
            if y:
                q,r=divmod(i+j,k)
                ans[r]+=x*y*2**q
    return tuple(ans)


def unitcanon(v):
    k=len(v)
    val=min(k*((abs(x)&-abs(x)).bit_length()-1)+i for i,x in enumerate(v) if x)
    out=[0]*k
    for i,x in enumerate(v):
        q,r=divmod(i-val,k)
        if q>=0: out[r]+=x*2**q
        else:
            require(x%2**(-q)==0,'unit normalization exact')
            out[r]+=x//2**(-q)
    while all(x%3==0 for x in out):
        out=[x//3 for x in out]
    if next(x for x in out if x)<0:out=[-x for x in out]
    return tuple(out)


def monom(k,a,coef=1):
    q,r=divmod(a,k)
    out=[0]*k;out[r]=coef*2**q
    return out


def generators(k):
    gens=set()
    for a in range(1,3*k+1):
        g=gcd(a,k);m=k//g;ell=a//g
        for sign in (-1,1):
            norm=(1-(-sign)**m*2**ell)**g
            if strip(norm)!=1:continue
            v=monom(k,a,sign);v[0]+=1
            gens.add(unitcanon(v))
            inv=[0]*k
            for j in range(m):
                mm=monom(k,j*a,(-sign)**j)
                inv=[x+y for x,y in zip(inv,mm)]
            # (1+sign*theta^a)*inv is an S-smooth nonzero scalar.
            chk=imul(v,inv)
            require(chk[0] and not any(chk[1:]) and strip(chk[0])==1,'inverse factor')
            gens.add(unitcanon(inv))
    gens.discard((1,)+(0,)*(k-1))
    return gens


def decode(v,a):
    if all(x<0 for x in v):v=tuple(-x for x in v)
    if any(x<=0 for x in v):return None
    q=[];threes=[]
    for x in v:
        v2=(x&-x).bit_length()-1
        x>>=v2;v3=0
        while x%3==0:x//=3;v3+=1
        if x!=1:return None
        q.append(v2);threes.append(v3)
    if len(set(threes))!=1:return None
    k=len(v)
    ds=[k*q[(-a*i)%k]+(-a*i)%k for i in range(k)]
    w=tuple((ds[(i+1)%k]-ds[i]+a)//k for i in range(k))
    if min(w)<1:return None
    require(sum(w)==a,'decoded sum')
    return min(rots(w))


def main(kmax):
    rows=[]
    for k in range(3,kmax+1):
        a=next((a for a in range(k+1,2*k) if 2**a>3**k and gcd(a,k)==1),None)
        if a is None:continue
        d=2**a-3**k;e=a-k
        sources=[]
        for pos in combinations(range(k),e):
            w=[1]*k
            for i in pos:w[i]=2
            w=tuple(w)
            if w==min(rots(w)):
                v,_=alpha(w,True)
                sources.append((w,tuple(int(x) for x in v),gcd(numerator(w),d)))
        gens=generators(k)
        identity=(1,)+(0,)*(k-1)
        levels=[{identity}]
        seen={identity}
        for h in range(3):
            nxt={unitcanon(imul(u,v)) for u in levels[-1] for v in gens}-seen
            levels.append(nxt);seen|=nxt
        found={w:set() for w,_,_ in sources}
        first={};cs=[]
        for h in range(1,4):
            for w,v,g in sources:
                for u in levels[h]:
                    t=decode(imul(u,v),a)
                    if t is None or t==w:continue
                    require(gcd(numerator(t),d)==g,'full gcd preservation')
                    found[w].add(t)
                    first.setdefault((w,t),h)
            cs.append({'height':h,'unit_classes_cumulative':sum(len(s) for s in levels[:h+1]),
                       'sources_with_companion':sum(bool(ts) for ts in found.values()),
                       'sources_with_strict':sum(any(rank(t,g)<rank(w,g) for t in found[w])
                                                 for w,_,g in sources),
                       'sources_reaching_b1':sum(any(sum(x>1 for x in t)==1 for t in ts)
                                                for ts in found.values())})
        row={'K':k,'A':a,'binary_necklaces':len(sources),'generators':len(gens),'levels':cs,
             'companions':[{'w':w,'G':g,'targets':[{'t':t,'height':first[(w,t)]} for t in sorted(found[w])]}
                           for w,_,g in sources if found[w]]}
        rows.append(row)
        print(json.dumps({key:val for key,val in row.items() if key!='companions'}),flush=True)
        (HERE/'unit_languages.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__=='__main__':main(int(sys.argv[1]))
