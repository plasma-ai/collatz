"""Finite sufficient inverse-carry banks and exact ternary source covers.

Neither the carry cap nor the extra odd-step cap is a bound on all
possible inverse paths. Coverage counts do not prove infinite exhaustion.
"""

from .checks import require as check

import itertools


def block_next(state, d, cap):
    states = {state: ()}
    for a in (2,) + (1,) * (d - 1):
        new = {}
        for (s, carry), path in states.items():
            for b in range(1, cap - s + a + 1):
                sp = s + b - a
                if sp < 0:
                    continue
                num = 2**b * carry + 2**sp - 1
                if num % 3 == 0:
                    new[sp, num // 3] = path + (b,)
        states = new
    return states


def inverse_data(path):
    twos = 0
    offset = 0
    for j, e in enumerate(path):
        twos += e
        offset = 2**e * offset + 3**j
    return (twos, offset)


def bank(cap):
    families = {}
    for ww in itertools.product((2, 3), repeat=2):
        states = {(0, 0): ()}
        for d in ww:
            new = {}
            for state, path in states.items():
                for sp, pp in block_next(state, d, cap).items():
                    new[sp] = path + pp
            states = new
        aa = tuple((a for d in ww for a in (2,) + (1,) * (d - 1)))
        A, D = inverse_data(aa)
        p = 3 ** len(aa)
        for (s, carry), path in states.items():
            E, F = inverse_data(path)
            check(len(path) == len(aa), 'len(path) == len(aa)')
            check(
                E == A + s and 2**s * D - F == p * carry,
                'E == A + s and 2 ** s * D - F == p * carry',
            )
        families[ww] = states
    common = set.intersection(*(set(v) for v in families.values()))
    witnesses = [
        {
            'state': st,
            'paths': [
                {'reverse_blocks': ww, 'inverse_exponents': fam[st]}
                for ww, fam in families.items()
            ],
        }
        for st in sorted(common)
    ]
    return (sorted(common), witnesses)


def cover(cap, extra):
    states, witnesses = bank(cap)
    cylinders = {}
    candidates = 0
    for r in range(1, extra + 1):
        mod = 3**r
        for s, carry in states:
            maxE = (mod - 1).bit_length() - 1 - s
            while maxE >= 0 and 2 ** (s + maxE) >= mod:
                maxE -= 1
            if maxE < r:
                continue

            def visit(j, E, D, path):
                nonlocal candidates
                if j == r:
                    candidates += 1
                    coef = 2 ** (s + E)
                    C = 2**E * carry - D
                    residue = -C * pow(coef, -1, mod) % mod
                    if any(((h, residue % 3**h) in cylinders for h in range(1, r + 1))):
                        return
                    threshold = max(1, -C // coef + 1, C // (mod - coef) + 1)
                    cylinders[r, residue] = {
                        'r': r,
                        'residue': residue,
                        'state': [s, carry],
                        'extension': path,
                        'coefficient': coef,
                        'constant': C,
                        'denominator': mod,
                        'threshold': threshold,
                        'total_extra_twos': E,
                        'total_cost_difference': s + E,
                    }
                    n0 = residue + mod * max(0, (threshold - residue + mod - 1) // mod)
                    for n in (n0, n0 + mod):
                        y = 2**s * n + carry
                        for e in path:
                            check((2**e * y - 1) % 3 == 0, '(2 ** e * y - 1) % 3 == 0')
                            y = (2**e * y - 1) // 3
                            check(y > 0, 'y > 0')
                        check(
                            mod * y == coef * n + C and 0 < y < n,
                            'mod * y == coef * n + C and 0 < y < n',
                        )
                    return
                for e in range(1, maxE - E - (r - j - 1) + 1):
                    visit(j + 1, E + e, 2**e * D + 3**j, path + (e,))

            visit(0, 0, 0, ())
    modulus = 3**extra
    covered = sum((3 ** (extra - r) for r, residue in cylinders))

    def is_covered(n):
        return any(((r, n % 3**r) in cylinders for r in range(1, extra + 1)))

    first_holes = []
    for n in range(modulus):
        if not is_covered(n):
            first_holes.append(n)
            if len(first_holes) == 12:
                break
    named = {str(n): is_covered(n) for n in (1, 27, 16324603, 1644539, 188629308582567)}
    return {
        'cap': cap,
        'extra_odd_steps': extra,
        'bank': witnesses,
        'candidates': candidates,
        'cylinders': list(cylinders.values()),
        'covered': covered,
        'modulus': modulus,
        'uniform_threshold': max(
            (c['threshold'] for c in cylinders.values()), default=1
        ),
        'first_uncovered_residues': first_holes,
        'named_phase_covered': named,
    }


def run():
    reports = []
    for cap, extra, count, modulus in (
        (2, 8, 3219, 6561),
        (4, 10, 29409, 59049),
        (8, 12, 268710, 531441),
    ):
        report = cover(cap, extra)
        check(
            (report['covered'], report['modulus']) == (count, modulus),
            'declared disjoint residue-cover count',
        )
        check(
            report['first_uncovered_residues'][0] == 0,
            'zero ternary class is not covered by this bank',
        )
        reports.append(report)
    check(len(reports[-1]['bank']) == 17, 'declared universal affine bank')
    check(reports[-1]['candidates'] == 104979, 'declared extension domain')
    return reports
