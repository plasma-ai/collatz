"""Exact first-meeting factorization, independent of the GE language.

At original odd edge x -> X with exponent a, every different odd
predecessor is z=4**r*x+(4**r-1)/3, exponent b=a+2*r>=1.  If an
earlier ordinary m reaches z with multiplier G, its full merger wins
exactly when G>4**r*P, where P is the ENTIRE n -> x price.

The native-five factor is 16**r and z=16**r*x+(16**r-1)/5.  Negative
offset changes the additive term's sign, not the price.  All witnesses
are actual literal orbits, never free CRT replacements.
"""

from exact_checks import require
from fractions import Fraction as F
from functools import lru_cache
from time import monotonic
import json


def v2(x):
    require(x > 0, str('x > 0'))
    return (x&-x).bit_length()-1


def odd(x,A=3,c=1):
    y=A*x+c; a=v2(y)
    return y//2**a,a


def odd_path(n,horizon=1000,A=3,c=1):
    x=n; xs=[x]; costs=[0]; exps=[]
    for _ in range(horizon):
        x,a=odd(x,A,c)
        xs.append(x);exps.append(a);costs.append(costs[-1]+a)
        if x in xs[:-1]:break
    return xs,costs,exps


def first_meeting(n,m,horizon=1000,A=3,c=1):
    xs,costs,exps=odd_path(n,horizon,A,c)
    positions={}
    for j,x in enumerate(xs): positions.setdefault(x,j)
    y=m; B=0; k=0; previous=None; b=None
    seen=set()
    while y not in positions:
        require(y not in seen and k < horizon, str('no finite meeting in declared domain'))
        seen.add(y);previous=y;y,b=odd(y,A,c);B+=b;k+=1
    j=positions[y]
    Pj=F(A**j,2**costs[j]);Q=F(A**k,2**B);ratio=Q/Pj
    rec=dict(n=n,m=m,target=y,original_odd=j,competitor_odd=k,
             original_halvings=costs[j],competitor_halvings=B,ratio=str(ratio))
    if k==0:
        require(ratio == 1 / Pj, str('ratio == 1 / Pj'))
        return dict(rec,kind='original_forward_state')
    if j==0:
        return dict(rec,kind='direct_ancestor')
    ell={3:2,5:4}[A]
    a=exps[j-1]
    require((b - a) % ell == 0, str('(b - a) % ell == 0'))
    r=(b-a)//ell
    require(r != 0, str('the previous state would already have been a meeting'))
    scale=F(2)**(ell*r)
    z=scale*xs[j-1]+F(c,A)*(scale-1)
    require(z.denominator == 1 and z == previous and (b >= 1), str('z.denominator == 1 and z == previous and (b >= 1)'))
    prefix=F(A**(k-1),2**(B-b))
    original_prefix=F(A**(j-1),2**costs[j-1])
    threshold=scale*original_prefix
    require(prefix / threshold == ratio, str('prefix / threshold == ratio'))
    require((prefix > threshold) == (ratio > 1), str('(prefix > threshold) == (ratio > 1)'))
    if c==1 and ratio>1:
        # Positive additive forcing bounds the competing original source.
        require(m < z / threshold or (k == 1 and m == z and (m < z / threshold)), str('m < z / threshold or (k == 1 and m == z and (m < z / threshold))'))
    return dict(rec,kind='side_branch',branch=r,original_exponent=a,
                competitor_exponent=b,original_anchor=xs[j-1],sibling=int(z),
                earlier_gain=str(prefix),entire_prefix_price=str(original_prefix),
                required_earlier_gain=str(threshold))


start=monotonic()
fixtures=[
    (12,2920730981538732438103,27692856713848722376095,(1,1,1,1,2)),
    (24,20127668544328291988181674056598127396565591,
     89355408946542630272314463647019585568685167,
     (1,1,1,2,1,2,1,2,1,1,1,2)),
    (36,174224152747756474283323988432649966342519024263431618650347791831,
     3716781925285471451377578419896532615307072517619874531207419559079,(1,1,2)),
]
inherited=[];complete_histories=[]
for K,v,n,entry in fixtures:
    a=32*v+27;head=36*v+31
    xs,costs,exps=odd_path(n)
    require(xs[-2:] == [1, 1], str('the unchanged source is followed through its first 1'))
    complete_histories.append(dict(K=K,original=n,first_one_odd=len(xs)-2,
                                   first_one_shortcut=costs[-2]))
    require(tuple(exps[:len(entry)]) == entry and xs[len(entry)] == head, str('tuple(exps[:len(entry)]) == entry and xs[len(entry)] == head'))
    rec=first_meeting(n,a)
    require(rec['kind'] == 'original_forward_state', str("rec['kind'] == 'original_forward_state'"))
    require(F(rec['ratio']) < 1, str("F(rec['ratio']) < 1"))
    for J in (0,1,2,4,K//2,K):
        endpoint=xs[len(entry)+5*J]
        P=F(3**(len(entry)+5*J),2**costs[len(entry)+5*J])
        Q=F(9,8)*F(243,128)**J
        require(Q / P == F(rec['ratio']), str("Q / P == F(rec['ratio'])"))
        inherited.append(dict(rec,K=K,blocks_appended=J,endpoint=endpoint))

mixed=[]
for t in range(65):
    n=23328*t+7335;m=16384*t+5151
    rec=first_meeting(n,m)
    require(rec['kind'] == 'side_branch' and rec['branch'] == 1, str("rec['kind'] == 'side_branch' and rec['branch'] == 1"))
    require(rec['ratio'] == '729/512', str("rec['ratio'] == '729/512'"))
    require(rec['earlier_gain'] == '19683/2048', str("rec['earlier_gain'] == '19683/2048'"))
    require(rec['required_earlier_gain'] == '27/4', str("rec['required_earlier_gain'] == '27/4'"))
    mixed.append(rec)

# A source-local packet with no binary-tail assumption. Its first r reverse
# ones are integrated exactly; r is not a bounded horizon search.
packets=[]
for h in range(4,17):
    for u in range(1,32,2):
        if u%3==0: continue
        n=(3**h*u-1)//2
        if n%2==0:continue
        m=2**(h+1)*u-1
        rec=first_meeting(n,m)
        require(rec['kind'] == 'side_branch' and rec['branch'] == 1, str("rec['kind'] == 'side_branch' and rec['branch'] == 1"))
        require(rec['earlier_gain'] == str(F(3, 2) ** h), str("rec['earlier_gain'] == str(F(3, 2) ** h)"))
        require(rec['required_earlier_gain'] == '4', str("rec['required_earlier_gain'] == '4'"))
        require(F(rec['ratio']) == F(3 ** h, 2 ** (h + 2)) > 1, str("F(rec['ratio']) == F(3 ** h, 2 ** (h + 2)) > 1"))
        packets.append(rec)

# Complete finite inverse maxima on all odd endpoints <=N. Sources outside
# that set cannot beat the identity price because positive forcing gives
# Q*m<=endpoint. All retained sources are actually followed to 1.
N=20000
dist={1:0};edge={};all_odd=list(range(1,N+1,2))
for source in all_odd:
    todo=[];x=source;seen=set()
    while x not in dist:
        require(x not in seen and len(todo) < 2000, str('x not in seen and len(todo) < 2000'))
        seen.add(x);todo.append(x);y,a=odd(x);edge[x]=(y,a);x=y
    distance=dist[x]
    for x in reversed(todo):distance+=1;dist[x]=distance
best={x:(F(1),x) for x in all_odd}
for x in sorted(dist,key=lambda z:-dist[z]):
    if x==1 or x not in best:continue
    gain,source=best[x];y,a=edge[x]
    cand=gain*F(3,2**a)
    if y not in best or cand>best[y][0]:best[y]=(cand,source)
require(best[1] == (F(1), 1), str('best[1] == (F(1), 1)'))
classes={};examples={};branch_indices=set();resolved=0;escaped=0
positive_branch_examples=[]
for n in all_odd[1:]:
    x=n;P=F(1);j=0
    while True:
        if x>N:
            escaped+=1;break
        M,m=best[x]
        if M>P:
            rec=first_meeting(n,m)
            require(F(rec['ratio']) > 1, str((n, x, P, M, m, rec)))
            kind=rec['kind']
            if kind=='side_branch':
                branch_indices.add(rec['branch'])
                kind+='_'+str(rec['branch'])
                if rec['branch']>0:
                    positive_branch_examples.append(dict(rec,first_strict_odd_clock=j))
            classes[kind]=classes.get(kind,0)+1
            if kind not in examples:examples[kind]=dict(rec,first_strict_odd_clock=j)
            resolved+=1;break
        require(M == P or j == 0, str('M == P or j == 0'))
        if x==1:
            # A full 1 -> 1 cycle contracts. The identity at its endpoint wins.
            P*=F(3,4);j+=1
        else:
            x,a=edge[x];P*=F(3,2**a);j+=1
        require(j < 2000, str('j < 2000'))

# Native sibling identities on actual valuations, including negative r.
native=[]
for A,c in ((3,1),(3,-1),(5,1)):
    ell={3:2,5:4}[A];tests=0
    for x in range(1,1001,2):
        X,a=odd(x,A,c)
        for r in range(-10,6):
            b=a+ell*r
            if b<1:continue
            z=(2**b*X-c)//A
            require(A * z + c == 2 ** b * X and z > 0 and z % 2, str('A * z + c == 2 ** b * X and z > 0 and z % 2'))
            scale=F(2)**(ell*r)
            require(z == scale * x + F(c, A) * (scale - 1), str('z == scale * x + F(c, A) * (scale - 1)'))
            require(odd(z, A, c) == (X, b), str('odd(z, A, c) == (X, b)'))
            tests+=1
    native.append(dict(multiplier=A,offset=c,sibling_scale=2**ell,checks=tests))

# The first positive sibling is not an adequate domination rule, even for
# an original that is inverse-optimal before its first expanding edge.
require(best[2247] == (F(1), 2247), str('best[2247] == (F(1), 2247)'))
require(best[3371][0] > F(3, 2), str('best[3371][0] > F(3, 2)'))
first_sibling=4*2247+1
require(first_sibling <= N and best[first_sibling][0] <= 4, str('first_sibling <= N and best[first_sibling][0] <= 4'))
single_sibling_failure=dict(n=2247,next=3371,first_sibling=first_sibling,
    M_original=str(best[2247][0]),M_next=str(best[3371][0]),
    M_first_sibling=str(best[first_sibling][0]),
    best_first_sibling_source=best[first_sibling][1],
    second_sibling=16*2247+5,second_sibling_witness=first_meeting(2247,1819))

def shortcut_word(n,L):
    w=[]
    for _ in range(L):
        e=n%2;w.append(str(e));n=(3*n+1)//2 if e else n//2
    return ''.join(w),n

second_family=[]
base_word,_=shortcut_word(1819,53)
require(base_word.count('1') == 34, str("base_word.count('1') == 34"))
for t in range(33):
    n=2247+2*3**33*t;m=1819+2**53*t
    wn,X=shortcut_word(n,1);wm,Y=shortcut_word(m,53)
    require(wn == '1' and wm == base_word and (X == Y), str("wn == '1' and wm == base_word and (X == Y)"))
    require(F(3 ** 34, 2 ** 53) / F(3, 2) == F(3 ** 33, 2 ** 52) > 1, str('F(3 ** 34, 2 ** 53) / F(3, 2) == F(3 ** 33, 2 ** 52) > 1'))
    second_family.append(dict(n=n,m=m,common=X,ratio=str(F(3**33,2**52))))

# Completeness here comes from source height, not an inverse-depth, carry,
# exponent or price-bank cutoff. Every eligible ordinary source is run to
# a retained original state or to 1. This distinguishes an inadequate
# normalized odd-excess bank from an inadequate radius or carry box.
complete_normalized=[]
for n,last in ((1567,6),(2247,1)):
    xs,costs,exps=odd_path(n)
    xs=xs[:last+1];costs=costs[:last+1]
    positions={x:j for j,x in enumerate(xs)}
    source_cap=(xs[-1]*2**costs[-1]-1)//3**last
    all_paid=[];normalized=[]
    for m in range(1,source_cap+1,2):
        x=m;k=0;A=0
        while x not in positions and x!=1:
            x,a=edge[x];k+=1;A+=a
        if x not in positions:continue
        j=positions[x]
        R=F(3)**(k-j)/F(2)**(A-costs[j])
        if R<=1:continue
        rec=dict(m=m,original_odd=j,competitor_odd=k,h=k-j,d=A-costs[j],ratio=str(R))
        all_paid.append(rec)
        if R<=F(3,2):normalized.append(rec)
    require(normalized, str('normalized'))
    complete_normalized.append(dict(n=n,last_original_odd=last,
        source_cap=source_cap,all_paid=all_paid,normalized=normalized,
        least_absolute_odd_excess=min(abs(z['h']) for z in normalized)))
require(complete_normalized[0]['least_absolute_odd_excess'] == 42, str("complete_normalized[0]['least_absolute_odd_excess'] == 42"))
require(complete_normalized[1]['least_absolute_odd_excess'] == 31, str("complete_normalized[1]['least_absolute_odd_excess'] == 31"))
print(json.dumps(dict(inherited_witnesses=inherited,complete_original_histories=complete_histories,
                     mixed_family=mixed,
                     source_sibling_packets=packets,complete_finite_maxima=dict(
                         endpoint_limit=N,ordinary_odd_sources=len(all_odd),
                         literal_states=len(dist),resolved_before_leaving_domain=resolved,
                         left_domain_before_resolution=escaped,classes=classes,
                         branch_indices=sorted(branch_indices),examples=examples,
                         positive_branch_examples=positive_branch_examples),
                     single_sibling_failure=single_sibling_failure,
                     second_sibling_family=dict(competitor_word=base_word,cases=second_family),
                     complete_normalized_sources=complete_normalized,
                     native_controls=native,seconds=monotonic()-start,
                     scope='Exact factorization and finite calibration; no H2 coverage theorem.'),indent=2))
