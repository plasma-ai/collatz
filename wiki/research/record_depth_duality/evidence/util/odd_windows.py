"""First test of an odd-count window bound on literal sub-record depth.

Exhaust every native inverse path at endpoints <=256, for three maps;
check every intermediate inequality, including endpoint-code injection.
The proof, rather than this finite census, supplies the general bound.
"""

from __future__ import annotations

from math import comb, log2

from .native import require


def parameters(y, a):
    K, modulus = 1, a
    while modulus < y:
        K, modulus = K + 1, modulus * a
    ell = (modulus - 1).bit_length()
    Q = (y - 1).bit_length()
    C = comb(ell, K)
    kb = K * (ell + 1 + Q) + (ell + 1 - K) * C
    mb = (ell * kb + K - 1) // K + Q
    return K, ell, Q, C, kb, mb


def check(path, a, c):
    y = path[-1]
    m = len(path) - 1
    require(len(set(path)) == len(path), 'len(set(path))==len(path)')
    require(all(0 < x < y for x in path[:-1]), 'all(0<x<y for x in path[:-1])')
    require(
        all(
            ((a * x + c) // 2 if x % 2 else x // 2) == z for x, z in zip(path, path[1:])
        ),
        'all(((a*x+c)//2 if x%2 else x//2)==z for x,z in zip(path,path[1:]))',
    )
    odd = [i for i, x in enumerate(path[:-1]) if x % 2]
    k = len(odd)
    K, ell, Q, C, kb, mb = parameters(y, a)
    # Crude harmonic telescope: 2^m < a^k (k+1), hence <=a^k 2^Q.
    require(2**m <= a**k * 2**Q, '2**m <= a**k*2**Q')
    windows = [(odd[i], odd[i + K]) for i in range(max(0, k - K))]
    lengths = [v - u for u, v in windows]
    require(sum(lengths) <= K * m, 'sum(lengths)<=K*m')
    short = [(u, v) for u, v in windows if v - u <= ell]
    codes = [tuple(x % 2 for x in path[u:v]) for u, v in short]
    # If a word recurred, endpoint congruence modulo a^K>=y would
    # force repeated actual integer states.
    require(len(set(codes)) == len(codes), 'len(set(codes))==len(codes)')
    require(len(codes) <= C, 'len(codes)<=C')
    require(
        sum(lengths) >= (k - K) * (ell + 1) - len(codes) * (ell + 1 - K),
        'sum(lengths)>=(k-K)*(ell+1)-len(codes)*(ell+1-K)',
    )
    require(k <= kb and m <= mb, 'k<=kb and m<=mb')


def run():
    report = {}
    for a, c in [(3, 1), (3, -1), (5, 1)]:
        paths = 0
        deepest = (0, 0, [])
        for y in range(2, 257):
            stack = [(y,)]
            while stack:
                reverse = stack.pop()
                path = reverse[::-1]
                check(path, a, c)
                paths += 1
                if len(path) - 1 > deepest[0]:
                    deepest = (len(path) - 1, y, path)
                x = reverse[-1]
                candidates = [2 * x]
                if (2 * x - c) % a == 0:
                    z = (2 * x - c) // a
                    if z % 2:
                        candidates.append(z)
                for z in candidates:
                    if 0 < z < y:
                        require(z not in reverse, 'z not in reverse')
                        stack.append(reverse + (z,))
        report[str((a, c))] = dict(paths_checked=paths, deepest=deepest)
    require(
        [report[str(key)]['paths_checked'] for key in ((3, 1), (3, -1), (5, 1))]
        == [479, 491, 481],
        'complete literal-path census counts',
    )
    report['asymptotic_rates'] = {}
    for a in [3, 5]:
        gamma = 1 / log2(a)
        h = -gamma * log2(gamma) - (1 - gamma) * log2(1 - gamma)
        report['asymptotic_rates'][str(a)] = {
            'h': h,
            'bound_bits': [
                dict(y_bits=b, bound_bits=log2(parameters(2**b, a)[-1]))
                for b in [20, 100, 200, 500, 1000]
            ],
        }
    return report
