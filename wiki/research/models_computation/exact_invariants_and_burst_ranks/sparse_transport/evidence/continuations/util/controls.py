"""Exact exit-vs-payment witnesses, native controls and parity repetition test."""

from __future__ import annotations

from codes.util.windows import run_path

from .common import require


def vp(n, p=2):
    require(n, 'controls: n')
    n = abs(n)
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def step(n, a=3, b=1):
    return (a * n + b) // 2 if n % 2 else n // 2


def rank(n):
    n >>= vp(n)
    n += 1
    while n % 3 == 0:
        n = 2 * (n // 3)
    return n


def exits():
    rows = []
    for code in [[19], [19] * 2, [19] * 3, [19, 20], [20, 19] * 3, [19, 21, 20] * 2]:
        z0, R, zs = run_path(code, full_words=True)
        exit_clock = 15 + sum(k + 11 for k in code)
        x = R - 1
        first_paid = None
        for t in range(exit_clock + 301):
            if t == exit_clock:
                require(x == 3 * zs[-1] - 22, 'controls: x == 3 * zs[-1] - 22')
            if rank(x) < R:
                first_paid = t
                break
            x = step(x)
        z = zs[-1]
        k = vp(z)
        guard = k >= 7 and (3 ** (k - 6) * (z // 2**k) - 1025) % 2048 == 0
        require(not (k >= 19 and guard), 'controls: not (k >= 19 and guard)')
        require(rank(3 * z - 22) >= R, 'controls: rank(3 * z - 22) >= R')
        require(
            first_paid is not None and first_paid > exit_clock,
            'controls: first_paid is not None and first_paid > exit_clock',
        )
        rows.append(
            {
                'code': code,
                'R': R,
                'Z0': z0,
                'Z_exit': z,
                'next_center': k,
                'exit_clock': exit_clock,
                'exit_rank': rank(3 * z - 22),
                'first_paid_clock': first_paid,
            }
        )
    return rows


def burst(n, a, b):
    while n % 2:
        n = step(n, a, b)
    while n % 2 == 0:
        n //= 2
    return n


def controls():
    native = [(3, -1, [5]), (3, -1, [17, 41]), (5, 1, [13]), (5, 1, [17, 27])]
    rows = []
    for a, b, cycle in native:
        require(
            [burst(x, a, b) for x in cycle] == cycle[1:] + cycle[:1],
            'controls: [burst(x, a, b) for x in cycle] == cycle[1:] + cycle[:1]',
        )
        for N in (8, 16, 32):
            visits = [
                sum(t % len(cycle) == j for t in range(N)) for j in range(len(cycle))
            ]
            energy = sum(x * x for x in visits)
            require(
                len(cycle) * energy >= N * N, 'controls: len(cycle) * energy >= N * N'
            )
            rows.append(
                {'a': a, 'b': b, 'cycle': cycle, 'N': N, 'unit_atom_energy': energy}
            )
    for N in (8, 16, 32):
        require(
            sum(1 for _ in range(N)) == N, 'controls: sum((1 for _ in range(N))) == N'
        )
    return rows


def parity_repeats():
    count = 0
    rows = []
    for original in (27, 703, 6171, 77031, 837799):
        states, bits = ([], [])
        x = original
        while x != 1:
            require(x not in states, 'controls: x not in states')
            states.append(x)
            bits.append(x % 2)
            x = step(x)
        tested = 0
        for n in range(1, min(30, len(bits)) + 1):
            first = {}
            for j in range(len(bits) - n + 1):
                key = tuple(bits[j : j + n])
                if key in first:
                    i = first[key]
                    d = abs(states[j] - states[i])
                    require(
                        d > 0 and d % 2**n == 0, 'controls: d > 0 and d % 2 ** n == 0'
                    )
                    require(
                        2 ** (n + j) < 3**j * (original + 1),
                        'controls: 2 ** (n + j) < 3 ** j * (original + 1)',
                    )
                    tested += 1
                else:
                    first[key] = j
        count += tested
        rows.append(
            {
                'original': original,
                'nonterminal_length': len(states),
                'repeated_factors_checked': tested,
            }
        )
    return {'checks': count, 'orbits': rows}


def constants():
    require(3**190 > 2**301, 'controls: 3 ** 190 > 2 ** 301')
    require(3**5 < 2**8, 'controls: 3 ** 5 < 2 ** 8')
    require(620**310 < 2 * 619**310, 'controls: 620 ** 310 < 2 * 619 ** 310')
    require(2 * 620**2 < 2**20, 'controls: 2 * 620 ** 2 < 2 ** 20')
    require(
        3**70 < 2**111 and 3**71 > 2**112,
        'controls: 3 ** 70 < 2 ** 111 and 3 ** 71 > 2 ** 112',
    )
    require(
        3**388 < 2**615 and 3**778 > 2**1233,
        'controls: 3 ** 388 < 2 ** 615 and 3 ** 778 > 2 ** 1233',
    )
    return {
        'fair_code_score_threshold': 682,
        'union_bound_numerator': 2 * 620**2,
        'union_bound_denominator': 2**22,
        'Sturmian_largest_K': 70,
        'Thue_Morse_largest_a_plus_b': 388,
    }


def run_suite():
    return {
        'exit_witnesses': exits(),
        'controls': controls(),
        'parity_repeats': parity_repeats(),
        'constants': constants(),
    }
