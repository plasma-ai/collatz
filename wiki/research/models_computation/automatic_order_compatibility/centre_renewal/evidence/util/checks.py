"""Exact counterexamples and finite first tests for the centre-return route.

Called by the shared evidence driver; outputs are disposable.
No finite search here certifies a universal Collatz assertion.
"""

from fractions import Fraction
from itertools import product
from math import gcd, lcm
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def step(x, multiplier=3, offset=1):
    return (multiplier*x+offset)//2 if x % 2 else x//2


def path(x, word, multiplier=3, offset=1):
    result = [x]
    for b in word:
        require(x > 1, ('halt', result, word))
        require(x % 2 == b, ('parity', result, word))
        x = step(x, multiplier, offset)
        result.append(x)
    return result


def affine(word, multiplier=3, offset=1):
    a, d, c = 1, 1, 0
    for b in word:
        if b:
            a *= multiplier
            c = multiplier*c + offset*d
        d *= 2
    return a, d, c


def v2(n):
    require(n != 0, 'zero valuation used')
    n = abs(n)
    return (n & -n).bit_length()-1


def centre_identity(x, word, m):
    a, d, c = affine(word)
    p = path(x, word)
    y = p[-1]
    q = 1 << m
    W = x % q
    require(y % q == W, 'not a return')
    centre = Fraction(c, d-a)
    tau = (centre-W)/q
    A, B = x//q, y//q
    require(Fraction(a*x+c, d) == y, 'affine endpoint')
    require((Fraction(x)-centre).denominator % 2, 'odd denominator')
    require(v2((Fraction(x)-centre).numerator) >= m+len(word), 'precision')
    require(B == tau+Fraction(a,d)*(A-tau), 'top identity')
    return dict(x=x, y=y, word=''.join(map(str,word)), m=m, W=W, A=A, B=B,
                a=a,d=d,c=c,centre=str(centre),path=p)


def corrections():
    x = 171
    word = []
    z = x
    for _ in range(27):
        word.append(z % 2)
        z = step(z)
    up = centre_identity(x, word, 2)
    require(up['y'] == 175 and up['a'] < up['d'], 'contracting up witness')
    require(Fraction(up['centre']) > up['y'], 'centre lies above both endpoints')

    # The shifts close an integral positive patched path, but the low words
    # W1=5, W2=0 at width three are not its actual boundary residues.
    p1 = path(87, (1,1,1))
    p2 = path(p1[-1]-5, (1,1,0,0,0))
    require(p1[-1] == 296 and p2[-1]+5 == 87, 'patched closure')
    require(min(p1+p2) >= 8, 'positive patched intermediates')
    require(87 % 8 != 5 and p2[0] % 8 != 0, 'missing low-word guard')
    patched = dict(m=3, claimed_low_values=[5,0],
                   actual_start_residues=[p1[0]%8,p2[0]%8],
                   actual_end_residues=[p1[-1]%8,p2[-1]%8],
                   paths=[p1,p2], shifts=[-5,5], fixed_point=87)

    a,d,c = affine((1,1,1,0))
    m=9; A=1; B=2; h=d*B-a*A; D=a-d
    require((pow(2,m,D)*h-c) % D == 0, 'correct congruence')
    require((pow(2,m+4,D)*h-c) % D != 0, 'extra factor counterexample')
    fixed = centre_identity(743,(1,1,1,0),m)
    mixed=[centre_identity(60,(0,0,1,1,1,1),2),
           centre_identity(84,(0,0,1,0,0,0),2)]
    require(mixed[0]['W']==mixed[1]['W']==0 and
            mixed[0]['a']>mixed[0]['d'] and mixed[1]['a']<mixed[1]['d'],
            'both centre types in the very same low context')
    return dict(contracting_up=up, missing_low_guard=patched,
                fixed_top_wrong_exponent=fixed,mixed_centres_same_word=mixed)


def group_tests():
    # Positional bit counts mod N and length mod pi give a representative
    # family of abelian transition invariants. The all-zero/all-one proof
    # works for arbitrary finite permutations, including nonabelian ones.
    rows=[]
    for pi in range(1,7):
        for N in range(1,7):
            m=pi*N
            while m<2:
                m+=pi*N
            zero=[0]*pi
            one=[sum(i%pi==j for i in range(m))%N for j in range(pi)]
            require(zero==one, ('abelian invariants', pi,N))
            q=1<<m
            down=path(2*q,(0,))
            up=path(2*q-1,(1,))
            require(down[-1]==q and up[-1]==3*q-1,'opposed top pair')
            rows.append(dict(pi=pi,N=N,m=m))
    # S_3 with generators a transposition and a 3-cycle.
    p0=(1,0,2); p1=(1,2,0); m=6
    def run(p):
        q=0
        for _ in range(m): q=p[q]
        return q
    require(run(p0)==run(p1)==0,'nonabelian example')
    return dict(abelian=rows, nonabelian=dict(p0=p0,p1=p1,m=m))


def enumerate_rays(max_length=20, max_depth=128):
    """Enumerate fixed-top rays and test common high suffixes.

    Iterating the congruence for m avoids computing multiplicative orders.
    Each retained endpoint is replayed by native guarded iteration.
    """
    rays=[[],[]]
    tested_words=0
    def visit(L, a, d, c, bits):
        nonlocal tested_words
        if L:
            choices=[]
            if 3*d <= 2*a < 4*d: choices.append((0,1,2))
            if d <= 2*a and 3*a < 2*d: choices.append((1,2,1))
            for direction,A,B in choices:
                tested_words+=1
                D=a-d; h=d*B-a*A; mod=abs(D)
                residue=4 % mod if mod!=1 else 0
                for m in range(2,max_depth+1):
                    if (residue*h-c)%mod == 0:
                        num=(1<<m)*h-c
                        require(num%D==0,'congruence arithmetic')
                        W=num//D
                        if 0<=W<1<<m:
                            row=centre_identity(W+(A<<m),bits,m)
                            rays[direction].append(row)
                    residue=2*residue%mod
        if L==max_length:return
        visit(L+1,a,d*2,c,bits+(0,))
        visit(L+1,a*3,d*2,c*3+d,bits+(1,))
    visit(0,1,1,0,())
    # Common high suffix of a low-first word = its most significant k bits,
    # retaining fixed-width zeros. Matched depths are an additional guard.
    matches={}
    cross_depth_matches={}
    observed_suffix_bins={}
    for k in range(1,17):
        observed_suffix_bins[str(k)]=[sorted({row['W']>>(row['m']-k)
                                      for row in family if row['m']>=k})
                                      for family in rays]
        up={}
        for row in rays[0]:
            if row['m']>=k:
                key=(row['m'],row['W']>>(row['m']-k))
                up.setdefault(key,row)
        for row in rays[1]:
            if row['m']>=k:
                key=(row['m'],row['W']>>(row['m']-k))
                if key in up:
                    matches[str(k)]={'up':up[key],'down':row}
                    break
        up_by_suffix={}
        for row in rays[0]:
            if row['m']>=k:
                up_by_suffix.setdefault(row['W']>>(row['m']-k),row)
        for row in rays[1]:
            if row['m']>=k:
                key=row['W']>>(row['m']-k)
                if key in up_by_suffix:
                    cross_depth_matches[str(k)]={'up':up_by_suffix[key],'down':row}
                    break
    return dict(max_length=max_length,max_depth=max_depth,
                tested_words=tested_words,ray_hits=[len(x) for x in rays],
                common_high_suffixes=matches,
                common_high_suffixes_cross_depth=cross_depth_matches,
                observed_suffix_bins=observed_suffix_bins)


def controls():
    rows=[]
    for a,b,x,word in [(3,-1,5,(1,1,0)),
                       (5,1,13,(1,1,1,0,0,0,0))]:
        p=path(x,word,a,b)
        A,D,C=affine(word,a,b)
        require(p[-1]==x and Fraction(C,D-A)==x,'literal control cycle')
        rows.append(dict(multiplier=a,offset=b,path=p,a=A,d=D,c=C))
    return rows


def slope_separation(bound=20):
    up=[];down=[]
    for L in range(1,bound+1):
        d=1<<L
        for K in range(L+1):
            a=3**K
            if 3*d<=2*a<4*d:
                up.append((L,K,Fraction(2*d-a,a-d)))
            if d<=2*a and 3*a<2*d:
                down.append((L,K,Fraction(2*a-d,d-a)))
    candidates=[]
    for L,K,t in up:
        for M,J,s in down:
            exact=Fraction(2**(L+M)-3**(K+J),
                           (3**K-2**L)*(2**M-3**J))
            require(t-s==exact and exact!=0,'slope separation identity')
            candidates.append((abs(exact),L,K,M,J,t,s))
    best=min(candidates)
    # Certify the stable four-high-bit bins for every possible carry of
    # these lengths/counts, not merely the retained finite ray hits.
    bins=[[],[]]
    safe_depth=2
    for direction,collection in enumerate((up,down)):
        for L,K,theta in collection:
            a,d=3**K,2**L
            maximum_carry=2**(L-K)*(a-2**K)
            C=Fraction(maximum_carry,abs(a-d))
            slot=(16*theta).__ceil__()-1 if direction==0 else (16*theta).__floor__()
            gap=theta-Fraction(slot,16) if direction==0 else Fraction(slot+1,16)-theta
            require(gap>0,'interior one-sided bin gap')
            M=2
            while C/(1<<M)>=gap:
                M+=1
            safe_depth=max(safe_depth,M)
            bins[direction].append(dict(L=L,K=K,bin=slot,safe_depth=M,
                                        max_centre_size=str(C)))
    require(not ({r['bin'] for r in bins[0]} & {r['bin'] for r in bins[1]}),
            'disjoint eventual four-bit bins')
    return dict(bound=bound,up_slopes=len(up),down_slopes=len(down),
                minimum_gap=str(best[0]),up_LK=best[1:3],down_LK=best[3:5],
                up_theta=str(best[5]),down_theta=str(best[6]),
                eventual_four_bit_bins=bins,safe_depth=safe_depth)


def merger_checks():
    rows=[]
    for n,dn,p,dp,u,v in [
        (1317690363,103079215104,950880807,74384733888,
         'OOEOOEOOEOEOOEOOEOOEOOEOOEOEOOOOEE','OOOEO'),
        (48127,25165824,48125,25165824,
         'OOOOOOOOOOEOOEEEOEEEO','OEEOOOOOOOEOOOEOEOOEE')]:
        left=tuple(int(b=='O') for b in u)
        right=tuple(int(b=='O') for b in v)
        branches=[]
        for x,dx,word in [(n,dn,left),(p,dp,right)]:
            a,d,c=affine(word)
            rho=Fraction(c,d-a)
            px=path(x,word)
            require(Fraction(a*x+c,d)==px[-1],'merger affine')
            require(Fraction(px[-1])-rho==Fraction(a,d)*(x-rho),
                    'general centre identity')
            # Exact affine parity invariant for the entire nonnegative
            # parameter progression, not merely three sampled members.
            increment=dx
            for z,b in zip(px[:-1],word):
                require(increment%2==0 and z%2==b,'uniform parity guard')
                increment=increment*(3 if b else 1)//2
            branches.append(dict(start=x,increment=dx,word=''.join(map(str,word)),
                                 end=px[-1],end_increment=increment,centre=str(rho),
                                 maximum_return_width=v2(px[-1]-x)))
        require(branches[0]['end']==branches[1]['end'] and
                branches[0]['end_increment']==branches[1]['end_increment'],
                'uniform merger')
        rows.append(branches)
    return rows


def all_depth_suffix_bound(rays):
    """Cover the unsearched depths by exact one-sided rational bounds."""
    rows=[]
    for k in range(4,17):
        possible=[set(x) for x in rays['observed_suffix_bins'][str(k)]]
        safe=2
        for L in range(1,21):
            d=1<<L
            for K in range(L+1):
                a=3**K;cmax=2**(L-K)*(a-2**K)
                for direction,eligible in [(0,3*d<=2*a<4*d),
                                            (1,d<=2*a and 3*a<2*d)]:
                    if not eligible:continue
                    theta=Fraction(2*d-a,a-d) if direction==0 else Fraction(2*a-d,d-a)
                    C=Fraction(cmax,abs(a-d))
                    slot=(theta*(1<<k)).__ceil__()-1 if direction==0 else (theta*(1<<k)).__floor__()
                    gap=theta-Fraction(slot,1<<k) if direction==0 else Fraction(slot+1,1<<k)-theta
                    require(gap>0,'stable suffix bin')
                    M=max(k,2)
                    while C/(1<<M)>=gap:M+=1
                    safe=max(safe,M)
                    possible[direction].add(slot)
        require(safe<=rays['max_depth'],'all transient depths were included')
        rows.append(dict(k=k,safe_depth=safe,
                         possible_up=sorted(possible[0]),possible_down=sorted(possible[1]),
                         intersection=sorted(possible[0]&possible[1])))
    return rows


def verify():
    report=dict(corrections=corrections(), group_tests=group_tests(),
                controls=controls(), slope_separation=slope_separation(),
                mergers=merger_checks(), rays=enumerate_rays())
    require(report['slope_separation']['safe_depth']<=report['rays']['max_depth'],
            'transient depths exhaustively searched')
    require('4' not in report['rays']['common_high_suffixes'],
            'finite transient four-bit suffix failure')
    report['all_depth_suffix_bound']=all_depth_suffix_bound(report['rays'])
    require(report['rays']['tested_words']==212853 and
            report['rays']['ray_hits']==[282,470],'stated finite ray enumeration')
    require('6' in report['rays']['common_high_suffixes_cross_depth'],
            'literal six-bit unequal-depth witness')
    require(all(not row['intersection'] for row in report['all_depth_suffix_bound']
                if row['k']>=7),'all-depth seven-bit ray-band separation')
    return report
