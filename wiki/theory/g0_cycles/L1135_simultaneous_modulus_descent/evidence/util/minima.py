"""Complete pair-first and state-first four-sum minima."""
from fractions import Fraction
from transfer import tables

def minimum(values, delta, a, b):
    modulus = 2**a * 3**b
    table = tables(values, delta, modulus)
    eligible = ((left[0] + table[-r % modulus][0],
                 tuple(sorted(left[1:] + table[-r % modulus][1:])))
                for r, left in table.items() if -r % modulus in table)
    result = min(eligible, default=None)
    if result is None:
        return None
    n, ids = result
    return Fraction(n, modulus * delta), ids

def minimum_small(rs, d, m):
    inv = pow(d,-1,m)
    states = {}
    for i,x in enumerate(rs):
        r = x*inv % m
        if r not in states or x < states[r][0]:
            states[r] = x,i
    pairs = {}
    for r,(x,i) in states.items():
        for s,(y,j) in states.items():
            residue = (r+s)%m
            if residue not in pairs or x+y < pairs[residue][0]:
                pairs[residue] = x+y,i,j
    result = min(((x[0]+pairs[-r%m][0],tuple(sorted(x[1:]+pairs[-r%m][1:])))
                  for r,x in pairs.items() if -r%m in pairs),default=None)
    return None if result is None else (Fraction(result[0],m*d),result[1])

def minimum_below(pairs,modulus,limit=None):
    table={}
    cap=None if limit is None else limit-pairs[0][0]
    for n,i,j in pairs:
        if cap is not None and n>=cap:
            break
        r=n%modulus
        if r not in table:
            table[r]=n,i,j
    best=None
    for r,left in table.items():
        right=table.get(-r%modulus)
        if right is None:
            continue
        n=left[0]+right[0]
        if limit is not None and n>=limit:
            continue
        value=(n,tuple(sorted(left[1:]+right[1:])))
        if best is None or value<best:
            best=value
    return best
