"""Exact constant-slope, same-profile recodings of D23 with r future returns.

Every full r-return cylinder must map integrally; output on each input
return has the same length and odd count. No coefficient cutoff or solver.
This is a bounded-context theorem test, not an integer-orbit exclusion.
"""
from fractions import Fraction as F
from itertools import product

CS = {2: (5, 7, 10), 3: (19, 23, 29, 38)}
PIN = {2: 5, 3: 19}


def carry(word):
    c, a = 0, 0
    for i, b in enumerate(word):
        if b:
            c = 3*c + (1 << i)
            a += 1
    return c, a


def source_residue(state):
    word = tuple(b for d in state for b in (1,)*d+(0,))
    c, a = carry(word)
    mod = 1 << len(word)
    return (-c*pow(3**a, -1, mod)) % mod


def run(r):
    Q, P = 8**r, 9**r
    states = list(product((2, 3), repeat=r))
    index = {s:i for i,s in enumerate(states)}
    residues = [source_residue(s) % Q for s in states]
    # All states are reached from 2^r by appending their r symbols. The
    # r departing input returns are all depth 2. Output carries enumerate
    # the independent three legal zero positions in these r output blocks.
    possible = [0]
    for j in range(r):
        possible = [9*c + 8**j*b for c in possible for b in CS[2]]
    lookup = {c % Q:c for c in possible}
    if len(lookup) != 3**r:
        raise RuntimeError('fixed-count word carries must be distinct mod Q')
    edges = [(i, index[s[1:]+(d,)], s[0])
             for i,s in enumerate(states) for d in (2,3)]
    # Require self-loop identities early; all other edges are still checked.
    edges.sort(key=lambda e: e[0] != e[1])
    records=[]
    complete_domains=0
    integrality_candidates=[]
    for t in range(1,Q):
        for c0 in CS[2]:
            bs=[]
            for rr in residues:
                C=lookup.get((P*c0-t*(rr+5)) % Q)
                if C is None:
                    break
                bs.append(5*t+C-P*c0)
            else:
                complete_domains+=1
                integrality_candidates.append((t,c0))
                out=[]
                for i,j,d in edges:
                    co=(1 << (d+1))*bs[j]-3**d*bs[i]+t*PIN[d]
                    if co % Q or co//Q not in CS[d]:
                        break
                    out.append(co//Q)
                else:
                    records.append(dict(slope=str(F(t,Q)),
                                        beta=[str(F(b,Q)) for b in bs],
                                        output_carries=out))
    return dict(context=r, denominator=Q, states=states, edges=edges,
                complete_domains=complete_domains,
                integrality_candidates=integrality_candidates, records=records,
                complete=True)
