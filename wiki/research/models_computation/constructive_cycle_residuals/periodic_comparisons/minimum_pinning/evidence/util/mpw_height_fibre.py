"""Height-bounded return test for an exact complete period cofactor.
The test is finite and retains unresolved seeds; no global cycle conclusion.
"""
from mpw_attack import *
from math import gcd

def exact_bound(k, a, q):

    def allowed(n):
        return (3 * n + q) ** k >= 2 ** a * n ** k
    lo = 0
    hi = k * 2 ** a // 3 + 1
    need(not allowed(hi), 'not allowed(hi)')
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if allowed(mid):
            lo = mid
        else:
            hi = mid
    need(allowed(lo) and (not allowed(lo + 1)), 'allowed(lo) and (not allowed(lo + 1))')
    return lo

def first_return(n, q, limit=20000):
    x = n
    word = []
    seen = {}
    peak = n
    for t in range(limit):
        if x < n:
            return dict(kind='below', steps=t)
        if x in seen:
            start = seen[x]
            cyc = word[start:]
            return dict(kind='cycle', steps=t, initial_in_cycle=start == 0, cycle_word=cyc, cycle_K=len(cyc), cycle_A=sum(cyc), entry=x)
        seen[x] = t
        z = 3 * x + q
        e = v2(z)
        x = z // 2 ** e
        word.append(e)
        peak = max(peak, x)
        if x.bit_length() > 4096:
            return dict(kind='unresolved_size', steps=t + 1)
    return dict(kind='unresolved_time', steps=limit)

def test(k, a):
    q = 2 ** a - 3 ** k
    need(q > 0 and gcd(k, a) == 1, 'q > 0 and gcd(k, a) == 1')
    bound = exact_bound(k, a, q)
    count = Counter()
    cycles = []
    unknown = []
    maxsteps = 0
    for n in range(q + 2, bound + 1, 2):
        r = first_return(n, q)
        count[r['kind']] += 1
        maxsteps = max(maxsteps, r['steps'])
        if r['kind'] == 'cycle' and r['initial_in_cycle']:
            rec = dict(n=n, q=q, **r, matching_ratio=r['cycle_A'] * k == a * r['cycle_K'])
            cycles.append(rec)
            if rec['matching_ratio'] and rec['cycle_K'] != k:
                pass
        if r['kind'].startswith('unresolved'):
            unknown.append(dict(n=n, **r))
    return dict(k=k, a=a, q=q, bound=bound, counts=dict(count), max_steps=maxsteps, cycles=cycles, unresolved=unknown)
