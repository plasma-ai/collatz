"""Actual source families whose paid head has one odd step left, but whose
source makes an unbounded odd departure before the head certificate expires.
No source convergence or nonconvergence is assumed.
"""
from .common import require
from .progression_return import A_TO_C, A_TO_B, WORDS, end
from .common import normalize

def log4(target, K):
    e = 0
    for j in range(1, K):
        mod = 3 ** (j + 1)
        old = 3 ** (j - 1)
        candidates = [e + t * old for t in range(3) if pow(4, e + t * old, mod) == target % mod]
        require(len(candidates) == 1, 'len(candidates) == 1')
        e = candidates[0]
    require(pow(4, e, 3 ** K) == target % 3 ** K, 'pow(4, e, 3 ** K) == target % 3 ** K')
    return e

def construct(a, r, branch, lift=0):
    eps = branch == 'EO'
    K = r + eps + 6
    mod = 3 ** K
    target = (1 + 3 ** (r + eps + 1) * (A_TO_B[a] + 1) * pow(1 << r, -1, mod)) % mod
    period = 2 * 3 ** (K - 1)
    b = 2 * log4(target, K) - 2
    while b < 2:
        b += period
    b += period * lift
    num = (1 << b + 2) - 1
    den = 3 ** (r + eps + 1)
    require(num % den == 0, 'num % den == 0')
    w = num // den
    m = (1 << r) * w - 1
    require(m % 243 == A_TO_B[a], 'm % 243 == A_TO_B[a]')
    n = (256 * m - A_TO_C[a]) // 243
    R = normalize(m)
    u = ((1 << b) - 1) // 3
    require(R['r'] == r and R['W'][-2:] == branch and (R['u'] == u), "R['r'] == r and R['W'][-2:] == branch and (R['u'] == u)")
    require(end(u, 'O' + 'E' * (b - 1)) == 1 and end(m, R['W'] + 'O' + 'E' * (b - 1)) == 1, "end(u, 'O' + 'E' * (b - 1)) == 1 and end(m, R['W'] + 'O' + 'E' * (b - 1)) == 1")
    require(end(n, WORDS[a] + R['W']) == 3 * (1 << b) - 1, "end(n, WORDS[a] + R['W']) == 3 * (1 << b) - 1")
    source = 3 ** (b + 1) - 1
    require(end(3 * (1 << b) - 1, 'O' * b) == source and source > n > m > 0, "end(3 * (1 << b) - 1, 'O' * b) == source and source > n > m > 0")
    x = n
    minimum = n
    for letter in WORDS[a] + R['W'] + 'O' * b:
        x = end(x, letter)
        minimum = min(minimum, x)
    require(minimum == n, 'minimum == n')
    return {'a': a, 'r': r, 'branch': branch, 'b': b, 'b_period': period, 'n_bits': n.bit_length(), 'paid_head_tau': r + 2 + b, 'source_clock_at_head_end': 8 + r + 2 + b, 'source_endpoint_bits': source.bit_length(), 'v2_u_plus1': 1, 'original_n_formula': f'(256*(2^{r}*((2^({b}+2)-1)/3^{r + eps + 1})-1)-{A_TO_C[a]})/243', 'source_endpoint_formula': f'3^{b + 1}-1', 'all_source_above_original': True}
