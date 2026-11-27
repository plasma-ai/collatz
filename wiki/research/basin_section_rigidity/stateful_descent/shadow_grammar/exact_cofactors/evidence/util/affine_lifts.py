"""Exact nonzero-defect lift and attempted extension across rough units."""
import json
from fractions import Fraction as Q
from sixth_capture import forward_affine, inverse_affine
from smooth_siblings import step

def word_to(n, end, cap=100000):
    word = ''
    while n != end:
        if len(word) >= cap:
            raise ValueError('unresolved literal word')
        word += 'o' if n % 2 else 'u' if n % 4 == 0 else 'p'
        n = step(n)
    return word

def replay(n, word):
    for c in word:
        if not c == ('o' if n % 2 else 'u' if n % 4 == 0 else 'p'):
            raise AssertionError('Exact mathematical check failed')
        n = step(n)
    return n

def address(n):
    z = n + 3
    L = K = 0
    while z % 2 == 0:
        z //= 2
        L += 1
    while z % 3 == 0:
        z //= 3
        K += 1
    return (z, L, K, 2 * L + 3 * K)

def lift():
    n, Y, m = (393213, 708585, 61)
    F = word_to(Y, 69)
    G = 'ou'
    H = 'UV'
    a, b = (sum((c != 'p' for c in F)), len(F) + sum((c != 'o' for c in F)))
    A, B = forward_affine(F)
    C, D = inverse_affine(H)
    alpha, beta = (A * C, B * C + D)
    kappa = beta + 3 - 3 * alpha
    if not (a, b) == (61, 110):
        raise AssertionError('Exact mathematical check failed')
    if not alpha == Q(3 ** 59, 2 ** 107):
        raise AssertionError('Exact mathematical check failed')
    if not kappa == Q(2 ** 113 - 4 * 3 ** 70, 2 ** 107) > 0:
        raise AssertionError('Exact mathematical check failed')
    if not alpha * (Y + 3) - 3 + kappa == m:
        raise AssertionError('Exact mathematical check failed')
    if not replay(m, G) == 69:
        raise AssertionError('Exact mathematical check failed')
    full = 'ou' * 5 + F
    for t in [0, 1, 2, 3, 17, 1001, 2 ** 100 + 1]:
        nn = n + 2 ** 125 * t
        mm = m + 8 * 3 ** 69 * t
        if not mm < nn:
            raise AssertionError('Exact mathematical check failed')
        if not replay(nn, full) == replay(mm, G):
            raise AssertionError('Exact mathematical check failed')
    last = 0
    for r in range(1000):
        if alpha * 9 ** r < 8 ** r:
            last = r
        else:
            break
    print(json.dumps(dict(kind='owner61_lift', F=F, G=G, counts=[a, b, 2, 3], alpha=str(alpha), beta=str(beta), kappa=str(kappa), original_modulus=str(2 ** 125), owner_increment=str(8 * 3 ** 69), last_possible_packet_r=last, literal_lifts=7)), flush=True)

def rough_unit_test(max_w=201, max_K=32):
    failures = []
    unresolved = []
    checked = 0
    for w in range(1, max_w + 1, 2):
        if w % 3 == 0:
            continue
        for L in range(3):
            for K in range(max_K + 1):
                n = w * 2 ** L * 3 ** K - 3
                if n <= 0:
                    continue
                W = 2 * L + 3 * K
                x = n
                for t in range(1, 100001):
                    x = step(x)
                    ww, ll, kk, WW = address(x)
                    if ww <= w:
                        if ww == w and WW >= W:
                            failures.append(dict(w=w, L=L, K=K, n=n, endpoint=x, time=t, new_address=[ww, ll, kk, WW], weight=W))
                        break
                else:
                    unresolved.append([w, L, K])
                checked += 1
    large = [row for row in failures if row['weight'] >= 15]
    print(json.dumps(dict(kind='rough_unit_extension', max_w=max_w, max_K=max_K, checked=checked, failures=len(failures), high_weight_failures=large, first_failures=failures[:12], unresolved=unresolved)), flush=True)
if __name__ == '__main__':
    lift()
    rough_unit_test()
