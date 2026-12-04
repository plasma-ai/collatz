"""Exact minimum of differences across both normalized shift families."""

from common import HERE, ROOT, WORD, require

import json
import os
from pathlib import Path
from mixed_family import channels, group_orbit, gmpy2, mpz
from two_fibre_mixed import actual_channel, compile_normalized, add, chosen_rotations
from sanity import source as native_source


def construct(N, D, p=3):
    shifts = {}
    for eps in (1, -1):
        B = N - eps * D
        if not B:
            return None
        v, b = gmpy2.remove(abs(B), 2)
        H, s = gmpy2.remove(v, p)
        if B < 0:
            H = -H
        shifts[eps] = (H, b, s)
    Hm, bm, sm = shifts[1]
    Hp, bp, sp = shifts[-1]
    g, alpha, beta = gmpy2.gcdext(Hm, Hp)
    require('two_shift_minimum: g == gmpy2.gcd(N, D)', g == gmpy2.gcd(N, D))
    L = abs(Hm * Hp) // g
    zm = D + 2 * alpha * Hm
    zp = D - 2 * beta * Hp
    k = next((k for k in range(p) if (zm + 2 * L * k) % p and (zp + 2 * L * k) % p))
    tm = 2 * alpha + 2 * L // Hm * k
    tp = -2 * beta + 2 * L // Hp * k
    zm = D + Hm * tm
    zp = D + Hp * tp
    require(
        'two_shift_minimum: zm - zp == 2 * g and zm % 2 and zp % 2 and zm % p and zp % p',
        zm - zp == 2 * g and zm % 2 and zp % 2 and zm % p and zp % p,
    )
    return (
        g,
        [
            (1, tm, (mpz(1) << bm) * mpz(p) ** sm, bm, sm, zm),
            (-1, tp, (mpz(1) << bp) * mpz(p) ** sp, bp, sp, zp),
        ],
    )


def source_test(name, w, label):
    D, N, _, _, _ = actual_channel(w, label, 1)
    got = construct(N, D)
    require('two_shift_minimum: got', got)
    g, rows = got
    vv = []
    zz = []
    geometry = []
    for eps, t, scale, b, s, z in rows:
        v, checked, geo = compile_normalized(w, label, eps, t, scale, b, s)
        require('two_shift_minimum: checked == z', checked == z)
        vv.append(v)
        zz.append(z)
        geometry.append(geo)
    v = dict(vv[0])
    for ix, c in vv[1].items():
        add(v, ix, -c)
    DD, nums = chosen_rotations(w, set(v))
    require('two_shift_minimum: DD == D', DD == D)
    dot = sum((c * nums[ix] for ix, c in v.items()), mpz(0))
    require(
        'two_shift_minimum: dot == 2 * g and sum(v.values()) % 2 == 0 and (len(v) <= 7)',
        dot == 2 * g and sum(v.values()) % 2 == 0 and (len(v) <= 7),
    )
    mass = sum(map(abs, v.values()))
    height = max(map(abs, v.values()))
    summary = dict(
        K=len(w),
        label=label,
        g=str(g),
        support=len(v),
        mass_bits=mass.bit_length(),
        height_bits=height.bit_length(),
        literal_numerator=str(dot),
        strict_band=bool(g < D),
    )
    certificate = dict(
        **summary,
        original_D=str(D),
        mass=str(mass),
        height=str(height),
        geometry=geometry,
        coefficients={str(ix): str(c) for ix, c in sorted(v.items())},
    )
    (HERE / f'two_shift_{name}.json').write_text(json.dumps(certificate, indent=1))
    print(name, summary, flush=True)


def main():
    print('pid', os.getpid(), flush=True)
    native = 0
    zero = 0
    for w, p, c in [
        ([1, 2], 3, -1),
        ([1, 1, 1, 2, 1, 1, 4], 3, -1),
        ([1, 1, 5], 5, 1),
        ([1, 3, 3], 5, 1),
        ([2], 3, 1),
    ]:
        for r in (1, 2, 3, 5, 8, 20):
            D, Ns = native_source(w * r, p, c)
            for N in Ns:
                out = construct(N, D, p)
                if out is None:
                    zero += 1
                    continue
                g, rows = out
                require(
                    'two_shift_minimum: g == D and rows[0][-1] - rows[1][-1] == 2 * D',
                    g == D and rows[0][-1] - rows[1][-1] == 2 * D,
                )
                native += 1
    print('native_pairs', native, 'degenerate_coordinates', zero, flush=True)
    point = json.loads((HERE / 'unbounded_pair_obstruction.json').read_text())
    N = mpz(point['N'])
    D = mpz(5)
    point_rows = []
    for eps, H, b, s in channels(N, D):
        orbit = group_orbit(5, int(H))
        HH = int(abs(H))
        odd = sorted((h % HH if h % HH % 2 else h % HH + HH for h in orbit))
        minimum = min((min(x, 2 * HH - x) for x in odd))
        gap = min(
            [odd[i + 1] - odd[i] for i in range(len(odd) - 1)]
            + [2 * HH + odd[0] - odd[-1]]
        )
        point_rows.append(
            dict(
                eps=eps,
                H=str(H),
                group_size=len(orbit),
                single_minimum=minimum,
                pair_minimum=gap,
            )
        )
    g, forms = construct(N, D)
    require('two_shift_minimum: g == 1', g == 1)
    point_record = dict(
        N=str(N),
        D=5,
        channels=point_rows,
        combined_literal_numerator='2',
        parameters=[
            dict(eps=e, t=str(t), scale=str(S), z=str(z)) for e, t, S, b, s, z in forms
        ],
    )
    (HERE / 'unbounded_pair_both_shifts.json').write_text(
        json.dumps(point_record, indent=1)
    )
    print('point_shifts', point_rows, flush=True)
    root = ROOT
    old = (
        root
        / 'wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/assets/near_critical_word.json'
    )
    for name, w, label in [
        ('cal122', [1, 2, 2], 'x0'),
        ('cal113', [1, 1, 3], 'x0'),
        ('source15601', json.loads(old.read_text()), 'q164'),
        ('source190537', json.loads(WORD.read_text()), 'q2'),
    ]:
        source_test(name, w, label)
    (HERE / 'two_shift_controls.json').write_text(
        json.dumps(dict(native_pairs=native, degenerate_coordinates=zero))
    )


if __name__ == '__main__':
    main()
