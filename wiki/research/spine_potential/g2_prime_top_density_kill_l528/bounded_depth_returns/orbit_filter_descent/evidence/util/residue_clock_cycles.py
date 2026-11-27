"""Exact offset-cycle first test for arbitrary clocks on the mod-19 cycle.

One round of eighteen depth-two inputs has length 54 and weight 36.
Every positive affine slope returns to itself, so the literal output
has exactly these totals, even when individual edge clocks change.
Any rational offset B/19 is then a periodic negative shortcut point.
This script exhausts its exact carry-derived numerator interval.
"""
import time



def run(q=19, length=54, weight=36):
    den = 3**weight - 2**length
    maximum_carry = 2**(length-weight) * (3**weight - 2**weight)
    minimum_carry = 3**weight - 2**weight
    lower = (q*minimum_carry + den-1)//den
    upper = q*maximum_carry//den
    if not 0 < lower <= upper:
        raise RuntimeError('positive exact periodic-offset interval')
    start = time.monotonic()
    # A completed component is marked 2, the current walk 1, unseen 0.
    seen = bytearray(upper+1)
    cycles = []
    for initial in range(lower, upper+1):
        if seen[initial]:
            continue
        trail = []
        x = initial
        while lower <= x <= upper and seen[x] == 0:
            seen[x] = 1
            trail.append(x)
            x = (3*x-q)//2 if x & 1 else x//2
        if lower <= x <= upper and seen[x] == 1:
            cycle = trail[trail.index(x):]
            odds = sum(z & 1 for z in cycle)
            if length % len(cycle) == 0 and odds*length == weight*len(cycle):
                pivot = cycle.index(min(cycle))
                cycle = cycle[pivot:]+cycle[:pivot]
                # Independently replay and check the affine cycle identity.
                carry = 0
                for k,z in enumerate(cycle):
                    nxt = (3*z-q)//2 if z&1 else z//2
                    if nxt != cycle[(k+1)%len(cycle)]:
                        raise RuntimeError('cycle replay')
                    if z&1:
                        carry = 3*carry+(1 << k)
                if (3**odds-2**len(cycle))*cycle[0] != q*carry:
                    raise RuntimeError('exact cycle carry')
                cycles.append(dict(numerators=cycle, period=len(cycle),
                                   odds=odds, integral=all(z%q==0 for z in cycle)))
        for z in trail:
            seen[z] = 2
    return dict(q=q,length=length,weight=weight,lower=lower,upper=upper,
                cycles=sorted(cycles,key=lambda x:x['numerators']),
                seconds=time.monotonic()-start)
