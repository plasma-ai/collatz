"""Finite ordinary high-event controls and exact normal-form checks."""
from fractions import Fraction as Q
from math import gcd, lcm
from pathlib import Path
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
CORE = ROOT / ('wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/'
    'sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/'
    'repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/util')
sys.path.insert(0, str(CORE))
from core import need, numerator as rho, v2, initial_pair, rational_source

def grid(S, W, B):
    large, small = Q(S + W, 2), Q(S - W, 2 * B)
    need(large.denominator == small.denominator == 1, 'ordinary inverse grid')
    large, small = int(large), int(small)
    need(large > 0 and small > 0 and large % 2 and small % 2,
         'positive odd original phases')
    return large, small

def check_step(old, new, letter, H, flip, f=1):
    l, s = old
    ll, ss = new
    el, es = (letter + H, letter - H) if flip else (letter, letter)
    need(v2(3*l+f) == el and v2(3*s+f) == es, 'exact physical exponents')
    actual = ((3*s+f)//(1 << es), (3*l+f)//(1 << el)) if flip else (
        (3*l+f)//(1 << el), (3*s+f)//(1 << es))
    need(actual == (ll, ss), 'physical source steps')

def adjacent_flags(H):
    """Two consecutive high events with actual forcing-one physical phases.

    Both normalized flags reverse, so the physical exponent words are
    (2H+1,1) and (1,2H+1). No crossing-seed reachability or closure.
    """
    B = 1 << H
    d = B-1
    while d % 3 == 0:
        d //= 3
    g = (B-1)//d
    A = H+1
    # Invert two signed difference transitions from an odd positive endpoint.
    z2 = max(1, (d+2)//3)
    if z2 % 2 == 0:
        z2 += 1
    z2_start = z2
    while True:
        if (d-2*B*z2) % 3 == 0:
            z1 = (d-2*B*z2)//3
            if (d-2*B*z1) % 3 == 0:
                z0 = (d-2*B*z1)//3
                if gcd(z0,d) == 1 and 3*z2 >= d:
                    break
        z2 += 2
        need(z2 <= z2_start+10000, 'adjacent flag residue cap')
    zs = [z0,z1,z2]
    # Choose final small phase odd so S2 = W2 + 2B*sigma2.
    # S0=(4B^2*S2-(B+1)*(3+2B))/9 must be integral with the grid.
    R, X = 3+2*B, 4*B*B
    sigma2 = 1
    while True:
        S2 = g*z2+2*B*sigma2
        if (X*S2-(B+1)*R) % 9 == 0:
            S0 = (X*S2-(B+1)*R)//9
            if S0 > abs(g*z0) and (S0-g*z0) % (4*B) == 2*B:
                break
        sigma2 += 2
        need(sigma2 < 10000,'ordinary grid residue cap')
    ss = [S0]
    pairs = [grid(S0,g*z0,B)]
    for j in range(2):
        numerator = 3*ss[-1]+B+1
        need(numerator % (2*B) == 0,'sum transition')
        ss.append(numerator//(2*B))
        pairs.append(grid(ss[-1],g*zs[j+1],B))
        check_step(pairs[-2],pairs[-1],A,H,True)
        need(v2(3*zs[j]-d) == A,'exact adjacent high valuation')
    need(all(Q(g*z,B-1).denominator == d for z in zs),'actual denominators')
    need(all(s < l < B*B*s for l,s in pairs),'positive closed-return cone')
    return dict(H=H,d=d,word=[A,A],flags=[0,1],z=zs,S=ss,pairs=pairs,
                inter_event_weight=A,seed_generated=False,closed_source=False)

def seed_reachable_grid():
    """All ordinary phases, both actual denominators, two seed-reachable highs.

    This keeps a fixed finite word and lets the ordinary sum grow. Thus it
    supplies no sum fixed point, odd reversal monodromy, or primitive source.
    """
    H, B, c, C = 7, 128, 127, 129
    prefix = [1,1,1,1,2,1,3,1,1,1,2,3,2,1,1,3,10]
    loop = [1,1,1,1,1,1,3,3,1,1,1,2,3,2,1,1,3,10]
    word = prefix+loop
    W = [31]
    for a in word:
        raw = 3*W[-1]-c
        need(v2(raw)==a,'same seed-generated exact word')
        W.append(raw//(1 << a))
    need(W[len(prefix)]==W[-1]==-1,'two visits to the negative return cut')
    need(W[len(prefix)-1]==W[-2]==-299,'two actual high inputs')
    A, N, R = sum(word), 3**len(word), rho(word)
    X = 1 << A
    sigma = (X-R)*pow(N,-1,2*X) % (2*X)
    while (2*B*sigma+31)%3 or (2*B*sigma+31)%43==0:
        sigma += 2*X
    # All parameters preserve the initial ternary and actual denominator grids.
    stride = 2*X*129
    fixtures = []
    D, M = (1 << 37)-3**18, (1 << 37)+3**18
    theta = Q(c*D,C*M)
    for parameter in (0,1,17):
        s0 = sigma+parameter*stride
        S = [2*B*s0+31]
        pairs = [grid(S[0],W[0],B)]
        for j,a in enumerate(word):
            raw = 3*S[-1]+C
            need(raw%(1 << a)==0,'integer sum step')
            S.append(raw//(1 << a))
            pairs.append(grid(S[-1],W[j+1],B))
            check_step(pairs[-2],pairs[-1],a,H,False)
        need(all(Q(w,c).denominator==c for w in W),'actual difference d=127')
        need(all(Q(s,C).denominator==43 for s in S),'actual sum delta=43')
        need(all(s < l < B*B*s for l,s in pairs),'positive closed-return cone')
        need(all(abs(w)<theta*s for w,s in zip(W,S)),'finite band inequality')
        start = len(prefix)
        need((1 << 37)<theta*S[start],'span below candidate band cap')
        fixtures.append(dict(parameter=parameter,S0=S[0],sigma0=s0,
                             S_between=S[start],S_end=S[-1],
                             cap=str(theta*S[start]),pairs=pairs))
    need(pow(2,H,43)==42 and pow(2,H,c)==1,'height orders')
    # Exact positive sum closure on the negative loop is instead S=C/c.
    loop_sum = Q(C*rho(loop),(1 << 37)-3**18)
    need(loop_sum==Q(C,c),'incompatible whole-sum fixed point')
    return dict(H=H,d=c,delta=43,seed=31,prefix=prefix,loop=loop,
                word=word,W=W,inter_high_weight=37,
                theta=str(theta),sum_fixed_point=str(loop_sum),
                sigma_stride=stride,fixtures=fixtures,
                source_scope='finite ordinary grid, seed reachable; no odd full source')

def controls():
    records=[]
    for p,f,start in ((3,-1,5),(3,-1,17),(3,1,-1),(3,1,-5),
                      (3,1,-17),(5,1,13),(5,1,17)):
        values=[];word=[];x=start
        while x not in values:
            values.append(x)
            a=v2(p*x+f);word.append(a);x=(p*x+f)//(1 << a)
            need(len(values)<100,'native control cap')
        need(x==start,'primitive native control closure')
        records.append(dict(p=p,f=f,start=start,K=len(word),A=sum(word),word=word))
    need((3*213+1)//128==5 and (3*35+1)//2==53,'local 213/35 transition')
    return records

def normal_forms():
    S, W, _, _ = initial_pair(3, [1, 4], {1})
    theta = Q(7 * (32 - 9), 9 * (32 + 9))
    need((S, W, theta) == (Q(45, 23), Q(35, 41), Q(161, 369)), 'one-reversal exact data')
    need(W == theta * S, 'unqualified strict band is false')
    H = 8
    gamma = [6, 6, 11, 6, 4, 2, 7, 9, 3, 5, 11]
    word, flags = gamma * 2, {2, 7, 10, 18, 21}
    _, _, ell, sigma = initial_pair(H, word, flags)
    f = lcm(ell.denominator, sigma.denominator)
    pairs, sums, differences = rational_source(H, word, flags, f=f)
    B, C, c = 1 << H, (1 << H) + 1, (1 << H) - 1
    X, Y = 1 << sum(word), 3**len(word)
    theta = Q(c * (X-Y), C * (X+Y))
    for i, a in enumerate(word):
        j = (i + 1) % len(word)
        old, new = grid(sums[i], differences[i], B), grid(sums[j], differences[j], B)
        check_step(old, new, a, H, i in flags, f)
        provisional = Q(3*old[1]+f, 1 << a)
        if i in flags:
            need(new[1] == sums[j]/B - provisional and new[0] == B*provisional,
                 'exact reflection on original ordinary phases')
        else:
            need(new[1] == provisional, 'exact ordinary unreflected phase')
        need(abs(differences[i]) < theta*sums[i], 'qualified strict band')
    return dict(equality={'H': 3, 'S': '45/23', 'W': '35/41', 'theta': '161/369'},
                mixed_columns=len(word), mixed_forcing=f)


def run():
    return dict(adjacent=[adjacent_flags(H) for H in (3, 5, 8, 21, 40)],
                seed=seed_reachable_grid(), normal_forms=normal_forms(), controls=controls())
