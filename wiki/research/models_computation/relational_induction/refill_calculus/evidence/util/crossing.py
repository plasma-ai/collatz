"""Exact bounded-band ternary decoding with full original-source price."""

from .common import V, affine, follow, native_residue, require, word_from_residue

B = 'EO' + V * 5


def decode(P, r, s, bound):
    k, c, d = affine(P)
    K = 7 * r + 1
    H = K + k
    N = 17 * 3**k - c
    w2 = (native_residue(P) + 17) * pow(3**K, -1, 2**d) % 2**d
    wbase = 47 * pow(2 ** (11 * r + 3), -1, 9) % 9
    den = 3**s
    amax = 0
    while 3 * 2 ** (amax + 1) <= den * 2 ** (11 * r + 3):
        amax += 1
    hits = []
    work = 0
    for a in range(max(0, H + s - d), amax + 1):
        L = d + a
        mod2 = 2**L
        odd = H + s
        inv3 = pow(den, -1, mod2)
        modg = 3 ** min(s, 2)
        p0 = 2**a * wbase % modg
        for p in range(p0, bound * den + 1, modg):
            if p <= 0:
                continue
            if 3 * 2**a == den * 2 ** (11 * r + 3) and 3 * p <= 47 * den:
                continue
            work += 1
            x = (2**a * w2 - p) * inv3 % mod2
            Q = word_from_residue(x, L)
            qq, cq, _ = affine(Q)
            if qq != odd or 2**a * N + cq != 3**H * p:
                continue
            mod3 = 3 ** max(s, 2)
            w3 = p * pow(2**a, -1, mod3) % mod3 if s >= 2 else wbase
            require(w3 % 9 == wbase, 'crossing: w3 % 9 == wbase')
            w = w2 + 2**d * ((w3 - w2) * pow(2**d, -1, mod3) % mod3)
            period = 2**d * mod3
            if w <= 0:
                w += period
            delta = den * 2 ** (11 * r + 3) - 3 * 2**a
            threshold = p // 2**a + 1
            if delta > 0:
                threshold = max(threshold, (47 * den - 3 * p) // delta + 1)
            if w < threshold:
                w += (threshold - w + period - 1) // period * period
            h = (2**a * w - p) // den
            n = (2 ** (11 * r + 3) * w - 47) // 3
            require(
                (2**a * w - p) % den == 0 and 0 < h < n,
                'crossing: (2 ** a * w - p) % den == 0 and 0 < h < n',
            )
            require(
                follow(h, Q) == follow(3**K * w - 17, P),
                'crossing: follow(h, Q) == follow(3 ** K * w - 17, P)',
            )
            reaches_z = Q[-d:] == P
            if reaches_z:
                require(
                    follow(h, Q[:-d]) == 3**K * w - 17,
                    'crossing: follow(h, Q[:-d]) == 3 ** K * w - 17',
                )
            zero_w = 47 * pow(2 ** (11 * r + 3), -1, den) % den
            zero = zero_w == p * pow(2**a, -1, den) % den
            hits.append(
                {
                    'a': a,
                    'p': p,
                    's': s,
                    'Q': Q,
                    'w': str(w),
                    'n': str(n),
                    'h': str(h),
                    'reaches_z': reaches_z,
                    'zero_guard': zero,
                    'threshold': str(threshold),
                }
            )
    return (hits, work)
