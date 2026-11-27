"""Exact past obstruction and debt-correct half-turn tests.

A capped component is reported as incomplete, never as a certificate.
All stored inputs are explicit or reconstructed from the retained formulas.
"""
from collections import deque
from fractions import Fraction as F
from pathlib import Path
import json
import sys

BASE = Path(__file__).resolve().parents[3]
ROOT = BASE.parents[3]
sys.path.insert(0, str(BASE / 'evidence'))
sys.path.insert(0, str(BASE / 'fuel_packets/evidence/util'))
from util.order_grammar import edges, GO
from terminal import cylinder

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def component(seed, reverse=False, cap=50000):
    parents = {seed: None}
    depth = {seed: 0}
    todo = deque([seed])
    boundaries = []
    edgecount = 0
    while todo and len(parents) < cap:
        s = todo.popleft()
        if s[0] == 0:
            boundaries.append(s)
            continue
        for t, a, b in edges(s, reverse, True):
            edgecount += 1
            if t not in parents:
                parents[t] = (s, a, b)
                depth[t] = depth[s] + 1
                todo.append(t)
    return dict(complete=not todo, states=len(parents), edges=edgecount,
                min_debt=min(s[0] for s in parents),
                max_debt=max(s[0] for s in parents),
                max_depth=max(depth.values()), boundaries=boundaries), parents


def past_family():
    rows = []
    for m in range(129):
        d = 24*m + 8
        L = (5*2**d-73)//17
        seed = (d,L,1,0)
        pp = list(edges(seed, True, True))
        expected = (d+1, (18*2**d-103)//17, 0,3)
        require(pp == [(expected,1,2)], ('first predecessor',m,pp))
        require(list(edges(expected, True, True)) == [], ('second predecessor',m))
        require((4*expected[1]-1+2**(d+1)) % 3 == 2, ('mod3 obstruction',m))
        if m in (0,1,11,27,235,315):
            rows.append(dict(m=m,debt=d,max_past_rows=1))
    return dict(parameters_checked=129, symbolic_obstruction_mod3=2, examples=rows)


def restart_family():
    out = []
    for m in list(range(1,33)) + [43,59,75,91,107,123,235,315]:
        e = 24*m+3
        L = (3*2**e-143)//17
        require(17*L==3*2**e-143, ('integral seed',m))
        z, _ = component((e,L,0,0), True)
        out.append(dict(m=m,**z))
    return out


def restart_witness():
    X = 6363255944090077697
    Y = 2**51*X+397376437709153
    state = (51,397376437709153,0,0)
    start = (X,Y)
    trace = []
    for t in range(100):
        a = ((3*X+1) & -(3*X+1)).bit_length()-1
        b = ((3*Y+1) & -(3*Y+1)).bit_length()-1
        if (state[2],a) not in GO or (state[3],b) not in GO:
            return dict(accepted_rows=t, next_exponents=[a,b],
                        min_debt=min(row['d'] for row in trace),
                        sum_closed_cuts=[row['t'] for row in trace if row['weighted_sum_equal']],
                        endpoint_swap_cuts=[row['t'] for row in trace if row['swapped']],
                        start=[str(x) for x in start], trace=trace)
        nxt = [z for z,aa,bb in edges(state) if (aa,bb)==(a,b)]
        require(len(nxt)==1, ('unique native row',t))
        X,Y = (3*X+1)//2**a,(3*Y+1)//2**b
        state=nxt[0]
        require(Y==2**state[0]*X+state[1], ('carry',t))
        # True half-turn sum condition at initial debt d0=51:
        # S_end = 2**(-51)*S_start; clock endpoint must be -51.
        S=2**state[0]*X+Y
        trace.append(dict(t=t+1,d=state[0],a=a,b=b,
                          weighted_sum_equal=(2**51*S==2**51*start[0]+start[1]),
                          swapped=((X,Y)==start[::-1])))
    raise ArithmeticError('witness guard')


def main():
    sys.set_int_max_str_digits(0)
    result = dict(loss_family=past_family(), restart_family=restart_family(),
                  restart_witness=restart_witness())
    (OUT / 'closed_source_tests.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='restart_witness'},indent=2))
    z=result['restart_witness']
    print(json.dumps({k:v for k,v in z.items() if k!='trace'},indent=2))


if __name__=='__main__':
    main()
