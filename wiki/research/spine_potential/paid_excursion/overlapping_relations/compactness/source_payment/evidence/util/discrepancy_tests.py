"""Finite scope checks for the complete discrepancy and source-plane repair."""

from __future__ import annotations

from fractions import Fraction as F

from discrepancy_core import rational_controls, small
from discrepancy_defects import defect
from source_geometry import data, need
from source_plane import root_tests


def small_tests():
    controls = rational_controls()
    rows = []
    for m, heights, a, sign in (
        (703, range(1, 6), 3, 1),
        (27, range(1, 5), 3, 1),
        (2**32 - 1, (6, 7, 8), 3, 1),
        (17, range(1, 6), 3, -1),
        (7, range(1, 6), 5, 1),
    ):
        rows.extend(small(m, h, a, sign) for h in heights)

    def native(m, h):
        return next(
            z
            for z in rows
            if z['m'] == str(m) and z['h'] == h and z['a'] == 3 and z['sign'] == 1
        )

    z = native(27, 2)
    Eo, Ew, En = (F(z[k]) for k in ('Eold', 'Ewide', 'Enew'))
    need(z['live'] and En > Eo, 'coherent monotonicity fails on a wholly live source')
    need(F(z['D3']) < 1 / Ew - 1 / Eo, 'energy price cannot subtract reserve gain')
    z = native(27, 3)
    need(z['live'] and F(z['D3']) > 1, 'monic discrepancy price exceeds unit energy')
    z = native(703, 4)
    need(
        z['live'] and F(z['D5price']) > 2**77 and F(z['loss']) < F(1, 2**16),
        'the exact Hankel floor leaves the native price unpaid',
    )
    z = native(2**32 - 1, 6)
    need(
        F(z['H']) == 0 and F(z['Hnext']) != 0,
        'singular monic construction at the defect',
    )
    z = native(27, 4)
    need(
        not z['live'] and z['first_dip'] == 59 and z['terminal'] == 60,
        'new-row endpoint excludes the partly live control',
    )
    signed = next(z for z in rows if z['m'] == '17' and z['h'] == 1)
    need(
        F(signed['Ewide']) + F(signed['delta']) ** 2 / F(signed['gDC']) > 1,
        'actual signed-three breaks the source-plane unit price',
    )
    need(
        len(rows) == 22 and len(controls) == 6, 'complete declared small/control scope'
    )
    return dict(rows=rows, controls=controls)


def defect_tests():
    rows = [defect(183, 42), defect(1073, 265)]
    for z in rows:
        need(
            all(z[k]['live'] for k in ('old', 'wide', 'new', 'narrow')),
            'every full defect endpoint is live',
        )
        need(
            F(z['delta']) ** 2 / F(z['gD'])
            == F(z['D3'])
            > F(z['G'])
            > F(z['loss'])
            > 0,
            'best shift-only correction exceeds the complete width release',
        )
        need(
            F(z['delta']) ** 2 / F(z['gDC']) < F(z['G']),
            'the complementary source-plane correction pays the defect',
        )
        need(
            all(F(z['early_H'][n - 1]) == 0 for n in range(4, 9)),
            'early repeated carry sections are singular',
        )
        ratio = F(z['D3']) / F(z['G'])
        low, high = (F(147, 100), F(149, 100)) if z['s'] == 183 else (F(12), F(13))
        need(low < ratio < high, 'exact displayed optimal-shift price intervals')
    return rows


def source_plane_tests():
    roots = root_tests()
    witness = next(z for z in roots if z['m'] == 27 and z['h'] == 1)
    need(
        witness['live']
        and F(witness['root'])
        == F(-1971259996967016929503655, 1037455315698557988418203)
        and witness['v2_difference'] == 20
        and witness['terminal'] == 24,
        'the source-plane zero lacks whole-word admission',
    )
    need(all(not z['admitted'] for z in roots), 'all eight specified root controls')
    lifts = []
    for z in roots:
        if not z['live']:
            continue
        m, N = z['m'], z['terminal']
        root = F(z['root'])
        period = 1 << N
        residue = m % period
        first = residue if residue else period
        target = (root - first) / period
        lower = target.numerator // target.denominator
        indices = sorted({max(0, lower), max(0, lower + 1)})
        nearest = min(
            (first + i * period for i in indices), key=lambda x: abs(x - root)
        )
        need(nearest != root, 'the maximizing positive lift has nonzero source')
        maximum = F(z['energy']) * (m - root) ** 2 / (nearest - root) ** 2
        need(maximum <= 1, 'the source-plane price is paid on the entire lift cylinder')
        lifts.append(
            dict(m=m, h=z['h'], word_steps=N, nearest=nearest, maximum=str(maximum))
        )
    need(len(lifts) == 7, 'seven wholly live word cylinders')

    checked = 0
    for m in range(1, 4096, 2):
        *_, dip = data(m, 24)
        for h in range(1, 7):
            if dip is not None and dip <= 12 * (h + 1):
                continue
            z = small(m, h)
            need(not z.get('infeasible') and z['live'], 'full finite supplier domain')
            delta, gDC = F(z['delta']), F(z['gDC'])
            need(gDC != 0 or delta == 0, 'source-plane correction exists')
            price = F(z['Ewide']) + delta**2 / gDC if gDC else F(z['Ewide'])
            need(price <= 1, 'finite source-plane supplier test')
            checked += 1
    need(checked == 131, 'all and only the declared wholly live banks')
    return dict(roots=roots, lifts=lifts, finite_banks=checked)
