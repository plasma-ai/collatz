"""Nested dyadic comb banks: exact globally-pd finite first tests.

The cofinal occurrence proof is the written claim L4309. These convergent sources
check the formulas and nonvanishing, not a divergent H2 assertion.
"""

from math import gcd, log2

from .checks import require
from .relations import history, v2
from .singleton import probe


def verify_bank(z0, ts):
    hist = history(z0)
    zs, bits, _, _ = hist
    require(zs[-1] in (2, 3), 'comb: zs[-1] in (2, 3)')
    depths = [v2(z) for z in zs]
    require(
        list(ts) == sorted(set(ts)) and len(ts) == 4,
        'comb: list(ts) == sorted(set(ts)) and len(ts) == 4',
    )
    require(
        all(
            (
                depths[t] <= 3
                and all(
                    (
                        3 * depths[s] - 2 * (s - t) <= 3 * depths[t]
                        for s in range(t, len(zs))
                    )
                )
                for t in ts
            )
        ),
        'comb: all((depths[t] <= 3 and all((3 * depths[s] - 2 * (s - t) <= 3 * depths[t] for s in range(t, len(zs)))) for t in ts))',
    )
    k = [v2(zs[ts[i]] - zs[ts[i + 1]]) for i in range(3)]
    require(k[0] < k[1] < k[2], 'comb: k[0] < k[1] < k[2]')
    rec = probe(z0, list(ts))
    deleted = probe(z0, list(ts[1:]))
    require(rec and deleted, 'comb: rec and deleted')
    require(
        rec['mismatch'] == k[0] and rec['singleton_index'] == 0,
        "comb: rec['mismatch'] == k[0] and rec['singleton_index'] == 0",
    )
    require(
        deleted['mismatch'] == k[1] and deleted['singleton_index'] == 0,
        "comb: deleted['mismatch'] == k[1] and deleted['singleton_index'] == 0",
    )
    d, dd = (rec['initial_kernel_generator'], deleted['initial_kernel_generator'])
    q, r = (rec['coefficient_step'], rec['coefficient_residue'])
    require(d % 2 == dd % 2 == 1, 'comb: d % 2 == dd % 2 == 1')
    require(q > 0 and v2(q) == k[1] - k[0], 'comb: q > 0 and v2(q) == k[1] - k[0]')
    require(
        dd % d == 0 and dd // d == q // gcd(q, r),
        'comb: dd % d == 0 and dd // d == q // gcd(q, r)',
    )
    require(dd // d % 2 == 1, 'comb: dd // d % 2 == 1')
    require(r % 2 ** v2(q) == 0, 'comb: r % 2 ** v2(q) == 0')
    forms = []
    a, W = (rec['kernel_multiplier_after_split'], rec['branch_difference'])
    hist = history(z0, steps=max(ts) + k[0] + 1)
    sign = 1 if hist[1][ts[0] + k[0]] else -1
    for extra in (1, 8, 32, 128):
        J = v2(q) + extra
        stride = 2**extra
        j = -(r >> v2(q)) * pow(q >> v2(q), -1, stride) % stride
        c = r + q * j
        if c == 0 or v2(c) > J:
            j += stride
            c = r + q * j
        require(v2(c) == J, 'comb: v2(c) == J')
        A, B = (a + sign * c * W[0], -a * z0 + sign * c * W[1])
        require(A % 2 == 1, 'comb: A % 2 == 1')
        g = gcd(A, B)
        require(g % 2 == 1, 'comb: g % 2 == 1')
        A, B = (A // g, B // g)
        evaluation = A * z0 + B
        require(
            evaluation and v2(evaluation) == max(ts) + k[0] + J,
            'comb: evaluation and v2(evaluation) == max(ts) + k[0] + J',
        )
        S = v2(evaluation) - log2(abs(A) + abs(B))
        require(
            2 ** v2(evaluation) <= z0 * (abs(A) + abs(B)),
            'comb: 2 ** v2(evaluation) <= z0 * (abs(A) + abs(B))',
        )
        forms.append(
            dict(
                precision=v2(evaluation),
                coefficient_at_singleton=c,
                content=g,
                primitive=[A, B],
                evaluation=evaluation,
                surplus=S,
            )
        )
    return dict(
        z0=z0,
        times=list(ts),
        depths=[depths[t] for t in ts],
        contact_levels=k,
        initial_kernel_generator=d,
        deleted_kernel_generator=dd,
        coefficient_step=q,
        deletion_index=dd // d,
        forms=forms,
    )
