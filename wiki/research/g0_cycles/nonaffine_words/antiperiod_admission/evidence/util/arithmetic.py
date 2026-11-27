"""Exact tests for ordinary admission and a concatenated anti-state repair.

The infinite exclusion uses the written logarithmic lower bound; this file
checks the algebra, all finite constants, literal rows and first-test words.
It does not infer an infinite theorem from a parameter search.
"""
from fractions import Fraction
from math import gcd

from construction import build, trans
from words import carry, conductor, need, phases, step, trace, decode


def quotient_numerator(v, w):
    return (12899 * 2**(v+w+11)
            + 112 * 3**(w+11) * 2**v + 3**(v+w+14))


def single_loop_tests():
    results = []
    for u, v, w in [(0,0,0), (0,0,4), (0,0,9), (1,0,5),
                     (2,1,6), (3,0,12), (10,0,17), (30,0,29),
                     (76,0,63)]:
        U, V = build(u, v, w)
        t, r = len(U), sum(U)
        H = 2**r - 3**t
        need(H > 0, 'positive sample determinant')
        F = quotient_numerator(v, w)
        N = carry(U) + 2**(r+1)
        expanded = (601*2**(2*u+v+w+20)
                    + 7*3**(w+8)*2**(2*u+v+13)
                    + 3**(v+w+11)*2**(2*u+9)
                    - 13*3**(u+v+w+11))
        need(N == expanded, 'four-term expanded source numerator')
        need(27*N - 13*H == 2**(2*u+9)*F,
             'exact quotient identity before reducing the conductor')
        q = conductor(U+V)
        need(q == H//gcd(H,F), 'entire conductor, including multiplicities')
        X = phases(U+V, q)
        J = F//gcd(H,F)
        need(27*X[0] - 13*q == 2**(2*u+9)*J,
             'integer quotient at native forcing')
        need(J > 0 and J % 2 and gcd(J,q) == 1, 'positive primitive seed')
        need(F < 11*3**(v+w+14), 'uniform numerator bound')
        half_target = decode(F, t, r)
        item = {'parameters':[u,v,w], 'half_counts':[t,r], 'forcing':q,
                'F':F, 'H':H, 'ordinary':F % H == 0,
                'seed':J, 'seed_over_forcing':str(Fraction(F,H)),
                'half_decoder':half_target}
        if len(U+V) < 100:
            tr = trace(J, q, cap=20000, big=q*2**512)
            item['basin'] = tr
            if tr['status'] == 'cycle':
                item['source_rank'] = [len(X),max(X)]
                item['target_rank'] = [len(tr['values']),max(tr['values'])]
                item['same_cycle'] = frozenset(tr['values']) == frozenset(X)
        results.append(item)
    return results


def paired_loop(u, v, w):
    U, V = build(u,v,w)
    return list(zip(U[3:-3],V[3:-3]))


def concatenate(params):
    rows = [(1,5),(1,1),(3,1)]
    for p in params:
        rows.extend(paired_loop(*p))
    rows.extend([(2,1),(1,1),(3,2)])
    st = (0,0,2)
    for i,(e,f) in enumerate(rows):
        st = trans(st,e,f)
        if i+1 < len(rows):
            need(st[:2] != (0,0), 'only the end can have equal half clocks')
    need(st == (0,0,-2), 'concatenated anti-closure')
    U = tuple(e for e,f in rows)
    V = tuple(f for e,f in rows)
    need(len(U) == len(V) and sum(U) == sum(V), 'actual equal halves')
    return U,V


def primitive_period(word):
    # Linear prefix-function computation, not a scan of every rotation.
    pi = [0]*len(word)
    for i in range(1,len(word)):
        j=pi[i-1]
        while j and word[i] != word[j]:
            j=pi[j-1]
        if word[i] == word[j]:
            j+=1
        pi[i]=j
    p=len(word)-pi[-1]
    return p if len(word)%p == 0 else len(word)


def all_half_cuts(word):
    t=len(word)//2
    r=sum(word)//2
    clock=sum(word[:t])
    cuts=[]
    for i in range(len(word)):
        if clock == r:
            cuts.append(i)
        clock += word[(i+t)%len(word)]-word[i]
    return cuts


def mixed_tests():
    results=[]
    for m,p,order in [(4,0,'sorted'), (232,35,'sorted'),
                       (232,35,'reverse'), (232,35,'shuffled')]:
        params=[(0,0,4)]*p + [(0,0,8)]*(m-p)
        if order == 'reverse':
            params.reverse()
        if order == 'shuffled':
            # An explicit reproducible ordering; no probabilistic conclusion.
            state=19
            for i in range(len(params)-1,0,-1):
                state=(1664525*state+1013904223) % 2**32
                j=state % (i+1)
                params[i],params[j]=params[j],params[i]
        U,V=concatenate(params)
        t,r=len(U),sum(U)
        need(t == 16*m-4*p+6 and r == 25*m-4*p+11, 'mixed counts')
        H,E=2**r-3**t,2**r+3**t
        need(H>0, 'mixed positive source')
        cu,cv=carry(U),carry(V)
        need(cv-cu == 2*E, 'mixed full antiperiod cancellation')
        S=U+V
        need(primitive_period(S) == 2*t, 'original primitive source period')
        need(all_half_cuts(S) == [0,t], 'all original equal-half cuts')
        q=conductor(S)
        need(q == H//gcd(H,cu+cv), 'mixed full conductor')
        X=phases(S,q)
        z=(X[0]+X[t])//4
        letters=[]
        for _ in range(3):
            z,e=step(z,q)
            letters.append(e)
        need(letters == [1,2,1] and z == X[3], 'mixed fold coalescence')
        total=cu+cv
        need(total % 8 == 4 and decode(total//4,t,r) is None,
             'mixed normalized half fold fails')
        # The first run has u=0 in every listed sample.
        numerator=27*(cu+2**(r+1))-13*H
        need(numerator % 512 == 0, 'mixed integer carry numerator')
        F=numerator//512
        need(q == H//gcd(H,F), 'mixed quotient full conductor')
        need((27*X[0]-13*q) % 512 == 0, 'mixed native quotient')
        J=(27*X[0]-13*q)//512
        need(J*q > 0 and J%2 and gcd(J,q) == 1, 'mixed positive primitive seed')
        need(J*H == q*F, 'mixed quotient value')
        need(step(J,q) == (X[t+4],1), 'quotient merges in one step')
        need(J != X[t+3], 'quotient differs from the cyclic predecessor')
        decoded=decode(F,t,r)
        if decoded is not None:
            Y=phases(decoded,q)
            need(Y[0] == J, 'decoded shorter target is literal')
        item={'blocks':m,'short_blocks':p,'order':order,
              'half_counts':[t,r], 'source_period':len(S),
              'conductor_bits':q.bit_length(),'ordinary':q == 1,
              'minimum_floor':min(X)//q, 'maximum_floor':max(X)//q,
              'quotient_floor':J//q, 'quotient_ge_one':F >= H,
              'half_decoder':decoded,
              'F_over_three_to_t_floor':F//3**t,
              'counts_minimum_lower_bound_floor':
                (3**(2*t)-2**(2*t))//(2**(2*r)-3**(2*t))}
        # A positive result from this decoder would be a new consumer. A
        # bounded basin first test is also retained; an unfinished trace is
        # unclassified, never an assertion of escape or nonreturn.
        tr=trace(J,q,cap=20000,big=q*2**512)
        item['basin_status']=tr['status']
        item['basin_steps']=tr.get('steps',tr.get('preperiod'))
        if tr['status'] == 'cycle':
            item['basin_period']=len(tr['values'])
            item['basin_same_source']=frozenset(tr['values']) == frozenset(X)
            item['basin_maximum_floor']=max(tr['values'])//q
            item['basin_lower_rank']=(len(tr['values']),max(tr['values'])) < (len(X),max(X))
        results.append(item)
        print(item,flush=True)
    return results


def large_floor_control():
    """Same construction, beyond both retained ordinary numerical floors."""
    m=1013
    params=[]
    for i in range(m):
        w=7+((i+1)*396//m-i*396//m)
        params.append((4 if i == 506 else 0,0,w))
    U,V=concatenate(params)
    t,r=len(U),sum(U)
    need((t,r) == (15601,24727), 'large control exact half counts')
    H,E=2**r-3**t,2**r+3**t
    need(H>0, 'large control positive determinant')
    cu,cv=carry(U),carry(V)
    need(cv-cu == 2*E, 'large control full antiperiod cancellation')
    S=U+V
    need(primitive_period(S) == 2*t, 'large control original period')
    need(all_half_cuts(S) == [0,t], 'large control all half cuts')
    q=conductor(S)
    need(q == H//gcd(H,cu+cv), 'large control full conductor')
    X=phases(S,q)
    need(min(X)>330750*q, 'large control escapes the retained minimum floor')
    fold=(X[0]+X[t])//4
    for e in (1,2,1):
        fold,actual=step(fold,q)
        need(actual == e, 'large control fold exact exponents')
    need(fold == X[3], 'large control fold merge')
    J=(27*X[0]-13*q)//512
    need(512*J == 27*X[0]-13*q, 'large control integer quotient')
    need(step(J,q) == (X[t+4],1), 'large control one-step quotient merge')
    F=(27*(cu+2**(r+1))-13*H)//512
    need(512*F == 27*(cu+2**(r+1))-13*H, 'large control quotient numerator')
    need(q == H//gcd(H,F), 'large control quotient conductor')
    need(F>H and F>3**t, 'large control escapes the small-numerator bound')
    need(decode(F,t,r) is None, 'large control quotient is not a half cycle')
    need((cu+cv)%8 == 4 and decode((cu+cv)//4,t,r) is None,
         'large control half-average decoder fails')
    result={'blocks':m,'long_blocks':396,'exceptional_u_index':506,
            'exceptional_u':4,'half_counts':[t,r], 'source_period':len(S),
            'conductor_bits':q.bit_length(),'ordinary':q == 1,
            'minimum_floor':min(X)//q,'maximum_floor':max(X)//q,
            'quotient_floor':J//q,'F_over_three_to_t_floor':F//3**t,
            'fold_merge_steps':3,'quotient_merge_steps':1}
    print(result,flush=True)
    return result


def run():
    need(51040585 < 11*3**14, 'numerator constant')
    need(3**200 > 121*3**28*400**28, 'exponential versus power at t=200')
    need(3*200**28 > 201**28, 'monotone induction step for every t>=200')
    rows=single_loop_tests()
    for row in rows:
        print({k:v for k,v in row.items() if k != 'basin'},flush=True)
    mixed=mixed_tests()
    large=large_floor_control()
    return {'single_loop':rows,'mixed':mixed,'large_floor_control':large,
            'tail_threshold':200}
