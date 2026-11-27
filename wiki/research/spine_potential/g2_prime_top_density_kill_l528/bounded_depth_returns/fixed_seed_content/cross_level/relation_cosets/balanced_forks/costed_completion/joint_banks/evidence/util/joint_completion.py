"""Exact joint completion checks. Called by ../main.py; all failures survive python -O."""

from __future__ import annotations


def run():
    import sys
    from pathlib import Path

    util = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
    sys.path.insert(0, str(util))
    import sys
    from fractions import Fraction
    from math import gcd
    from pathlib import Path

    from completion import bank_data
    from forks import fork_data, xgcd
    from histories import history, odd, pd_times, v2

    out = []
    for z in (704, 704 + 2 * 2**53):
        H = history(z, 3, 10000)
        ds, pd = pd_times(H[0], len(H[0]) - 1)
        if H[0][-1] not in (2, 3):
            raise AssertionError('Exact obligation: H[0][-1] in (2, 3)')
        rs = [
            fork_data(H, 3, d, *abc)
            for d, abc in [(1, (13, 22, 46)), (2, (12, 37, 41))]
        ]
        if not all((pd[t] and pd[t + 1] for r in rs for t in r['starts'])):
            raise AssertionError(
                "Exact obligation: all((pd[t] and pd[t + 1] for r in rs for t in r['starts']))"
            )
        ks = [bank_data(H, r)['K'][0] for r in rs]
        F, G = [r['F'] for r in rs]
        u, v = (2, -17)
        A = u * F[0] + v * G[0]
        e = u * (z * F[0] + F[1]) + v * (z * G[0] + G[1])
        q = odd(e)
        k, x, y = xgcd(*ks)
        d = gcd(k, q)
        possible = A % d == 0
        rec = dict(
            z=z,
            contacts=[r['contacts'] for r in rs],
            near_cycle=[r[s] for r in rs for s in ('gw1', 'gw2')],
            difference_gcds=[r['g'] for r in rs],
            kernel_multipliers=ks,
            kernel_gcd=k,
            eval=e,
            odd_eval=q,
            joint_gcd=d,
            pure_possible=possible,
            primitive_leading_modulus=k // d,
        )
        if possible:
            qm = q // d
            h = -A // d * pow(k // d, -1, qm) % qm if qm > 1 else 0
            if h > qm // 2:
                h -= qm
            t, s = (x * h, y * h)
            An = A + t * ks[0] + s * ks[1]
            Bn = e - z * An
            if not An % q == 0:
                raise AssertionError('Exact obligation: An % q == 0')
            gg = gcd(An, Bn)
            ep = e // gg
            if not odd(ep) == 1:
                raise AssertionError('Exact obligation: odd(ep) == 1')
            rec['completion'] = {
                'weights': [u, v, t, s],
                'cost': abs(u) + abs(v) + abs(t) + abs(s),
                'primitive': [An // gg, Bn // gg],
                'value': ep,
                'Q': str(Fraction(2 ** v2(ep), (abs(An) + abs(Bn)) // gg)),
            }
            ap = An // q
            if not Fraction(2 ** v2(ep), (abs(An) + abs(Bn)) // gg) == Fraction(
                2 ** v2(e), abs(ap) + abs(e // q - z * ap)
            ):
                raise AssertionError(
                    'Exact obligation: Fraction(2 ** v2(ep), (abs(An) + abs(Bn)) // gg) == Fraction(2 ** v2(e), abs(ap) + abs(e // q - z * ap))'
                )
            am = k // d
            ar = A // d * pow(q // d, -1, am) % am if am > 1 else 0
            if not (ap - ar) % am == 0:
                raise AssertionError('Exact obligation: (ap - ar) % am == 0')
            rec['primitive_leading_residue'] = ar
        small = []
        for t in range(-5, 6):
            for s in range(-5, 6):
                if abs(t) + abs(s) <= 5 and (A + t * ks[0] + s * ks[1]) % q == 0:
                    small.append([t, s])
        rec['zero_completions_cost_le_5'] = small
        out.append(rec)
    return out
