"""Exact formal bands, repeat witnesses and least paired finite realizers.

Meet-in-the-middle is exhaustive over the declared word lengths. It is
not an infinite nonstabilization proof. Complete selected positive histories
and signed/quinary controls are replayed literally.
"""
from bisect import bisect_left
from fractions import Fraction as F
from itertools import product
from math import gcd, log2
from .checks import require as need
from .words import valuation as v2

def half_sums(terms,mask):
    rows=[(0,0)]
    for j,t in enumerate(terms):
        bit=1<<j
        rows += [((v+t)&mask,w|bit) for v,w in rows]
    rows.sort()
    return rows


def least(k,p=243,q=128,c=106):
    modulus=q**k;mask=modulus-1
    need(q&(q-1)==0,'binary denominator')
    inv=pow(p,-1,modulus)
    base=(-c*((p**k-q**k)//(p-q))*pow(inv,k,modulus))&mask
    terms=[(-q**j*pow(inv,j+1,modulus))&mask for j in range(k)]
    split=k//2
    left=half_sums(terms[:split],mask)
    left=[((v+base)&mask,w) for v,w in left];left.sort()
    right=half_sums(terms[split:],mask)
    nums=[v for v,w in right]
    best=(left[0][0]+right[0][0],left[0][1]|(right[0][1]<<split))
    need(best[0]<modulus,'least unwrapped pair must not wrap')
    for a,w in left:
        j=bisect_left(nums,modulus-a)
        if j<len(right):
            value=a+right[j][0]-modulus
            if value<best[0]:best=value,w|(right[j][1]<<split)
    m,word=best
    cur=m
    states=[cur]
    for j in range(k):
        cur,rem=divmod(p*cur+c+((word>>j)&1),q)
        need(rem==0,'legal exact macro')
        states.append(cur)
    need(m>0,'strictly positive least realizer for these constants')
    # Count any further legal macros, using the unique legal epsilon.
    extra=0;tail=cur
    while extra<100:
        e=(-p*tail-c)%q
        if e not in (0,1):break
        tail=(p*tail+c+e)//q;extra+=1
    return dict(k=k,p=p,q=q,c=c,m=str(m),epsilon=''.join(str((word>>j)&1) for j in range(k)),
                log2m=log2(m),excess_over_6k=log2(m)-6*k,
                extra_legal=extra,terminal=str(cur),half_max=max(len(left),len(right)))


def brute(k,p,q,c):
    mod=q**k;inv=pow(p,-1,mod);best=None
    for w in range(1<<k):
        B=0
        for j in range(k):B=p*B+q**j*(c+((w>>j)&1))
        m=(-B*pow(inv,k,mod))%mod
        if best is None or m<best:best=m
    return best


def inspect(row):
    p,q,c=row['p'],row['q'],row['c'];word=list(map(int,row['epsilon']))
    n=int(row['m']);states=[n]
    for e in word:
        nxt,rem=divmod(p*states[-1]+c+e,q);need(rem==0,'macro integrality');states.append(nxt)
    repeat=None;imbalance=None
    k=len(word)
    for i in range(k):
        for j in range(i+1,k):
            for m in range(1,k-j+1):
                if word[i:i+m]==word[j:j+m]:
                    delta=states[j]-states[i]
                    need(delta>0 and delta%q**m==0,'same-window divisor')
                    slack=m*log2(q)-log2(delta)
                    if repeat is None or slack>repeat['slack']:repeat=dict(slack=slack,i=i,j=j,m=m)
                if m>=2 and word[i]!=word[j] and word[i+m-1]==word[i] and word[j+m-1]==word[j] and word[i+1:i+m-1]==word[j+1:j+m-1]:
                    d=word[j]-word[i];delta=states[j]-states[i]
                    need((p*delta+d)%q**(m-1)==0,'imbalance divisor')
                    slack=(m-1)*log2(q)-log2(abs(p*delta+d))
                    if imbalance is None or slack>imbalance['slack']:imbalance=dict(slack=slack,i=i,j=j,m=m)
    result=dict(k=k,p=p,c=c,repeat=repeat,imbalance=imbalance)
    if p==243 and c==106:
        source=36*n+31;x=source;literal=[]
        for e in word:
            w='1110110' if e==0 else '1101110'
            for bit in w:
                need(x%2==int(bit),'literal original parity')
                x=(3*x+1)//2 if x%2 else x//2
                literal.append(x)
        need(x==36*states[-1]+31,'literal endpoint coordinate')
        for tail_steps in range(100000):
            if x==1:break
            x=(3*x+1)//2 if x%2 else x//2
        else:raise RuntimeError('finite completion test exhausted')
        result.update(source=str(source),paired_steps=7*k,tail_steps_to_1=tail_steps,total_steps_to_1=7*k+tail_steps)
    return result


def band_tests():
    p, q = 243, 128
    lo, hi = F(106, 115), F(107, 115)
    need((q*lo+106)/p == lo and (q*hi+107)/p == hi, 'paired extreme tails')
    paired = []
    for length in range(7):
        endpoints = []
        for w in product((0, 1), repeat=length):
            left, right = lo, hi
            for e in reversed(w):
                left, right = (q*left+106+e)/p, (q*right+106+e)/p
            need(right-left == F(q,p)**length/115, 'paired context width')
            endpoints.append((left,right))
        paired.append(dict(length=length, contexts=len(endpoints), width=str(endpoints[0][1]-endpoints[0][0])))
    # Depth d unit-gap blocks in z=x+1 coordinates: z'=r_d*z+1/2.
    dlo, dhi = F(8,11), F(4)
    ratios = {2:F(9,8),3:F(27,16)}
    intervals={d:((dlo+F(1,2))/r,(dhi+F(1,2))/r) for d,r in ratios.items()}
    need(intervals[3][0]==dlo and intervals[2][1]==dhi, 'depth extrema')
    need(intervals[2][0] <= intervals[3][1], 'depth IFS covers whole interval')
    depth=[]
    for length in range(7):
        widths=[]
        for w in product((2,3), repeat=length):
            left,right=dlo,dhi
            for d in reversed(w):
                left,right=(left+F(1,2))/ratios[d],(right+F(1,2))/ratios[d]
            widths.append(right-left)
            # Every head of any concatenation is pd: within its own run
            # depth decreases, and later heads are >=3 bits away, max depth 3.
            tape=''.join('1'*d+'0' for d in w)
            heads=[]; t=0
            for d in w:heads.append((t,d));t+=d+1
            for t,d in heads:
                for s,e in heads:
                    if s>=t:need(3*e-2*(s-t)<=3*d,'pd at every block head')
        depth.append(dict(length=length, contexts=2**length, min_width=str(min(widths)),max_width=str(max(widths))))
    return dict(paired=paired,depth=depth,depth_intervals={str(d):list(map(str,v)) for d,v in intervals.items()})


def orbit(n, steps, a=3, b=1):
    xs=[n]; tape=[]; A=[1]; B=[0]
    for t in range(steps):
        bit=xs[-1]%2
        tape.append(bit)
        xs.append((a*xs[-1]+b)//2 if bit else xs[-1]//2)
        A.append(A[-1]*a**bit)
        B.append(a**bit*B[-1]+b*bit*(1<<t))
        need(A[-1]*n+B[-1] == (1<<(t+1))*xs[-1], 'original affine identity')
    return xs,tape,A,B


def row_record(A,B,M,n):
    if A==B==0:return dict(zero_pair=True)
    g=gcd(A,B);aa,bb=A//g,B//g
    precision=M-v2(g)
    value=aa*n+bb
    need(value==0 or v2(value)>=precision, 'primitive precision')
    H=abs(aa)+abs(bb)
    if value:
        need(abs(value)<=max(1,abs(n))*H, 'source bound')
        if precision>=0:
            need((1<<precision)<=abs(value), 'binary divisor lower bound')
            need((1<<precision)<=max(1,abs(n))*H, 'fixed source cap')
    return dict(A=str(aa),B=str(bb),M=precision,zero_pair=False,source_zero=value==0,
                surplus=precision-log2(H),content2=v2(g),valuation=None if not value else v2(value))



def repeats():
    out=[]
    for n,a,b,i,j,k,m,c,d in [(27,3,1,0,3,4,2,1,0),
                              (1410123943,3,1,13,37,87,3,2,3),
                              (7,5,1,2,5,6,2,2,-1),
                              (5,3,-1,0,3,6,2,1,1)]:
        xs,tape,A,B=orbit(n,k+m,a,b)
        need(tape[i:i+m]==tape[j:j+m]==tape[k:k+m], 'literal repeated windows')
        f=(A[j]*2**(k-j)-A[i]*2**(k-i),B[j]*2**(k-j)-B[i]*2**(k-i))
        g=(A[k]-A[j]*2**(k-j),B[k]-B[j]*2**(k-j))
        M=k+m
        need(f[0]*n+f[1]==2**k*(xs[j]-xs[i]) and
             g[0]*n+g[1]==2**k*(xs[k]-xs[j]), 'two exact repeat pullbacks')
        if n==27:
            content=gcd(*f,*g)
            ff=tuple(x//content for x in f);gg=tuple(x//content for x in g)
            need(ff==(2,10) and gg==(9,13) and M-v2(content)==6 and
                 ff[0]*gg[1]-ff[1]*gg[0]==-64, 'sharp common Smith factor')
        rec=row_record(c*f[0]+d*g[0],c*f[1]+d*g[1],M,n)
        if a==3 and b==-1:need(rec.get('zero_pair') or rec.get('source_zero'), 'signed cycle survives')
        out.append(dict(source=n,a=a,b=b,cuts=[i,j,k],m=m,coefficients=[c,d],image=rec))
    return out


def run():
    rows=[];completions=[]
    for p,c,K in [(243,106,36),(3125,880,24),(243,8,24)]:
        previous=0
        for k in range(1,K+1):
            row=least(k,p,128,c)
            need(int(row['m'])>previous and row['extra_legal']==0,
                 'strict finite minima and first failed following transition')
            previous=int(row['m'])
            if k<=9:need(int(row['m'])==brute(k,p,128,c), 'independent small least-seed enumeration')
            rows.append(row)
            if p==243 and c==106 and k in (12,18,24,30,36):completions.append(inspect(row))
    need([x['total_steps_to_1'] for x in completions]==[530,604,1189,1188,1544],
         'complete positive histories for selected least seeds')
    return dict(bands=band_tests(),repeat_witnesses=repeats(),least_seeds=rows,completions=completions)
