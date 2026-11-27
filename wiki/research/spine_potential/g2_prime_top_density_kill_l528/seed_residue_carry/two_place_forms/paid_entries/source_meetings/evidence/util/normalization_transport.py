"""Exact price normalization and the precise identical-prefix transport guard.

These statements require no GE acquisition. A copied prefix preserves the
relative merger gain iff both ordinary inverse histories exist. For k odd
steps, common divisibility is governed by v3(x-y). For a pair with y<x,
positivity rules out copying past the original's binary bit length.
"""

from exact_checks import require
from fractions import Fraction as F
from pathlib import Path
import json
import sys


def v_p(x,p):
    require(x != 0, str('x != 0'))
    k=0
    while x%p==0:x//=p;k+=1
    return k


def step(x,A=3,c=1):
    if x%2:return (A*x+c)//2
    return x//2


def odd(x):
    z=3*x+1;a=v_p(z,2)
    return z//2**a,a


def literal(x,w):
    for e in w:
        require(x > 0 and x % 2 == int(e), str('x > 0 and x % 2 == int(e)'))
        x=step(x)
    return x


def normalize(n,m,orig_L,comp_L,A=3,c=1):
    x=n;P=F(1);ow=[]
    for _ in range(orig_L):
        e=x%2;ow.append(str(e));P*=F(A if e else 1,2);x=step(x,A,c)
    y=m;Q=F(1);cw=[];states=[y];prices=[Q]
    for _ in range(comp_L):
        e=y%2;cw.append(str(e));Q*=F(A if e else 1,2);y=step(y,A,c)
        states.append(y);prices.append(Q)
    require(x == y and P >= 1 and (Q > P), str('x == y and P >= 1 and (Q > P)'))
    R=Q/P
    crossing=next(j for j in range(1,len(prices)) if prices[j]>=R)
    u=crossing-1
    Rn=R/prices[u]
    require(states[u] % 2 and prices[u] < R and (prices[u + 1] >= R), str('states[u] % 2 and prices[u] < R and (prices[u + 1] >= R)'))
    require(1 < Rn <= F(A, 2), str('1 < Rn <= F(A, 2)'))
    require(Q / prices[u] / P == Rn, str('Q / prices[u] / P == Rn'))
    return dict(n=n,m=m,common=x,original_price=str(P),full_ratio=str(R),
                normalized_m=states[u],discarded_competitor_steps=u,
                discarded_odd=cw[:u].count('1'),normalized_ratio=str(Rn),
                original_word=''.join(ow),competitor_word=''.join(cw),
                native_multiplier=A,offset=c)


# The owning main.py supplies data recomputed in this same invocation.
d=json.loads(Path(sys.argv[1]).read_text())
rows=[]
for z in d['complete_finite_maxima']['positive_branch_examples']:
    P=F(3**z['original_odd'],2**z['original_halvings'])
    if P<1:continue
    rows.append(normalize(z['n'],z['m'],z['original_halvings'],z['competitor_halvings']))
for z in d['mixed_family']+d['source_sibling_packets']:
    P=F(3**z['original_odd'],2**z['original_halvings'])
    if P>=1:
        rows.append(normalize(z['n'],z['m'],z['original_halvings'],z['competitor_halvings']))
unit=next(z for z in rows if z['n']==1567)
require(unit['normalized_m'] == 1055, str("unit['normalized_m'] == 1055"))
require(unit['normalized_ratio'] == str(F(3 ** 42, 2 ** 66)), str("unit['normalized_ratio'] == str(F(3 ** 42, 2 ** 66))"))

# The signed 5 cycle has an expanding multiplier but zero limiting Lambda.
# Normalizing a paid finite word does not exclude this actual control.
signed=normalize(5,5,0,3,3,-1)
require(signed['normalized_ratio'] == '9/8' and signed['normalized_m'] == 5, str("signed['normalized_ratio'] == '9/8' and signed['normalized_m'] == 5"))
quinary=normalize(13,5,0,1,5,1)
require(quinary['normalized_ratio'] == '5/2', str("quinary['normalized_ratio'] == '5/2'"))  # A ternary ceiling would be false.

# Identical-prefix guard, first on all unchanged entry histories.
CASES=(
    (12,2920730981538732438103,27692856713848722376095,(1,1,1,1,2)),
    (24,20127668544328291988181674056598127396565591,
     89355408946542630272314463647019585568685167,
     (1,1,1,2,1,2,1,2,1,1,1,2)),
    (36,174224152747756474283323988432649966342519024263431618650347791831,
     3716781925285471451377578419896532615307072517619874531207419559079,(1,1,2)),
)
transport=[];past_valuations=[]
for K,v,n,entry in CASES:
    x=36*v+31;y=32*v+27;k=len(entry);L=sum(entry)
    w=''.join('1'+'0'*(a-1) for a in entry)
    require(literal(n, w) == x and literal(y, '110') == x, str("literal(n, w) == x and literal(y, '110') == x"))
    B=2**L*x-3**k*n
    numerator=2**L*y-B
    guard=(x-y)%3**k==0
    require(guard == (numerator % 3 ** k == 0), str('guard == (numerator % 3 ** k == 0)'))
    require(not guard, str('not guard'))
    transport.append(dict(K=K,entry_odd=k,entry_length=L,
                          local_gain='9/8',difference_v3=v_p(x-y,3),
                          lift_integral=guard,candidate=str(F(numerator,3**k))))
    for J in range(1,K+1):
        residue=v%128
        require(residue in (18, 87), str('residue in (18, 87)'))
        epsilon=0 if residue==18 else 1
        v=(243*v+106+epsilon)//128
        expected=2 if epsilon==0 else 0
        require(v_p(v + 1, 3) == expected, str('v_p(v + 1, 3) == expected'))
        past_valuations.append(dict(K=K,J=J,epsilon=epsilon,difference_v3=expected))

# A unit-source packet allows some identical incoming words: the old
# nonunit-numerator obstruction is not a theorem about every pair.
x,y=1567,703;D=x-y
require(v_p(D, 3) == 3, str('v_p(D, 3) == 3'))
unit_lifts=[]
X,Y=x,y
for k in range(1,4):
    require(X % 3 == Y % 3 == 1, str('X % 3 == Y % 3 == 1'))
    X,Y=(4*X-1)//3,(4*Y-1)//3
    require(X - Y == F(4 ** k * D, 3 ** k), str('X - Y == F(4 ** k * D, 3 ** k)'))
    word='10'*k
    require(literal(X, word) == x and literal(Y, word) == y, str('literal(X, word) == x and literal(Y, word) == y'))
    # Prefix prices cancel exactly. The original prefix here contracts;
    # these lifts are not hypothetical-minimum counterexamples.
    unit_lifts.append(dict(k=k,original=X,competitor=Y,
                           common_incoming_word=word,price=str(F(3,4)**k),
                           relative_gain=str(F(3**43,2**67))))
require(X % 3 != Y % 3, str('X % 3 != Y % 3'))

# Bit-length obstruction, tested exhaustively on actual finite words.
# n-2**L has the identical L-bit word and remains negative. Its endpoint
# is x-3**k. Hence n<2**L => x<3**k, excluding 0<y<x congruent mod3**k.
bit_checks=0
for n in range(1,1024,2):
    x=n;w=[];k=0
    for L in range(1,25):
        e=x%2;w.append(e);k+=e;x=step(x)
        if n>=2**L:continue
        neg=n-2**L
        for bit in w:
            require(neg < 0 and neg % 2 == bit, str('neg < 0 and neg % 2 == bit'))
            neg=step(neg)
        require(neg == x - 3 ** k < 0, str('neg == x - 3 ** k < 0'))
        require(x < 3 ** k, str('x < 3 ** k'))
        bit_checks+=1

print(json.dumps(dict(normalizations=rows,unit_normalization=unit,
                     signed_zero_potential_control=signed,native_five_control=quinary,
                     inherited_prefix_transport=transport,noninitial_GE_difference=past_valuations,
                     unit_packet_identical_lifts=unit_lifts,bit_length_checks=bit_checks,
                     scope='Exact conditional reductions and literal finite tests; '
                           'no minimum-specific companion or merger cover is supplied.'),indent=2))
