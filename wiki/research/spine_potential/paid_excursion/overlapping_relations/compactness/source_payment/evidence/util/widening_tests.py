"""Original-paid widening witnesses and the finite scope of two upper proposals."""

from fractions import Fraction as F
from source_geometry import bank, data, need
from weighted_minors import complete
from dual_kernel import fast
import rational_tangent
import width_search


def run():
    witness = complete(27, 4, 10, True)
    profile = bank(27, 4, 10, save=True)
    need(
        F(witness['reserve']) == F(profile['reserve']),
        'full minors and source profile agree',
    )
    need(
        F(profile['root']) < 0 and 784 * F(witness['energy']) > 16,
        'negative-root price fails at widest live bank',
    )
    need(data(27, 15)[-1] == 59, 'actual stopping time fixes the maximum live width')
    need(
        witness['live'] and len(witness['subsets']) == 462,
        'complete finite source coverage',
    )
    narrow = []
    for m, h in ((27, 4), (27, 5), (31, 5)):
        z = complete(m, h, h, False)
        need(z['live'] and F(z['energy']) > 1, 'narrow aperture failure')
        narrow.append(z)
    defects = []
    for s, h in ((183, 42), (1073, 265)):
        m = (2**s - 211) // 179
        periodic = complete(m, 3, 4, True)
        need(
            F(periodic['image']) == F(307, 65536) * (179 * m + 211),
            'periodic original source image',
        )
        need(
            F(periodic['Q']) == F(240255710009415936, 586646276504521),
            'periodic full source quotient',
        )
        need(
            F(periodic['energy']) * (m + F(211, 179)) ** 2
            == F(4868273679141328040848, 431962979325392194889),
            'periodic exact original-dependent price',
        )
        old = fast(m, h, h + 1, True)
        wide = fast(m, h, h + 2, False)
        new = fast(m, h + 1, h + 2, True)
        need(
            all(z['live'] for z in (old, wide, new)),
            'every endpoint remains native and live',
        )
        d, dw, dn = [F(z['reserve']) for z in (old, wide, new)]
        A = dw - d
        B = dw - dn
        need(A > B >= 0, 'full width release pays the first defect row')
        need(
            old['image_quotient'] == new['image_quotient'] == '1',
            'both complete source images',
        )
        need(
            F(new['R']) > 1 and F(new['energy']) < F(old['energy']),
            'full quotient pays image-only failure',
        )
        efloors = (-348, -349, -348) if s == 183 else (-2129, -2129, -2129)
        for z, e in zip((old, wide, new), efloors):
            need(
                F(2) ** e < F(z['energy']) < F(2) ** (e + 1),
                'exact displayed dyadic energy interval',
            )
        rfloors = (-325, 308) if s == 183 else (-2109, 1746)
        qfloors = (23, 656) if s == 183 else (19, 3874)
        for z, r0, q0 in zip((old, new), rfloors, qfloors):
            need(
                F(2) ** r0 < F(z['R']) < F(2) ** (r0 + 1),
                'exact displayed image-only interval',
            )
            need(
                F(2) ** q0 < F(z['Q']) < F(2) ** (q0 + 1),
                'exact displayed full quotient interval',
            )
        if s == 183:
            for z in (old, wide, new):
                direct = complete(m, z['h'], z['K'], True)
                need(
                    F(direct['energy']) == F(z['energy']),
                    'separate Gram and small-kernel optima',
                )
                if 'Q' in z:
                    need(
                        F(direct['Q']) == F(z['Q']),
                        'all absolute and relative cofactor contents agree',
                    )
        defects.append(
            dict(
                s=s,
                periodic=periodic,
                old=old,
                wide=wide,
                new=new,
                A=str(A),
                B=str(B),
                positive_charge='0',
            )
        )
    tangent = rational_tangent.run()
    # Exact recurrence at every location needed by every allowed width.
    trace = tangent['fixed_rational_cycle']['cylinder']
    gam = [F(trace[n]['x']) * (1 << n) / F(trace[n]['p']) for n in range(0, 253, 4)]
    hh = [b - a for a, b in zip(gam, gam[1:])]
    need(
        all(gam[j] == -hh[j] + F(243, 13) * (hh[j + 1] + hh[j + 2]) for j in range(61)),
        'whole three-row source recurrence',
    )
    finite = width_search.run()
    need(
        finite['checked_banks'] == 5624
        and finite['first_double_width_failure'] is None
        and finite['first_narrow_failure'] is None,
        'specified finite width search coverage',
    )
    maximum = max(F(z['E']) for z in finite['maxima'])
    need(F(29, 1000) < maximum < F(3, 100), 'finite maximum readable interval')
    five = complete(7, 27, 54, False, a=5)
    need(
        five['live'] and 1 < F(five['energy']) < F(103, 100),
        'actual native-five double-width counterexample',
    )
    X, O, bs, live = width_search.native(7, 324, a=5)
    need(live == 324, 'native-five whole prefix')
    for h in range(1, 27):
        E = width_search.energy(X, O, bs, h, 2 * h, a=5)
        need(
            E is not None and E <= 1,
            'first native-five energy failure occurs at height27',
        )
    allodd = []
    for b in (16, 32, 64, 128):
        m = (1 << b) - 1
        h = b // 4
        if b == 16:
            need(data(m, 3 * h)[-1] == 48, 'excluded bank crosses its actual first dip')
        else:
            z = complete(m, h, 2 * h, False)
            need(z['live'] and F(z['energy']) <= 1, 'all-odd native post-defect test')
            allodd.append(z)
    center = bank(71, 1, 2, save=True)
    root = F(center['root'])
    delta = F(71) - root
    v2 = lambda x: (abs(x) & -abs(x)).bit_length() - 1
    need(
        root.denominator % 2 == 1 and v2(delta.numerator) - v2(delta.denominator) == 8,
        'fitted root lacks full twelve-step admission',
    )
    return dict(
        normalized_price_counterexample=witness,
        profile=profile,
        narrow=narrow,
        defects=defects,
        tangent=tangent,
        finite_width_search=finite,
        native_five=five,
        allodd=allodd,
        nonadmitted_center=center,
    )
