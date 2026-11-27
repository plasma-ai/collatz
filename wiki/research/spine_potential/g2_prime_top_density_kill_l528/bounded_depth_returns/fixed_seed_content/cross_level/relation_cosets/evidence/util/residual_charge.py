"""Symbolic positive lifts with constant residual deletion ratio 249.

Sources are exact integers defined symbolically and converge. The checker
uses modular exponentiation, never allocates 2**K, and needs no scratch data.
"""

from __future__ import annotations

from fractions import Fraction as Q
from math import gcd, lcm

from .checks import require
from .local_limits import vp
from .nested_banks import actual_trace, data


def run():
    h, pd = actual_trace(28)
    L = h[0].index(2)
    O = vp(h[2][L], 3)
    require((L, O) == (70, 41), 'retained prefix length and one count')
    require(
        ''.join(map(str, h[1][:L]))
        == '1101111101011011101111010011101101111110011110001010100010011100001000',
        'exact retained base word',
    )
    require(
        all(vp(h[0][j], 2) < L - j for j in range(L)),
        'every prefix depth survives a lift modulo two to the prefix length',
    )
    ts = [11, 14, 36, 42, 59]
    require(
        set(ts).issubset(pd) and max(ts) < L,
        'exact check: set(ts).issubset(pd) and max(ts) < L',
    )
    require([vp(h[0][t], 2) for t in ts] == [2, 3, 3, 3, 3], 'retained cut depths')
    old = data(h, ts)
    deleted = data(h, ts[1:])
    D = old['g'] * old['d']
    Ddel = deleted['g'] * deleted['d']
    require(
        (old, deleted) == ({'d': 6561, 'g': 4}, {'d': 14703201, 'g': 16}),
        "exact check: (old, deleted) == ({'d': 6561, 'g': 4}, {'d': 14703201, 'g': 16})",
    )
    require(
        D == 4 * 3**8 and Ddel == 16 * 3**11 * 83,
        'exact check: D == 4 * 3 ** 8 and Ddel == 16 * 3 ** 11 * 83',
    )
    q = Ddel // D
    index = deleted['d'] // old['d']
    normalized = Q(index, h[2][ts[1]] // h[2][ts[0]])
    require(
        (q, index, normalized) == (8964, 2241, Q(249)),
        'exact check: (q, index, normalized) == (8964, 2241, Q(249))',
    )
    Kstep = 82 * 3 ** (O + 10)
    odd_mod = 3 ** (O + 11) * 83
    require(pow(2, Kstep, odd_mod) == 1, 'exact check: pow(2, Kstep, odd_mod) == 1')
    mod_values = lcm(D, Ddel)
    mod_source = 2 ** max(ts) * mod_values
    sources = []
    for ell in (1, 2, 3):
        K = Kstep * ell
        modulus = 3**O * mod_source
        power = pow(2, K, modulus)
        require((power - 1) % 3**O == 0, 'exact check: (power - 1) % 3 ** O == 0')
        zr = (28 + 2**L * ((power - 1) // 3**O)) % mod_source
        vals = []
        for t in ts:
            numerator = h[2][t] * zr + h[3][t]
            require(numerator % 2**t == 0, 'exact check: numerator % 2 ** t == 0')
            vals.append(numerator // 2**t % mod_values)
        gf = gcd(D, *(z - vals[0] for z in vals[1:]))
        gd = gcd(Ddel, *(z - vals[1] for z in vals[2:]))
        require((gf, gd) == (4, 16), 'exact check: (gf, gd) == (4, 16)')
        require(
            D // gf == 6561 and Ddel // gd == 14703201,
            'exact check: D // gf == 6561 and Ddel // gd == 14703201',
        )
        contacts = [vp(h[0][a] - h[0][b], 2) for a, b in zip(ts, ts[1:])]
        require(
            all((b + k < L for b, k in zip(ts[1:], contacts))),
            'exact check: all((b + k < L for b, k in zip(ts[1:], contacts)))',
        )
        sources.append(
            dict(
                ell=ell,
                K=K,
                source_residue=zr,
                full_gcd=gf,
                deleted_gcd=gd,
                normalized_deletion_index=normalized,
            )
        )
    return dict(
        original_seed=28,
        terminal_time=L,
        terminal_ones=O,
        word=''.join(map(str, h[1][:L])),
        cuts=ts,
        depths=[vp(h[0][t], 2) for t in ts],
        q=q,
        I=index,
        normalized_index=normalized,
        K_step=Kstep,
        source_formula='28 + 2^L (2^K - 1) / 3^O',
        reciprocal_prefix_bound='L * 3^O * 2^(1-K)',
        source_residue_modulus=mod_source,
        checks=sources,
    )
