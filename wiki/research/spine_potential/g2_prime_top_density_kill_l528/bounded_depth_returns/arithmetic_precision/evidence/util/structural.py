"""CRT-generated first tests for the periodic lemma, its barrier, and H2 repair.

Infinite conclusions and exact scopes are in L4984, L4987 and L4988; the finite globally-pd sources deliberately vary with their lengths.
"""

import os
from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, name):
    if not CHECKER.check(name, bool(condition)):
        raise RuntimeError(name)


from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import importlib.util
import json
import math
import numpy as np


HERE = Path(
    os.environ.get(
        'P5_PRECISION_OUTPUT', Path(__file__).resolve().parents[1] / 'output'
    )
)
HERE.mkdir(parents=True, exist_ok=True)
REPO = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)


def v(n, p):
    require(n, 'n')
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def affine(w, q=3, sign=1):
    L = K = C = 0
    for d in w:
        C = q**d * C + sign * 2 ** (L + d)
        L += d + 1
        K += d
    return L, K, C


def periodic_crt():
    cases = 0
    for q in (3, 5):
        for size in range(1, 6):
            for period in product((2, 3), repeat=size):
                for repetitions in (1, 2, 3, 4):
                    w = period * repetitions
                    L, K, C = affine(w, q)
                    for e in (2, 3):
                        mod = 2 ** (L + e + 1)
                        z0 = (2 ** (L + e) - C) * pow(q**K, -1, mod) % mod
                        z0 = z0 or mod
                        if q == 5:
                            z0 += mod * ((1 - z0) * pow(mod, -1, 3) % 3)
                            require(z0 % 3 == 1, 'z0 % 3 == 1')
                        zs = [z0]
                        ls = [0]
                        ks = [0]
                        for d in w:
                            require(v(zs[-1], 2) == d, 'v(zs[-1], 2) == d')
                            zz = Q(q**d * zs[-1] + 2**d, 2 ** (d + 1))
                            require(zz.denominator == 1, 'zz.denominator == 1')
                            zs.append(int(zz))
                            ls.append(ls[-1] + d + 1)
                            ks.append(ks[-1] + d)
                        require(v(zs[-1], 2) == e, 'v(zs[-1], 2) == e')
                        for j, z in enumerate(zs):
                            r = j % size
                            rotated = period[r:] + period[:r]
                            lv, kv, cv = affine(rotated, q)
                            delta = q**kv - 2**lv
                            N = delta * z + cv
                            require(N > 0, 'N > 0')
                            lf, kp = L - ls[j], ks[j]
                            require(v(N, 2) >= lf + 2, 'v(N, 2) >= lf + 2')
                            require(v(N, q) >= kp, 'v(N, q) >= kp')
                            require(
                                4 * 2**lf * q**kp <= N < q**kv * (z + 4),
                                '4 * 2 ** lf * q ** kp <= N < q ** kv * (z + 4)',
                            )
                            cases += 1
    lv, kv, cv = affine((2,), 3, -1)
    delta = 3**kv - 2**lv
    require(delta * 4 + cv == 0, 'delta * 4 + cv == 0')
    require((9 * 4 - 4) // 8 == 4, '(9 * 4 - 4) // 8 == 4')
    for cycle in ((1, 3, 8, 4, 2), (13, 33, 83, 208, 104, 52, 26)):
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            require(
                ((5 * x + 1) // 2 if x % 2 else x // 2) == y,
                '((5 * x + 1) // 2 if x % 2 else x // 2) == y',
            )
    return dict(
        crt_marked_cases=cases,
        max_period_blocks=5,
        repetitions=[1, 2, 3, 4],
        terminal_depths=[2, 3],
        multipliers=[3, 5],
        signed_cycle_N=0,
        terminal_guard_extra_binary_bits=2,
        preserved_quinary_cycles=[[1, 3, 8, 4, 2], [13, 33, 83, 208, 104, 52, 26]],
    )


def repetition_bound():
    # The proof classifies repeated overlaps, not the whole periodic factor.
    J = 45
    word = np.array(
        [d for j in range(1, J + 1) for d in (2,) * j + (3,)], dtype=np.int64
    )
    cost = np.r_[0, np.cumsum(word + 1)]
    odd = np.r_[0, np.cumsum(word)]
    n = len(word)
    powers3 = {int(k): 3 ** int(k) for k in odd}
    tested = 0
    best = None
    upper2 = 2**1705
    upper3 = 3**1022
    for p in range(1, n):
        equal = (word[:-p] == word[p:]).astype(np.int8)
        breaks = np.diff(np.r_[0, equal, 0])
        starts = np.flatnonzero(breaks == 1)
        ends = np.flatnonzero(breaks == -1)
        for s, t in zip(starts, ends):
            e = int(t + p)
            start = int(s)
            repeated = word[start : int(t)]
            require(
                np.count_nonzero(repeated == 3) <= 1,
                'np.count_nonzero(repeated == 3) <= 1',
            )
            L, K = int(cost[e]), int(odd[start + p])
            require(
                2**L * upper3 <= upper2 * powers3[K],
                '2 ** L * upper3 <= upper2 * powers3[K]',
            )
            if best is None or 2**L * powers3[best['K']] > 2**best['L'] * powers3[K]:
                best = dict(start=start, end=e, period=p, L=L, K=K)
            tested += 1
    require(
        (best['start'], best['end'], best['period']) == (464, 558, 32),
        "(best['start'], best['end'], best['period']) == (464, 558, 32)",
    )
    require((best['L'], best['K']) == (1705, 1022), 'exact maximum exponents')
    best_val = best['L'] - best['K'] * math.log2(3)
    # Exact inequalities locating the unique maximum of E_1(k) at k=31.
    # E_1(k+1)-E_1(k) = (3k+10)-(2k+3)log2(3).
    require(2**100 > 3**63, '2 ** 100 > 3 ** 63')
    require(2**103 < 3**65, '2 ** 103 < 3 ** 65')
    witness = dict(first=2, second=209, overlap=[2, 2], period=207)
    require(
        tuple(word[2:4]) == tuple(word[209:211]) == (2, 2),
        'tuple(word[2:4]) == tuple(word[209:211]) == (2, 2)',
    )
    require(witness['period'] > 21, "witness['period'] > 21")
    return dict(
        maximal_factors_checked=tested,
        run_cutoff=J,
        all_periods=True,
        maximum=best,
        maximum_bits=best_val,
        counterexample_to_period_census=witness,
    )


def pd_horizon(x):
    z = x + 1
    d = v(z, 2)
    h = 0
    a = z**3
    b = 2 ** (3 * d)
    while a >= b:
        a *= 27
        b *= 32
        h += 1
    return h


def verify_pd(x):
    H = pd_horizon(x)
    bound = 3 * v(x + 1, 2)
    y = x
    for s in range(H):
        require(3 * v(y + 1, 2) - 2 * s <= bound, '3 * v(y + 1, 2) - 2 * s <= bound')
        y = (3 * y + 1) // 2 if y % 2 else y // 2
    return H


def h2_no_local_p5():
    rows = []
    for r in (1, 2, 5, 13, 34):
        w = (4,) * r
        J, K, C = affine(w)
        m = 3 * K + 3
        terminal_residue = (2 + 2**m) * pow(3, -1, 2 ** (m + 1)) % 2 ** (m + 1)
        mod = 2 ** (J + m + 1)
        y = (2**J * terminal_residue - C) * pow(3**K, -1, mod) % mod
        p = (3**K * y + C) // 2**J
        require(2**J * p == 3**K * y + C, '2 ** J * p == 3 ** K * y + C')
        require(
            y >= 16 and p > y and v(p, 2) == 1, 'y >= 16 and p > y and (v(p, 2) == 1)'
        )
        k = (3 * p - 2) // 2**m
        require(
            k > 0 and k % 2 and 2**m * k == 3 * p - 2,
            'k > 0 and k % 2 and (2 ** m * k == 3 * p - 2)',
        )
        require((k + 1) ** 3 <= 2 ** (2 * m + 3), '(k + 1) ** 3 <= 2 ** (2 * m + 3)')
        z = y
        horizons = []
        for j in range(r):
            require(v(z, 2) == 4, 'v(z, 2) == 4')
            horizons.append(verify_pd(z - 1))
            # Every potential D-start inside this block next reaches depth4,
            # or depth1 at the terminal point, so no guarded P5 block survives.
            for d in (3, 2):
                inside = z * 3 ** (4 - d) // 2 ** (4 - d)
                require(v(inside, 2) == d, 'v(inside, 2) == d')
                out = (3**d * inside + 2**d) // 2 ** (d + 1)
                require(v(out, 2) not in (2, 3), 'v(out, 2) not in (2, 3)')
            z = (81 * z + 16) // 32
        require(z == p, 'z == p')
        horizons.append(verify_pd(p - 1))
        A = Q(32, 81) ** r
        B = Q(16, 49) * (1 - A)
        require(A * p == y + B, 'A * p == y + B')
        rows.append(
            dict(
                blocks=r,
                source=y - 1,
                source_bits=(y - 1).bit_length(),
                distinct_globally_pd_checkpoints=r + 1,
                maximum_depth=4,
                guarded_P5_blocks_between_checkpoints=0,
                cooling_depth=m,
                cooling_value=k,
                common_future_charge_multiplicity=r + 1,
                prefix_cocycle=str(B),
                maximum_pd_horizon=max(horizons),
            )
        )
    return rows


def norm_audit():
    r, s = 17, 19
    F = set(range(r))
    P = {r * j for j in range(s)}
    differences = [a - p for a in F for p in P]
    require(len(set(differences)) == r * s, 'len(set(differences)) == r * s')
    # Exact band-60 sizes retained from the complete CRT construction. Rebuild
    # them here, retaining the original intervals and terminal guard.
    path = (
        REPO
        / Path('wiki/research/spine_potential/g2_prime_top_density_kill_l528/')
        / 'bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/evidence/util/crt_geometry.py'
    )
    import os

    os.environ['P5_ZERO_FIBRE_OUTPUT'] = str(HERE)
    spec = importlib.util.spec_from_file_location('exact_crt_geometry', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    f, p, meta = module.generate(60)
    require((len(f), len(p)) == (9601, 1550), '(len(f), len(p)) == (9601, 1550)')
    require(not set(f) & set(p), 'not set(f) & set(p)')
    # Keep the actual selected nonzero edge and phase; do not reset translation.
    aa, pp = 1496361244528650920, 2286524905468081880
    require(
        aa in f and pp in p and aa != pp and (aa - pp) % (16 * 3**9) == 0,
        'aa in f and pp in p and (aa != pp) and ((aa - pp) % (16 * 3 ** 9) == 0)',
    )
    mass = len(f) * len(p)
    cs = Q(mass * mass, 2**62) - mass
    require(cs < 0, 'cs < 0')
    return dict(
        generic_injective_product=[r, s],
        generic_collision_count=0,
        band=60,
        complete_starred_sizes=[len(f), len(p)],
        full_marked_zeros=0,
        product_mass=mass,
        cauchy_schwarz_bound=str(cs),
        native_nonzero_edge=[aa, pp],
        metadata=meta,
    )


def main():
    out = dict(
        periodic=periodic_crt(),
        repetition=repetition_bound(),
        rooted=h2_no_local_p5(),
        norm=norm_audit(),
    )
    (HERE / 'structural.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
    raise SystemExit(CHECKER.finish())
