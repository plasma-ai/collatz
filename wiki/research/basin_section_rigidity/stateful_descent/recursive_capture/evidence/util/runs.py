"""Exact inverse queries with a budget of V runs, not individual divisions.

All strings of P and U, and all lengths of each V run, are retained.  The
height H_j=3**floor(log2(H_{j-1}+1))-1 is a proved finite inner bound.
Independent finite forward prefixes avoid enumerating that large bound.
"""
from functools import lru_cache
import json

def need(test, reason):
    if not test:
        raise RuntimeError(reason)

def S(x):
    return (3 * x + 1) // 2 if x % 2 else 3 * x // 4 if x % 4 == 0 else (x - 2) // 4

def odd_peak(B):
    need(B >= 0, 'nonnegative height')
    return 3 ** ((B + 1).bit_length() - 1) - 1

def H(n, k):
    h = n - 1
    for _ in range(k):
        h = odd_peak(h)
    return h

def forward_reserve(n, k):
    """Every prefix of a smaller owner with <=k maximal odd runs."""
    reserve = {}
    for m in range(n):
        x = m
        runs = 0
        previous_odd = False
        word = ''
        while True:
            reserve.setdefault(x, (m, word, runs))
            if x == 0:
                break
            odd = x % 2 == 1
            extra = int(odd and (not previous_odd))
            if runs + extra > k:
                break
            word += 'o' if odd else 'u' if x % 4 == 0 else 'p'
            runs += extra
            previous_odd = odd
            x = S(x)
            need(x <= H(n, k), ('proved run bound', n, k, m, x))
    return reserve

def inverse_query(n):

    @lru_cache(maxsize=None)
    def q(x, k):
        if x < n:
            return ''
        if k == 0 or x > H(n, k):
            return None
        z = x
        head = ''
        while z % 3 == 2:
            z = (2 * z - 1) // 3
            head += 'V'
            suffix = q(z, k - 1)
            if suffix is not None:
                return head + suffix
        for letter, z in [('P', 4 * x + 2)] + ([('U', 4 * x // 3)] if x % 3 == 0 else []):
            if z <= H(n, k):
                suffix = q(z, k)
                if suffix is not None:
                    return letter + suffix
        return None
    return q

def replay(x, word):
    runs = 0
    last = ''
    for c in word:
        if c == 'P':
            x = 4 * x + 2
        elif c == 'U':
            need(x % 3 == 0, ('U guard', x))
            x = 4 * x // 3
        else:
            need(x % 3 == 2, ('V guard', x))
            x = (2 * x - 1) // 3
            runs += last != 'V'
        last = c
    return (x, runs)
for B in range(1001):
    actual = 0
    for m in range(B + 1):
        x = m
        while x % 2:
            x = S(x)
        actual = max(actual, x)
    need(actual == odd_peak(B), ('sharp one-run height', B, actual))
comparisons = 0
for n in range(1, 36):
    q = inverse_query(n)
    for k in range(4):
        reserve = forward_reserve(n, k)
        for x in range(151):
            word = q(x, k)
            need((word is not None) == (x in reserve), ('query equivalence', n, k, x))
            if word is not None:
                endpoint, runs = replay(x, word)
                need(endpoint < n and runs <= k, ('query witness', n, k, x))
            comparisons += 1
required = []
for n, x in [(3, 5), (3, 6), (14, 303), (135136, 142961)]:
    if n > 1000:
        continue
    for k in range(20):
        reserve = forward_reserve(n, k)
        if x in reserve:
            m, w, r = reserve[x]
            required.append(dict(n=n, x=x, minimum_V_runs=k, owner=m, forward_word=w, height_bound=H(n, k)))
            break
    else:
        required.append(dict(n=n, x=x, not_found_through=19))
packets = 0
for q in (12, 60):
    for r in range(1, 81):
        n = q * 8 ** r - 3
        x = q * 9 ** r - 3
        m, k = replay(x, 'UV' * r)
        need(m == n and k == r, ('unchanged packet original', q, r))
        packets += 1
print(json.dumps(dict(sharp_height_tests=1001, complete_query_comparisons=comparisons, height_sequence_n13=[H(13, k) for k in range(7)], fixtures=required, packet_equality_checks=packets), indent=2))
