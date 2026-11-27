"""Finite normalization on an H1 tape whose real defining series diverges."""

from .body_bounds import c, b, Q, OUT, data, certify, lg, save
import math


def run():
    bits = []
    for s in range(1, 41):
        ceil = math.isqrt(s) + (math.isqrt(s) ** 2 < s)
        bits += [1] * (4 * s) + [0] * (1 + 6 * s - 2 * ceil)
    f, _ = c.series_from_parities(bits)
    alpha = c.alpha_mod(f, 1600)
    rows = []
    for L, M in [
        (6, 15),
        (10, 27),
        (20, 57),
        (40, 117),
        (63, 186),
        (64, 186),
        (65, 186),
        (63, 185),
        (63, 184),
    ]:
        d = data(f, L, M)
        r = certify(d, alpha, 1600)
        r['family'] = 'all-zero H1 fillers'
        rows.append({'bounds': r, 'data': d})
        print(
            {
                k: r[k]
                for k in [
                    'L',
                    'M',
                    'rank',
                    'image_rank',
                    'common_order',
                    'lattice_order',
                    'normalized_lower_bits',
                    'normalized_upper_bits',
                    'root_barrier_pass',
                ]
                if k in r
            },
            flush=True,
        )
    save('body_divergent_real.json', rows)


def probe():
    run()
