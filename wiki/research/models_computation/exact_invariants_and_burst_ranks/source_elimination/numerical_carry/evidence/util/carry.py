"""Exact carry-language checks and the complete resolved bank below27."""
from functools import lru_cache
from itertools import product

checks=0
def need(p,msg):
    global checks
    checks+=1
    if not p: raise RuntimeError(msg)

def step(x,a=3,d=1):
    return x//2 if x%2==0 else (a*x+d)//2

def word_map(word):
    a,b,d=1,0,1
    for letter in word:
        if letter=='O': a,b=3*a,3*b+d
        d*=2
    return a,b,d

def replay(x,word,a=3,d=1):
    for letter in word:
        need((letter=='O')==bool(x%2),'native word')
        x=step(x,a,d)
        need(x>0,'positive native intermediate')
    return x

def v2(x):
    return (x&-x).bit_length()-1

def resolved(n,a=3,d=1):
    seen={}; row=[]
    while n not in seen:
        need(len(row)<10000,'bounded exact trajectory replay did not resolve')
        seen[n]=len(row);row.append(n);n=step(n,a,d)
    return row,row[seen[n]:]

@lru_cache(None)
def carries(s,v):
    if s<0 or v<0 or v>s: return frozenset()
    if s==0: return frozenset({0})
    return carries(s-1,v)|frozenset(3*x+2**(s-1) for x in carries(s-1,v-1))

def ceildiv(x,y): return -((-x)//y)
def odd_interval(lo,hi):
    if lo%2==0: lo+=1
    if hi%2==0: hi-=1
    return lo,hi

def parse_interval(X,n,b,s,v):
    """Complete parser for a fixed b,s,v; no greedy branch choice."""
    cmax=n//2**b
    if cmax%2==0:cmax-=1
    H,M=2**s*X+3**v,3**(b+v)
    nodes=0
    def rec(l,k,h,m,lo,hi):
        nonlocal nodes
        nodes+=1
        if k<0 or k>l: return []
        bmin=3**k-2**k
        bmax=2**(l-k)*bmin
        lo,hi=odd_interval(max(lo,ceildiv(h-bmax,m)),min(hi,(h-bmin)//m))
        if lo>hi:return []
        if l==0:
            need(k==0 and h%m==0 and lo==hi==h//m,'terminal exact interval')
            return [(lo,'')]
        result=[(c,w+'E') for c,w in rec(l-1,k,h,m,lo,hi)]
        if k:
            need(m%3==0,'donor coefficient remains ternarily quarantined')
            if (h-2**(l-1))%3==0:
                result += [(c,w+'O') for c,w in rec(l-1,k-1,(h-2**(l-1))//3,m//3,lo,hi)]
        return result
    hits=rec(s,v,H,M,1,cmax)
    for c,w in hits:
        q=2**b*c-1
        need(0<q<n and c%2==1,'whole original price')
        need(replay(q,'O'*b+w)==X,'complete compressed donor witness')
        need(word_map(w)[1]==H-M*c,'ordinary carry convention')
    return hits,nodes

def inverse_words(X,depth):
    rows={X:''}
    for _ in range(depth):
        nxt={}
        for x,w in rows.items():
            nxt[2*x]='E'+w
            if x%3==2:nxt[(2*x-1)//3]='O'+w
        rows=nxt
    return rows

def check_parser():
    panels=0; hits=0
    for n in range(3,52,2):
        X=n
        for cut in range(4):
            for b in range(1,n.bit_length()):
                for s in range(7):
                    native=inverse_words(X,s)
                    for v in range(s+1):
                        got,_=parse_interval(X,n,b,s,v)
                        direct=[]
                        for Y,w in native.items():
                            if w.count('O')!=v or (Y+1)%3**b: continue
                            c=(Y+1)//3**b
                            if c>0 and c%2 and 0<2**b*c-1<n:
                                direct.append((c,w))
                        need(set(got)==set(direct),'interval parse equals separate actual inverse enumeration')
                        panels+=1;hits+=len(got)
            X=step(X)
    return {'panels':panels,'witnesses':hits}

def relaxed_failure():
    # All smaller originals have resolved paths, so this is an all-clock
    # exclusion at the selected source cuts, not an inverse-depth cutoff.
    bank=set();paths={}
    for q in range(1,27):
        path,cycle=resolved(q)
        need(set(cycle)=={1,2},'every smaller original in 1 component')
        bank.update(path);paths[q]=path
    X=27;prefix=[]
    while X not in bank:
        prefix.append(X);X=step(X)
    need(41 in prefix,'selected actual source cut precedes all bank mergers')
    # At fixed X=41, positive ordinary q=1 has b=1,c=1,Y=2.
    # s=2v gives arbitrarily large relaxed carry intervals, but no native word.
    rows=[]
    for v in range(10,41):
        s=2*v;B=2**s*41-2*3**v
        lower=3**v-2**v;upper=2**(s-v)*lower
        need(lower<=B<=upper,'relaxed carry interval contains affordable original')
        need((2**s*41+3**v-B)==3**(1+v),'full odd quotient/divisor and price')
        rows.append({'v':v,'s':s,'B':str(B),'lower_margin':str(B-lower),'upper_margin':str(upper-B)})
    # The first rows are also small enough for a complete independent language enumeration.
    need((2**20*41-2*3**10) not in carries(20,10),'exact language rejects relaxed candidate')
    return {'source':27,'cut_one':41,'all_smaller_bank_size':len(bank),
            'source_prefix_without_any_smaller_original':prefix,
            'first_merger':{'clock':len(prefix),'value':X},
            'all_small_paths':paths,'relaxed_rows':rows}

def controls():
    out=[]
    for a,d,n in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
        path,cycle=resolved(n,a,d)
        need(n in cycle and 1 not in cycle,'requested nontrivial full cycle')
        for x in cycle:need(step(x,a,d) in cycle,'full native control closure')
        # Generic inverse/affine endpoint arithmetic continues to exist here;
        # no total-admission inference is made from it.
        out.append({'a':a,'d':d,'start':n,'cycle':cycle})
    return out

def base_payer():
    # N=41 is the same affine original family and gives a small exact decoder calibration.
    # The actual giant t0 is separately verified symbolically by original-bank evidence.
    result=[]
    for N in [41,527,1013]:
        n=(512*2**N-1129)//729
        need((512*2**N-1129)%729==0,'family integrality')
        if n%9==4:
            q=(8*n-5)//9;b=v2(q+1);c=(q+1)//2**b
            need(replay(q,'OOE')==n and q<n,'original OOE clause')
            result.append({'N':N,'b':b,'c':str(c),'q':str(q),'n':str(n)})
    return result
