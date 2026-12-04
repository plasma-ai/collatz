"""Finite all-eligible-odd-original, all-clock certificates for actual sources.

Each donor is followed to the literal 1--2 cycle. Odd parts enumerate every
canonical fiber with Q<R. At a checkpoint of rank >=R an even alias supplies
no extra meeting before reaching its odd part, so this is complete there.
"""
from .cells import T, rank_data, word
from .common import need


def orbit(n, cap=10000):
    xs, seen = [], set()
    while n not in seen and len(xs) < cap:
        seen.add(n)
        xs.append(n)
        n = T(n)
    need(n in (1, 2) and set(xs[-2:]) == {1, 2} and n == xs[-2],
         'literal positive orbit closes only at 1--2')
    return xs


def all_odd_heads(R):
    result = {}
    for rank in range(2, R, 2):
        if rank % 3 == 0:
            continue
        w, j = rank, 0
        while w % 2 == 0:
            w //= 2
            j += 1
        for a in range(1, j+1):
            m = 2**a*3**(j-a)*w-1
            need(m > 0 and m % 2 and rank_data(m)['rank'] == rank,
                 'entire positive odd canonical fiber')
            need(m not in result, 'canonical fibers are disjoint')
            result[m] = rank
    return result


def run():
    out = []
    for n in (603, 1371, 1627, 2139, 2395):
        R = rank_data(n)['rank']
        xs = orbit(n)
        ranks = [rank_data(x)['rank'] for x in xs]
        bits = ''.join(str(x % 2) for x in xs)
        prefix = 0
        for i in range(len(bits)):
            start = i-i % 7
            if not any(w.startswith(bits[start:i+1]) for w in ('1101110', '1110110')):
                break
            prefix = i+1
        donors = all_odd_heads(R)
        hits = {}
        max_clock = 0
        for m, Q in donors.items():
            ys = orbit(m)
            max_clock = max(max_clock, len(ys)-1)
            for q, y in enumerate(ys):
                witness = q, Q, m
                if y not in hits or witness < hits[y]:
                    hits[y] = witness
        first = next(t for t, x in enumerate(xs) if x in hits or ranks[t] < R)
        target = xs[first]
        if target in hits:
            q, Q, m = hits[target]
        else:
            q, Q, m = 0, ranks[first], target
        sw, dw = word(n, first), word(m, q)
        need(sw.value(n) == dw.value(m) == target, 'first meeting and physical clocks')
        need(Q == rank_data(m)['rank'] < R, 'unchanged original price')
        out.append(dict(n=n, R=R, native_ge_prefix=prefix,
                        native_ge_bits=bits[:prefix], first_payment=first,
                        first_rank_drop=next(t for t, rank in enumerate(ranks) if rank < R),
                        donor=m, Q=Q, q=q, target=target,
                        source_word=sw.bits, donor_word=dw.bits,
                        all_eligible_odd_heads=len(donors), max_donor_clock=max_clock,
                        prefix_values=xs[:first+1], prefix_ranks=ranks[:first+1]))
    first = out[0]
    need(first["n"] == 603 and first["all_eligible_odd_heads"] == 400
         and first["max_donor_clock"] == 91, "complete rank-604 donor census")
    need(first["native_ge_prefix"] == 12 and first["first_payment"] == 14,
         "no positive eligible donor at any source clock zero through thirteen")
    need(first["prefix_values"] == [603,905,1358,679,1019,1529,2294,1147,
                                    1721,2582,1291,1937,2906,1453,2180],
         "unchanged source603 complete prefix")
    need(first["prefix_ranks"] == [604,604,680,680,680,680,1148,1148,
                                   1148,1292,1292,1292,1454,1454,364],
         "complete odd-part and ternary normalization at every source clock")
    return out
