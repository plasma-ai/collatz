"""Same-source first tests for common-slope macro banks and global mergers."""

from __future__ import annotations

import math

from .bank_checks import (
    core,
    data,
    future,
    macro_data,
    partition,
    replay,
    switch_terms,
    v,
    zres,
)
from .checking import need

OUT = {}


def least_exponent(w, f=2):
    """Invert 9^j, then impose the original N=20 (mod 30) lattice."""
    guarded = tuple(w) + (f,)
    t, o, E = data(guarded)
    xi = (-E * pow(3**o, -1, 2**t)) % 2**t
    target = ((22 * xi + 7) * pow(7, -1, 2 ** (t + 1))) % 2 ** (t + 1)
    need((target % 8 == 1), 'literal_banks: target % 8 == 1')
    j = 0
    for bit in range(t - 2):
        mod = 2 ** (bit + 4)
        if pow(9, j, mod) != target % mod:
            j += 2**bit
        need(
            (pow(9, j, mod) == target % mod),
            'literal_banks: pow(9, j, mod) == target % mod',
        )
    N0 = 2 * j
    period = 2 ** (t - 1)
    N = N0 + period * ((5 - N0) * pow(period, -1, 15) % 15)
    need(
        (N >= 20 and N % 30 == 20 and v(N) in (1, 2)),
        'literal_banks: N >= 20 and N % 30 == 20 and (v(N) in (1, 2))',
    )
    actual, _ = future(zres(N, 512), 512)
    need((actual[: len(w)] == list(w)), 'literal_banks: actual[:len(w)] == list(w)')
    return N, actual


def macro_bank(N, code, baseline):
    """Each code letter is 23 or 32; original N fixed through every cut."""
    blocks = [(2, 3) if x else (3, 2) for x in code]
    w = sum(blocks, ())
    m = len(blocks)
    T, O, E = data(w)
    cbase = 2979 if baseline else 2187
    sign = -1 if baseline else 1
    selected = [j for j, x in enumerate(code) if x != baseline]
    bank = cbase * 3**O + sign * 91080 * sum(
        2 ** (7 * j) * 3 ** (5 * (m - 1 - j)) for j in selected
    )
    need(
        (bank == 115 * (22 * E - 7 * 3**O) + (7 * 115 + cbase) * 2**T),
        'literal_banks: bank == 115 * (22 * E - 7 * 3 ** O) + (7 * 115 + cbase) * 2 ** T',
    )
    mod = 2**512
    src = 805 * pow(3, N + O, mod)
    rhs = (src + bank) % mod
    z = zres(N, 512)
    precision = 512
    for d in w:
        need((v(z) == d), 'literal_banks: v(z) == d')
        z = ((3**d * z + 2**d) >> (d + 1)) % 2 ** (precision - d - 1)
        precision -= d + 1
    need((v(z) in (2, 3)), 'literal_banks: v(z) in (2, 3)')
    endpoint = 115 * (22 * z + 7) + cbase
    need(
        (rhs == 2**T * endpoint % mod), 'literal_banks: rhs == 2 ** T * endpoint % mod'
    )
    # All coefficients have the claimed fixed prime support.
    S = (2, 3, 5, 11, 23, 331)
    need((core(805, S) == 7), 'literal_banks: core(805, S) == 7')
    need(
        (core(cbase, S) == core(91080, S) == 1),
        'literal_banks: core(cbase, S) == core(91080, S) == 1',
    )
    bank_values = [cbase * 3**O] + [
        sign * 91080 * 2 ** (7 * j) * 3 ** (5 * (m - 1 - j)) for j in selected
    ]
    threes = [N + O] + [v(x, 3) for x in bank_values]
    need(
        (len(set(threes)) == len(threes)),
        'literal_banks: len(set(threes)) == len(threes)',
    )
    need(
        (all(x > y for x, y in zip(threes, threes[1:]))),
        'literal_banks: all((x > y for x, y in zip(threes, threes[1:])))',
    )
    need(
        (sum(abs(x) for x in bank_values) <= 3771 * 3**O),
        'literal_banks: sum((abs(x) for x in bank_values)) <= 3771 * 3 ** O',
    )
    need((3771 < 805 * 3**20), 'literal_banks: 3771 < 805 * 3 ** 20')
    need((math.gcd(805, cbase) == 1), 'literal_banks: math.gcd(805, cbase) == 1')
    need(
        (math.prod(core(x, S) for x in bank_values) == 1),
        'literal_banks: math.prod((core(x, S) for x in bank_values)) == 1',
    )
    return dict(
        N=N,
        code=''.join(map(str, code)),
        T=T,
        O=O,
        baseline=baseline,
        pulses=len(selected),
        dimension=len(selected) + 2,
        q=v(rhs),
        source_coefficient=805,
        initial_coefficient=cbase,
        pulse_coefficient=sign * 91080,
        hypothetical_12bit_residual=T - math.log2(7 * 3**O) / 20 - 12 * len(selected),
        note='N contribution deliberately not evaluated as a huge power; no uniform-price claim',
    )


def run():
    w = tuple(map(int, '2323332'))
    N, actual = least_exponent(w)
    _, ts = switch_terms(w)
    local, lp = partition(ts)
    glob, gp = partition(ts, None)
    need(
        (local == 64**3 and glob == 64 * 2963),
        'literal_banks: local == 64 ** 3 and glob == 64 * 2963',
    )
    # Explicit denominator and coefficient of the new merger.
    merged = sum(ts)
    reduced = merged // (2 ** v(merged) * 3 ** v(merged, 3))
    need((core(merged) == 2963), 'literal_banks: core(merged) == 2963')
    OUT['actual_global_merger'] = dict(
        N=N,
        word='2323332',
        terminal_depth=2,
        actual_word=''.join(map(str, actual)),
        T=data(w)[0],
        O=data(w)[1],
        normalized_coefficient=reduced,
        v11_coefficient=v(reduced, 11),
        outside_core=2963,
        local_cost=local,
        global_cost=glob,
        saving_bits=math.log2(local / glob),
        local_partition=lp,
        global_partition=gp,
    )
    rows = []
    for code in [(0, 0), (0, 1), (1, 0, 1), (0, 1, 1, 0), (0, 1, 1, 0, 1, 0, 0, 1)]:
        w = sum(((2, 3) if x else (3, 2) for x in code), ())
        NN, _ = least_exponent(w)
        for baseline in (0, 1):
            rows.append(macro_bank(NN, code, baseline))
        # Complementing the two banks gives a geometric identity, not
        # a second independent dyadic condition.
        m = len(code)
        geometric = sum(128**j * 243 ** (m - 1 - j) for j in range(m))
        need(
            (115 * geometric == 243**m - 128**m),
            'literal_banks: 115 * geometric == 243 ** m - 128 ** m',
        )
        need(
            (91080 * geometric == 792 * (243**m - 128**m)),
            'literal_banks: 91080 * geometric == 792 * (243 ** m - 128 ** m)',
        )
    OUT['same_source_common_slope'] = rows
    OUT['original_fixture_common_slope'] = macro_bank(122420, (0, 0), 0)
    nonpowers = []
    for m in (8, 16, 32, 64):
        # An explicit ordinary nonpower for every m, retaining one root
        # throughout (32)^m and a depth-three terminal anchor.
        k0 = 136 * pow(2 ** (7 * m + 4), -1, 805) % 805
        if k0 % 2 == 0:
            k0 += 805
        for k in (k0, k0 + 1610, k0 + 3220):
            z = (2 ** (7 * m + 4) * k - 136) // 115
            need((z % 7 == 0), 'literal_banks: z % 7 == 0')
            U = (22 * z + 7) // 7
            if U % 3:
                break
        need((U > 1 and U % 3), 'literal_banks: U > 1 and U % 3')
        end = replay(z, (3, 2) * m)[-1]
        need((v(end) == 3), 'literal_banks: v(end) == 3')
        need(
            (115 * (22 * z + 7) + 2187 == 22 * 2 ** (7 * m + 4) * k),
            'literal_banks: 115 * (22 * z + 7) + 2187 == 22 * 2 ** (7 * m + 4) * k',
        )
        nonpowers.append(
            dict(
                m=m,
                T=7 * m,
                U_bits=U.bit_length(),
                source_v3=0,
                source_core_bits=core(7 * U).bit_length(),
                relaxed_residual=7 * m - math.log2(805 * U * 3 ** (5 * m)) / 20,
                same_root_verified=True,
            )
        )
    OUT['nonpower_common_slope'] = nonpowers
    # Periodic-past fixture parameters are carried unchanged. The test
    # permits a composite future macro, so even an empty future is literal.
    periodic = []
    fixtures = [
        ('23', 58, 68),
        ('23', 59, 76),
        ('223', 151, 268),
        ('223', 149, 352),
        ('223', 213, 940),
        ('233', 33, 2512),
        ('233', 37, 2044),
    ]
    for us, n, C in fixtures:
        u = tuple(map(int, us))
        t, o, E = data(u)
        Q = 3**o - 2**t
        root, rem = divmod(C * 2 ** (n * t) - E, Q)
        need((not rem and root > 0), 'literal_banks: not rem and root > 0')
        endpoint, rem = divmod(C * 3 ** (n * o) - E, Q)
        need(
            (not rem and endpoint > root), 'literal_banks: not rem and endpoint > root'
        )
        need((v(endpoint) in (2, 3)), 'literal_banks: v(endpoint) in (2, 3)')
        need(
            (replay(root, u * n)[-1] == endpoint),
            'literal_banks: replay(root, u * n)[-1] == endpoint',
        )
        need(
            (all((2 * root - 1) % 3**d for d in (2, 3))),
            'literal_banks: all(((2 * root - 1) % 3 ** d for d in (2, 3)))',
        )
        need(
            (v(root) == 3 or root % 3 != 0),
            'literal_banks: v(root) == 3 or root % 3 != 0',
        )
        w, _ = future(endpoint)
        # Verify literal first-boundary condition, not merely the power formula.
        cuts = replay(root, u * n)
        O = 0
        first = None
        for j, zz in enumerate(cuts):
            k = 0
            while 3**k <= 2 ** zz.bit_length():
                k += 1
            if O >= k and first is None:
                first = j
            if j < len(u) * n:
                O += (u * n)[j]
        need((first == len(u) * n), 'literal_banks: first == len(u) * n')
        B = 7 * Q - 22 * E
        need(
            (Q * (22 * endpoint + 7) == 22 * C * 3 ** (n * o) + B),
            'literal_banks: Q * (22 * endpoint + 7) == 22 * C * 3 ** (n * o) + B',
        )
        row = dict(
            u=us,
            n=n,
            C=C,
            t=t,
            o=o,
            Q=Q,
            future=''.join(map(str, w)),
            first_boundary_verified=True,
        )
        if w:
            # Whole actual future as one macro: costs stay visible.
            d = macro_data(tuple(w))
            R, cm = d['Q'], d['centre_num']
            last = replay(endpoint, w)[-1]
            lhs = Q * 2 ** d['t'] * (R * (22 * last + 7) + cm)
            rhs = R * 22 * C * 3 ** (n * o + d['o']) + (R * B + Q * cm) * 3 ** d['o']
            need((lhs == rhs), 'literal_banks: lhs == rhs')
            row.update(
                macro_Q=R,
                source_coefficient=R * 22 * C,
                initial_coefficient=R * B + Q * cm,
                source_outside_core=core(R * 22 * C),
                initial_outside_core=core(R * B + Q * cm),
            )
        periodic.append(row)
    OUT['periodic_fixed_parameters'] = periodic
