"""Complete inverse-even-budget recurrence on actual general GE entries.

This is a finite first test of reusing a cheap boundary with the original
price. It includes every partial inverse-O run. No finite test is universal.
"""
from functools import lru_cache
from itertools import product
from .cells import T, rank_data, word
from .common import need


WORDS = dict(A='1101110', B='1110110')


def native_residue(code):
    bits = ''.join(WORDS[c] for c in code)
    c, o = 0, 0
    for i, b in enumerate(map(int, bits)):
        if b:
            c = 3*c+(1 << i)
            o += 1
    modulus = 1 << len(bits)
    return (-c*pow(3**o, -1, modulus)) % modulus, modulus, bits


def solve(target, max_even=6):
    @lru_cache(None)
    def f(z, d):
        # The path string is the inverse word from z, in applied order.
        best = None
        chain, prefix = z, ''
        while True:
            if chain % 2:
                cand = (chain+1, chain, prefix)
                if best is None or cand < best:
                    best = cand
            if d:
                suffix = f(2*chain, d-1)
                if suffix is not None:
                    cand = suffix[0], suffix[1], prefix+'0'+suffix[2]
                    if best is None or cand < best:
                        best = cand
            if chain % 3 != 2:
                break
            chain = (2*chain-1)//3
            prefix += '1'
        return best
    result = [f(target, d) for d in range(max_even+1)]
    for d, row in enumerate(result):
        if row is None:
            continue
        Q, m, inverse = row
        need(inverse.count('0') <= d and m % 2 and (m+1) % 3,
             'minimum is attained at a canonical positive odd head')
        dw = word(m, len(inverse))
        need(dw.bits == inverse[::-1] and dw.value(m) == target,
             'complete native word replays at its physical clock')
        need(rank_data(m)['rank'] == Q, 'full canonical rank')
    return result, f.cache_info().currsize


def run():
    budget = 6
    counts = [0]*(budget+1)
    inputs = 0
    unpaid = []
    examples = {}
    max_states = 0
    for length in range(1, 5):
        for letters in product('AB', repeat=length):
            code = ''.join(letters)
            r, modulus, bits = native_residue(code)
            for h in range(27):
                n = r+modulus*h
                if n <= 1 or n % 3 == 2:
                    continue
                R = n+1
                need(word(n, len(bits)).bits == bits and rank_data(n)['rank'] == R,
                     'actual canonical original and prescribed native future')
                inputs += 1
                best = None
                x = n
                for t in range(len(bits)+1):
                    actual_rank = rank_data(x)['rank']
                    if actual_rank < R:
                        best = 0, t, actual_rank, x, ''
                        break
                    rows, state_count = solve(x, budget)
                    max_states = max(max_states, state_count)
                    for d, row in enumerate(rows):
                        if row is not None and row[0] < R:
                            cand = d, t, row[0], row[1], row[2]
                            if best is None or cand < best:
                                best = cand
                            break
                    if best is not None and best[0] == 0:
                        break
                    x = T(x)
                if best is None:
                    unpaid.append(dict(n=n, R=R, code=code, source_bits=bits,
                                       last_clock=len(bits)))
                else:
                    d, t, Q, m, inverse = best
                    counts[d] += 1
                    if str(d) not in examples:
                        examples[str(d)] = dict(n=n, R=R, code=code, t=t,
                                                q=len(inverse), Q=Q, donor=m,
                                                donor_word=inverse[::-1])
    out = dict(inputs=inputs, max_even=budget, paid_by_min_budget=counts,
               unpaid_count=len(unpaid), unpaid=unpaid, examples=examples,
               max_cached_states_per_cut=max_states)
    need(inputs == 540 and counts == [76,78,12,6,9,6,3]
         and len(unpaid) == 350, "exact general-entry finite budget and window census")
    return out
