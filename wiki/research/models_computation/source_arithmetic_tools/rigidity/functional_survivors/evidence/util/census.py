"""Complete bounded-source trees, with weighted counts before the cylinder ceiling."""
import json
from pathlib import Path
from common import require

BASE = Path(__file__).resolve().parents[1]


def tree(p, q, bound):
    # A node is the least source residue and its actual integral endpoint.
    level, n, qn, pn = [(0,0)], 0, 1, 1
    weighted, nodes = [], []
    while level:
        require(n<100, "bounded census must terminate within its explicit limit")
        count=sum(bound//qn if r==0 else max(0,(bound-r)//qn+1) for r,z in level)
        require(not weighted or count<=weighted[-1], "positive source counts decrease")
        weighted.append(count)
        nodes.append(len(level))
        inv=pow(pn,-1,q)
        nxt=[]
        for r,z in level:
            for digit in (0,1):
                lift=((-digit-z)*inv)%q
                rr=r+lift*qn
                if rr>bound or (rr==0 and qn*q>bound):
                    continue
                numerator=p*(z+lift*pn)+(p-q)*digit
                require(numerator%q==0, "complete lifted endpoint is integral")
                nxt.append((rr,numerator//q))
        if not nxt:
            require(qn>bound and all(r>0 for r,z in level), "final nodes are positive integers")
            return dict(longest=n, first_extinct=n+1, weighted_counts=weighted+[0],
                        node_counts=nodes+[0], final_count=len(level),
                        first_final_source=min(r for r,z in level))
        level=nxt
        qn*=q
        pn*=p
        n+=1
    raise ArithmeticError("empty initial census")


def run(quick=False):
    fixtures=json.loads((BASE/'assets/survivor_bounds.json').read_text())
    if quick:
        fixtures=fixtures[:3]
    results=[]
    for fixture in fixtures:
        p,q,bits=(fixture[key] for key in ('p','q','bits'))
        print(f"Checking complete source tree {p}/{q}, X=2^{bits}",flush=True)
        actual=tree(p,q,2**bits)
        for key in ('longest','final_count','first_final_source'):
            require(actual[key]==fixture[key], "bounded census witness "+key)
        start=fixture['first_exact_depth']
        require(actual['weighted_counts'][start:-1]==fixture['exact_tail_counts'],
                "complete late source counts")
        if (p,q,bits)==(9,8,63):
            require(actual['weighted_counts'][20]==2**23, "early weighted count differs from node count")
        results.append(dict(fixture=fixture,actual=actual))
    return results
