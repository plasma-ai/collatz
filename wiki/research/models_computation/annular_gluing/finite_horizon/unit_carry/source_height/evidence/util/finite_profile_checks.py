"""Finite-envelope construction and arbitrary-depth integer shell controls."""

from bisect import bisect_right

from util.anchored_forward import envelope, finite_profile, tail, search
from util.integer_profiles import profile
from util.source_cells import H, step
from util.deep_sources import require


def run_checks():
    rows = []
    for z, G in [
        (139692863, 4),
        (380975615, 12),
        (32428961494589, 22),
        (102328708446629, 42),
    ]:
        _, aa = tail(z)
        A = [0]
        mx = [0]
        w = 0
        for a in aa:
            A.append(A[-1] + a)
            w += 19 - 10 * a
            mx.append(max(mx[-1], w))

        def reference(q):
            return mx[bisect_right(A, q) - 1]

        bound, options, F = envelope(z, G)
        D = (F(H(z, 16)) + G - 1) // 3
        for d in range(17 * D + 2):
            values = [0]
            for h, g, curve in options:
                if d >= h:
                    require(
                        F(d - h) == reference(d - h),
                        'every finite profile query agrees',
                    )
                    values.append(g + reference(d - h))
                elif d > 0:
                    values.extend(g - c for B, c in curve if h - d <= B < h)
            require(bound(d) == max(values), 'complete finite envelope agrees')
        rows.append(dict(z=z, G=G, D=D, query_count=17 * D + 2))
    z = (1 << 3000) - 1
    n = z
    for _ in range(2000):
        n, _ = step(n)
    require(n != 1, 'a tail-to-one cap is not a uniform constructor')
    hz = H(z, 16)
    lam = profile(z, hz)
    D = (lam + 98) // 3
    Q = max(hz, 17 * D)
    F = finite_profile(z, Q)
    require(
        (hz, lam, D, Q) == (47999, 26991, 9029, 153493),
        'large finite-profile parameters',
    )
    require(
        F(hz) == lam and F(Q) == profile(z, Q) == 26991, 'large finite construction'
    )
    try:
        F(Q + 1)
    except AssertionError:
        pass
    else:
        raise AssertionError('profile budget exhaustion must fail')
    shell = []
    for J in [5, 11, 40, 160, 400]:
        z = 2 * 3**J - 1
        x = z
        for j in range(1, J + 1):
            x, rem = divmod(2 * x - 1, 3)
            require(
                rem == 0 and x == 2 ** (j + 1) * 3 ** (J - j) - 1 and x >= 33,
                'literal all-one reverse family',
            )
            require(
                9 * j > 0 and (j < 11 or 9 * j >= 23),
                'strict shell and both gain floors',
            )
        require(
            x == 2 ** (J + 1) - 1 and J < H(x, 16),
            'shell family is outside critical height',
        )
        shell.append(dict(J=J, anchor_bits=z.bit_length(), source_bits=x.bit_length()))
    c = search(139692863, 4, limit=100000)
    require(
        c['complete'] and not c['exact_anchor_hits'],
        'finite-envelope complete partition',
    )
    require(
        (c['visits'], c['singleton_rank_checks']) == (51952, 23919),
        'partition calibration',
    )
    return dict(
        envelopes=rows, large=dict(Hz=hz, lam=lam, D=D, Q=Q), shell=shell, certificate=c
    )
