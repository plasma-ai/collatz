"""Exact finite checks; the infinite conclusion rests on the written proof."""

from fractions import Fraction as F
from math import isqrt, log2, prod

import flint
from common import balanced, require


def balanced_word(count):
    return None, balanced(count)


def v2(z):
    return (z & -z).bit_length() - 1 if z else None


def actual(seed):
    x, seen, even, Omega, runs = (seed, set(), 0, F(1), [])
    pending = None
    checked = 0
    while x not in seen:
        seen.add(x)
        if x % 2:
            if pending is not None:
                g, start, before = pending
                require('start == 2 ** g * x', start == 2**g * x)
                factor = F(2**g * (x + 1), 2**g * x + 1)
                require('Omega / before == factor', Omega / before == factor)
                if x != 1:
                    runs.append(dict(z=x, d=v2(x + 1), g=g, factor=factor))
                    require('factor <= F(x + 1, x)', factor <= F(x + 1, x))
                pending = None
            x = (3 * x + 1) // 2
        else:
            if pending is None:
                pending = [0, x, Omega]
            pending[0] += 1
            Omega *= F(x + 2, x + 1)
            even += 1
            require('Omega * Omega <= even + 1', Omega * Omega <= even + 1)
            x //= 2
        checked += 1
    require(
        "len({r['z'] for r in runs}) == len(runs)",
        len({r['z'] for r in runs}) == len(runs),
    )
    run_product = prod((r['factor'] for r in runs), start=F(1))
    require(
        'run_product * run_product <= len(runs) + 1',
        run_product * run_product <= len(runs) + 1,
    )
    splits = []
    for s in range(2, 9):
        q = 2**s
        deep = [r for r in runs if r['d'] >= s]
        shallow = [r for r in runs if r['d'] < s]
        deep_product = prod((r['factor'] for r in deep), start=F(1))
        shallow_product = prod((r['factor'] for r in shallow), start=F(1))
        universal = prod(
            (F(q * j, q * j - 1) for j in range(1, len(deep) + 1)), start=F(1)
        )
        require('deep_product <= universal', deep_product <= universal)
        require(
            'shallow_product * shallow_product <= len(shallow) + 1',
            shallow_product * shallow_product <= len(shallow) + 1,
        )
        require(
            'run_product <= shallow_product * universal',
            run_product <= shallow_product * universal,
        )
        splits.append(
            dict(
                s=s,
                deep=len(deep),
                shallow=len(shallow),
                deep_product=str(deep_product),
                universal=str(universal),
            )
        )
    return dict(
        seed=seed,
        distinct_steps=checked,
        even_steps=even,
        completed_entries=len(runs),
        Omega=str(Omega),
        run_product=str(run_product),
        splits=splits,
        repeat=x,
    )


def balanced_test(count=4096, Y=16):
    _, anchors = balanced_word(count)
    y = flint.fmpq(Y)
    pow3 = 1
    rows = []
    previous_v = None
    for a in anchors:
        i, d, g, t = (a['i'], a['d'], a['g'], a['t'])
        P = flint.fmpq(pow3, 2**t)
        v = y / P
        require(
            'flint.fmpq(i + 1, 4) < P * P < 4 * (i + 1)',
            flint.fmpq(i + 1, 4) < P * P < 4 * (i + 1),
        )
        require(
            '0 <= v - Y and (v - Y) ** 2 <= 16 * (i + 1)',
            0 <= v - Y and (v - Y) ** 2 <= 16 * (i + 1),
        )
        if previous_v is not None:
            delta = v - previous_v
            require(
                'delta > 0 and 16 * (i + 1) * delta ** 2 > 1',
                delta > 0 and 16 * (i + 1) * delta**2 > 1,
            )
            require('(i + 1) * delta ** 2 < 4', (i + 1) * delta**2 < 4)
        rows.append((y, d, P, v))
        previous_v = v
        y = flint.fmpq(3**d, 2 ** (d + g)) * y + 1 - flint.fmpq(1, 2**g)
        pow3 *= 3**d
    windows = []
    for k in (1, 2, 3):
        R = 2 ** (4 * k - 1)
        require('2 * R <= count', 2 * R <= count)
        q = 2 ** (k + 3)
        selected = rows[R : 2 * R]
        require(
            'min((d for _, d, _, _ in selected)) == k + 3',
            min((d for _, d, _, _ in selected)) == k + 3,
        )
        ceiling = 2 ** (2 * k + 1) * Y + 2 ** (4 * k + 3)
        maximum = max((y for y, _, _, _ in selected))
        require('maximum <= ceiling', maximum <= ceiling)
        lower_Y = 2 ** (2 * k + 1) * (2**k - 2)
        require(
            '(q * R <= ceiling) == (Y >= lower_Y)', (q * R <= ceiling) == (Y >= lower_Y)
        )
        windows.append(
            dict(
                k=k,
                R=R,
                q=q,
                Y=Y,
                ceiling=ceiling,
                necessary_maximum=q * R,
                required_Y=lower_Y,
                exact_formal_maximum=str(maximum),
                integer_distinctness_impossible=q * R > ceiling,
            )
        )
    return dict(Y=Y, count=count, windows=windows)


def burst_test(count):
    shallow, total, D, E, reports = (0, 0, 0, 0, [])
    for i in range(count):
        d = 16 + i
        b = (3 * (d + 1) - isqrt(d - 1) - 1 - 2) // 4
        Q = 3 * (d + 1) - 2 * (1 + 2 * b)
        require(
            'isqrt(d - 1) + 1 <= Q <= isqrt(d - 1) + 4',
            isqrt(d - 1) + 1 <= Q <= isqrt(d - 1) + 4,
        )
        shallow += b
        total += b + 1
        D += d + b
        E += b + 1
        if i + 1 in (16, 64, 256):
            reports.append(
                dict(
                    deep_blocks=i + 1,
                    entry_count=total,
                    depth_one_entries=shallow,
                    shallow_fraction=str(F(shallow, total)),
                    clearance=Q,
                    pd_min_depth=(Q + 4) // 5,
                    multiplier_log2=D * log2(3) - D - E,
                )
            )
    return reports


def run():
    for seed in (1, 7, 27, 63728127, 7887663552367):
        actual(seed)
    result = balanced_test()
    require(
        'explicit distinct-integer exclusions',
        [
            (r['required_Y'], r['ceiling'], r['necessary_maximum'])
            for r in result['windows'][1:]
        ]
        == [(64, 2560, 4096), (768, 34816, 131072)],
    )
    burst = burst_test(256)[-1]
    require(
        'H1 does not mean every entry is deep',
        burst['entry_count'] == 27008
        and burst['depth_one_entries'] == 26752
        and burst['clearance'] == 18,
    )
    print(
        'Distinct-entry bounds, 4096 exact slow anchors and shallow-entry obstruction passed'
    )
