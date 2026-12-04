"""Finite long-source test and proof-interface checks for shortened mismatch scan."""
from mpw_attack import *
from util.inverse import candidates
sys.set_int_max_str_digits(0)

def verify_short_catalogue():
    for w in [[1, 1, 3], [1, 2, 2], [1, 1, 1, 2, 3], [1, 1, 1, 3, 2], [2], [1, 1, 1, 1, 7]]:
        D, rr = word_data(w)
        a = rr.index(min(rr))
        A = sum(w)
        for strong in [False, True]:
            new = normalized(w, 30, strong=strong)['hits']
            old = []
            for n in range(2, 31):
                for h in candidates(w, n, [3 ** k for k in range(n + 1)]):
                    if h['rot'] == a and pinned(h['bits'], strong) and (2 ** n > 3 ** h['k']):
                        old.append((h['n'], h['k'], h['c'], h['q'], h['bits']))
            need(set(old) == {(h['n'], h['k'], h['c'], h['q'], h['bits']) for h in new if h['c'] < A or h['n'] < A}, "set(old) == {(h['n'], h['k'], h['c'], h['q'], h['bits']) for h in new if h['c'] < A or h['n'] < A}")
    return 'six complete sources, both pin conventions, lengths through 30'
