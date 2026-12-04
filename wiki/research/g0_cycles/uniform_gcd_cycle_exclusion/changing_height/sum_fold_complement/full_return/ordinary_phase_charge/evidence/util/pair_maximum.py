"""Exact pair-maximum tests; finite prefixes are not closed ordinary sources."""
from __future__ import annotations

from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from return_balance import need, rho, sj, v2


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


def power_gap():
    cases = []
    for n in range(2, 256):
        N = 3**n
        A = N.bit_length()
        need(((1 << A)-N)*(1 << n) > N, 'finite strict power separation')
        cases.append((n, A))
    need((1 << 256) > 720*256**14, 'power-gap tail base')
    need(257**14 < 2*256**14, 'power-gap tail induction')
    return dict(finite_cases=cases, tail_start=256,
                standing='Tail uses L328 with its published-Rhin provenance qualification.')


def local_terminal(H, word, u=1, denominator=None, positive_endpoint=False):
    """Two ordinary finite trajectories, actual height, doubled terminal.

    This deliberately starts outside a positive crossing-seed excursion.
    It constructs no full cycle and no original primitive source.
    """
    B = 1 << H
    c, C = B-1, B+1
    d = denominator or c
    if denominator is None:
        while d % 3 == 0:
            d //= 3
    need(c % d == 0 and gcd(d,6) == 1, 'actual three-free height divisor')
    g = c//d
    n, A = len(word), sum(word)
    N, X, R = 3**n, 1 << A, rho(word)
    alpha, Anext = word[-1], H+1
    need(alpha > H and u in (-1, 1), 'terminal fixture domain')
    v = d*R*pow(X*(1 << Anext), -1, N) % N
    if v % 2 == 0:
        v += N
    if positive_endpoint:
        v -= 2*N
    while True:
        vm, rem = divmod(d*R-X*(1 << Anext)*v, N)
        need(rem == 0, 'mean affine inverse')
        right_sign = vm > 0 if positive_endpoint else vm < 0
        if right_sign and all(gcd(z,d) == 1 for z in (vm,vm+X*u,vm-X*u)):
            break
        v += -2*N if positive_endpoint else 2*N
    if positive_endpoint:
        # This preserves all denominator gcds and the initial smaller phases.
        # It makes the reversed large trajectory's outgoing smaller phase large.
        v -= 2*N*d*(X+1)
        vm,rem=divmod(d*R-X*(1 << Anext)*v,N)
        need(rem == 0 and vm > 0,'positive endpoint family lift')
    m = g*vm
    signed_u = g*u
    delta = X*signed_u
    sout_res = C*R*pow(X, -1, N) % N
    k = (sout_res-N*signed_u)*pow(4*B, -1, N) % N
    Sout = N*signed_u + 4*B*k
    Sin, rem = divmod(X*Sout-C*R, N)
    need(rem == 0, 'sum affine inverse')
    increment = 4*B*X
    if Sin <= abs(m)+abs(delta):
        jumps = (abs(m)+abs(delta)-Sin)//increment+1
        Sin += jumps*increment
        Sout += jumps*4*B*N
    S, W0, W1 = Sin, m+delta, m-delta
    starts = [grid(S, W0, B), grid(S, W1, B)]
    M0 = max(pair[1] for pair in starts)
    states = []
    for j, a in enumerate(word):
        pair0, pair1 = grid(S, W0, B), grid(S, W1, B)
        states.append(dict(S=S, W=[W0, W1], pairs=[pair0, pair1]))
        flip = j == n-1
        ss = Q(3*S+C, 1 << a)
        w0 = Q(3*W0-c, 1 << a)
        w1 = Q((-1 if flip else 1)*(3*W1-c), 1 << a)
        need(ss.denominator == w0.denominator == w1.denominator == 1,
             'integer planes')
        S, W0, W1 = int(ss), int(w0), int(w1)
        check_step(pair0, grid(S, W0, B), a, H, False)
        check_step(pair1, grid(S, W1, B), a, H, flip)
    ends = [grid(S, W0, B), grid(S, W1, B)]
    states.append(dict(S=S, W=[W0, W1], pairs=ends))
    flat_phases=[x for state in states for pair in state['pairs'] for x in pair]
    M1 = max(pair[1] for pair in ends)
    need(S == Sout and (W0+W1)//2 == N*signed_u, 'actual outgoing mean')
    need((W0-W1)//2 == -(1 << Anext)*g*v, 'actual outgoing spread')
    need(v2(3*((states[-2]['W'][0]+states[-2]['W'][1])//2)-c)
         == alpha+Anext, 'doubled terminal clock')
    need(Q(m,c).denominator == d, 'actual incoming mean denominator')
    need(all(Q(w,c).denominator == d for st in states for w in st['W']),
         'same actual difference denominator for both physical rows')
    normal_input = starts[0][1]
    if not positive_endpoint:
        need(M1 == Q(N*normal_input+R, X), 'terminal maximum is normal-row phase')
    else:
        need(M1 == Q(N*starts[1][0]+R,B*X), 'positive terminal maximum is reversed-row phase')
        need(M1 > M0,'positive-high terminal defeats sign-free decrease')
    need(M0 >= (1 << (A-H))+1, 'actual row-spacing phase floor')
    need(R < 3**n*(1 << (A-alpha-n+1)), 'complete positive numerator bound')
    if N < X and not positive_endpoint:
        need((X-N)*(1 << n) > N, 'power-gap criterion on test')
        need(M1 < M0, 'contracting terminal strict ordinary decrease')
    elif N > X and u == -1 and not positive_endpoint:
        need(M1 > M0, 'expanding terminal strict increase')
    return dict(H=H, word=word, u=u, n=n, A=A, N=N, X=X, R=R,
                incoming_mean=m, incoming_spread=delta, next_A=Anext,
                terminal_odd=v, actual_mean_den=d, scaling=g,
                gain=str(Q(N,X)), M_in=M0, M_out=M1,
                normal_input=normal_input, loss=M0-M1, states=states,
                provisional_mean_positive=positive_endpoint,
                distinct_listed_phases=len(set(flat_phases)) == len(flat_phases),
                seed_generated=False, closed_source=False)


def common_reset(H):
    B = 1 << H
    d = B-1
    r, s = (B-5)//9, 1
    word = [1, H+1]
    A, N = sum(word), 9
    X = 1 << A
    k, rem = divmod(N*r+(1 << (A-H))*s, d)
    need(rem == 0, 'common reset affine constant')
    y = (X-k)*pow(N, -1, 2*X) % (2*X)
    spread = 2*X
    while y <= spread:
        y += 2*X
    delta = 2*B*spread
    S = 2*B*y+r
    W = [r+delta, r-delta]
    M0 = max(grid(S,w,B)[1] for w in W)
    snapshots = []
    for j,a in enumerate(word):
        pairs = [grid(S,w,B) for w in W]
        snapshots.append(dict(S=S,W=W,pairs=pairs))
        Sout = (3*S+B+1)//(1 << a)
        Wout = [(-1 if j == len(word)-1 else 1)*(3*w-d)//(1 << a) for w in W]
        for old,w in zip(pairs,Wout):
            check_step(old,grid(Sout,w,B),a,H,j == len(word)-1)
        S,W = Sout,Wout
    M1 = max(grid(S,w,B)[1] for w in W)
    snapshots.append(dict(S=S,W=W,pairs=[grid(S,w,B) for w in W]))
    need(M1 < M0 and M0-M1 >= 2,'strict common pair-maximum decrease')
    return dict(H=H, r=r, s=s, word=word, M_in=M0, M_out=M1,
                loss=M0-M1, states=snapshots, closed_source=False)


def changed_forcing_seam():
    from complete_source import one
    spec = json.loads((HERE.parent/'assets/mixed_source.json').read_text())
    old = spec['row']
    row = one(old['H'],old['k'],old['gamma'],set(old['rev']))
    B=1 << row['H']; n=len(row['gamma']);t=n*row['k'];base=spec['group']['start']
    ur,vr=spec['pair']
    def values(j):
        S=Q(row['S'][(base+j)%t])
        W=[row['W'][(base+j+r*n)%t] for r in (ur,vr)]
        pairs=[grid(S,w,B) for w in W]
        return dict(S=int(S),W=W,pairs=pairs,M=max(p[1] for p in pairs))
    records=[]
    for event in spec['resets']:
        j0,j1=event['start'],event['end']+1
        before,after=values(j0),values(j1)
        records.append(dict(kind='common',j0=j0,j1=j1,before=before,after=after,
                            loss=before['M']-after['M']))
    j0,j1=spec['start'],spec['end']+1
    before,after=values(j0),values(j1)
    word=[row['gamma'][(base+j)%n] for j in range(j0,j1)]
    R=rho(word);N=3**len(word);X=1 << sum(word)
    normal=[r for r in (ur,vr) if (base+j1-1+r*n)%t not in row['rev']]
    need(len(normal)==1,'one physical normal terminal row')
    normal_input=before['pairs'][(ur,vr).index(normal[0])][1]
    need(after['M']==Q(N*normal_input+row['f']*R,X),'complete terminal pair maximum')
    need(after['M']>before['M'] and N<X,'changed-forcing contracting-tail increase')
    records.append(dict(kind='terminal',j0=j0,j1=j1,before=before,after=after,
                        loss=before['M']-after['M'],word=word,gain=str(Q(N,X)),
                        normal_input=normal_input))
    need(sum(x['loss'] for x in records)==0,'complete maximum charge closure')
    beta=row['gamma']*row['k'];A=sum(beta);N=3**len(beta);X=1 << A
    P,K=rho(beta),sj(beta,set(row['rev']));D,M=X-N,X+N
    need(D*Q(row['S'][0])==row['f']*(B+1)*P,'same complete unsigned conductor')
    need(M*row['W'][0]==row['f']*(B-1)*K,'same complete signed conductor')
    groups=[]
    for cut in row['pairs'][0]['cuts']:
        a=cut['start'];length=cut['N'];word=[]
        first=None; last=None;high_signs=[]
        for off in range(length):
            ix=(a+off)%t
            inds=[(ix+r*n)%t for r in (ur,vr)]
            W=[row['W'][j] for j in inds]
            S=Q(row['S'][ix]); y=[grid(S,w,B)[1] for w in W]
            nxt=[(j+1)%t for j in inds]
            yn=[grid(Q(row['S'][(ix+1)%t]),row['W'][j],B)[1] for j in nxt]
            letter=row['gamma'][ix%n];word.append(letter)
            raw=3*(W[0]+W[1])//2-row['f']*(B-1)
            flags=[j in row['rev'] for j in inds]
            if any(flags):
                need(raw < 0,'complete-control high provisional mean negative')
                high_signs.append(dict(column=ix,flags=flags,provisional_numerator=raw))
            need(max(yn)<=Q(3*max(y)+row['f'],1 << letter),
                 'columnwise maximum domination')
            if first is None:
                first=max(y)
            last=max(yn)
        Xg,Ng=1 << sum(word),3**len(word)
        need(last<=Q(Ng*first+row['f']*rho(word),Xg),'full mixed group domination')
        need(last==first,'full-group physical row swap')
        groups.append(dict(start=a,word=word,gain=str(Q(Ng,Xg)),M_in=first,M_out=last,
                           high_columns=high_signs))
    return dict(H=row['H'],f=row['f'],gamma=row['gamma'],rev=row['rev'],records=records,
                P=P,K=K,D=D,M=M,groups=groups,
                actual_height=False,forcing_one=False)
