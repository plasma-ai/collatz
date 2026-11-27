"""Compact convergent lift family and its exact fixed-cost Q threshold.

The enormous terminal 2**k is never materialized. Modular lifting verifies
the retained exponent; the accompanying argument proves the full orbit.
Small separate lifts are replayed completely, with failed pd retained.
"""

from fractions import Fraction
from math import gcd

from completion import bank_data, zero_gamma_setup
from forks import fork_data, history, odd, pd_times, v2


def exponent(target, n):
    modulus, period = (3, 2)
    k = 0 if target % 3 == 1 else 1
    for _ in range(1, n):
        modulus *= 3
        k = next(
            (
                j
                for j in (k, k + period, k + 2 * period)
                if pow(2, j, modulus) == target % modulus
            )
        )
        period *= 3
    if not pow(2, k, 3**n) == target % 3**n:
        raise AssertionError('Exact obligation: pow(2, k, 3 ** n) == target % 3 ** n')
    if not period == 2 * 3 ** (n - 1):
        raise AssertionError('Exact obligation: period == 2 * 3 ** (n - 1)')
    return (k, period)


def lift_family():
    T, z, d, abc = (53, 704, 1, (13, 22, 46))
    H = history(z, 3, 5000)
    R = fork_data(H, 3, d, *abc)
    B = bank_data(H, R)
    kbar = R['g'] * B['K'][0]
    if not v2(kbar) == R['contacts'][0]:
        raise AssertionError("Exact obligation: v2(kbar) == R['contacts'][0]")
    O, E = (sum(H[1][:T]), H[3][T])
    k, period = exponent(H[0][T] - 1, O)
    if not (H[0][T] == 35229 and H[1][T] == 0):
        raise AssertionError('Exact obligation: H[0][T] == 35229 and H[1][T] == 0')
    ds = [v2(x) for x in H[0][:T]]
    starts = (13, 14, 22, 23, 46, 47)
    for a in starts:
        if not all((3 * ds[t] - 2 * (t - a) <= 3 * ds[a] for t in range(a, T))):
            raise AssertionError(
                'Exact obligation: all((3 * ds[t] - 2 * (t - a) <= 3 * ds[a] for t in range(a, T)))'
            )
        if not 3 - 2 * (T - a) <= 3 * ds[a]:
            raise AssertionError('Exact obligation: 3 - 2 * (T - a) <= 3 * ds[a]')
    if not B['completion_modulus'] == odd(R['alpha'] * R['g']) // gcd(
        odd(R['alpha'] * R['g']), odd(kbar)
    ):
        raise AssertionError(
            "Exact obligation: B['completion_modulus'] == odd(R['alpha'] * R['g']) // gcd(odd(R['alpha'] * R['g']), odd(kbar))"
        )
    S = zero_gamma_setup(R, B)
    root = Fraction(2**T - E, 3**O)
    f = (root.denominator, -root.numerator)
    pre = (f[0] * S['G'][1] - f[1] * S['G'][0], S['F'][0] * f[1] - S['F'][1] * f[0])
    gg = gcd(*pre)
    u, v = (x // gg for x in pre)
    t = -u - S['B'] * v
    Cstar = abs(u) + abs(v) + abs(t)
    raw = [u * x + v * y for x, y in zip(S['F'], S['G'])]
    h = gcd(*raw)
    if not tuple((x // h for x in raw)) in (f, tuple((-x for x in f))):
        raise AssertionError(
            'Exact obligation: tuple((x // h for x in raw)) in (f, tuple((-x for x in f)))'
        )
    if not Cstar == 45195604084798:
        raise AssertionError('Exact obligation: Cstar == 45195604084798')
    lifts = []
    for j in (1, 2, 3, 4, 7):
        zz = z + (1 << T) * j
        HH = history(zz, 3, 10000)
        if not HH[0][-1] in (2, 3):
            raise AssertionError('Exact obligation: HH[0][-1] in (2, 3)')
        RR = fork_data(HH, 3, d, *abc)
        BB = bank_data(HH, RR)
        dds, pd = pd_times(HH[0], len(HH[0]) - 1)
        if not (
            RR['contacts'] == R['contacts']
            and RR['U'] == R['U']
            and (RR['V'] == R['V'])
        ):
            raise AssertionError(
                "Exact obligation: RR['contacts'] == R['contacts'] and RR['U'] == R['U'] and (RR['V'] == R['V'])"
            )
        if not RR['g'] * BB['K'][0] == kbar:
            raise AssertionError("Exact obligation: RR['g'] * BB['K'][0] == kbar")
        delta = RR['alpha'] * RR['g']
        if not BB['completion_modulus'] == odd(delta) // gcd(odd(delta), odd(kbar)):
            raise AssertionError(
                "Exact obligation: BB['completion_modulus'] == odd(delta) // gcd(odd(delta), odd(kbar))"
            )
        bad = []
        for a in starts:
            if not pd[a]:
                bad.append(
                    (
                        a,
                        next(
                            (
                                t
                                for t in range(a + 1, len(dds))
                                if 3 * dds[t] - 2 * (t - a) > 3 * dds[a]
                            )
                        ),
                    )
                )
        lifts.append(
            dict(
                lift=j,
                seed=zz,
                steps=len(HH[1]),
                all_required_pd=not bad,
                pd_violations=bad,
                g=RR['g'],
                alpha=RR['alpha'],
                kappa=BB['K'][0],
                completion_modulus=BB['completion_modulus'],
                nonzero_gamma_pure_cost_lower=(BB['completion_modulus'] + B['B'] - 1)
                // B['B'],
            )
        )
    result = dict(
        T=T,
        ones=O,
        prefix_deposit=E,
        endpoint_base=H[0][T],
        exponent_residue=k,
        exponent_period=period,
        starts=abc,
        fixed_bank=R,
        kbar=kbar,
        fixed_cost_threshold=Cstar,
        tail_root=str(root),
        tail_root_form=f,
        tail_root_weights=(u, v, t),
        zero_gamma_rows=(S['F'], S['G']),
        tail_root_Q_over_seed_limit=str(Fraction(3**O, sum(map(abs, f)))),
        lifts=lifts,
    )
    return result
