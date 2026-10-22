"""Exact evidence for primitive quadratic-symbol reset transport.

Run from the repository root:
uv run --no-sync python \
wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/\
reciprocity_transport/evidence/main.py

Default and --quick have identical coverage, normally taking a few seconds.
Exact integers, stdlib and tools only; assets resolve beside this file.
No output files are written. The finite domains and universal algebra are
documented on the owning pages. Pd checks use the infinite score envelope;
they do not test H1 or any source theorem.
"""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Fail a mathematical obligation even under optimized Python."""
    if not condition:
        raise ArithmeticError(message)


def jacobi(a: int, n: int) -> int:
    """Evaluate a Jacobi symbol by Euclidean reciprocity."""
    require(n > 0 and n % 2 == 1, 'positive odd Jacobi denominator')
    a %= n
    result = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def prime_symbol(a: int, p: int) -> int:
    """Used only after trial division or for the stated primes 7,23,31,89."""
    residue = pow(a % p, (p - 1) // 2, p)
    require(residue in (0, 1, p - 1), 'Euler prime-symbol range')
    return -1 if residue == p - 1 else residue


def jacobi_factored(a: int, n: int) -> int:
    """Evaluate independently by trial factorization and Euler criteria."""
    require(n > 0 and n % 2 == 1, 'factorization denominator')
    result, p = 1, 3
    while p * p <= n:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        if exponent:
            result *= prime_symbol(a, p) ** exponent
        p += 2
    if n > 1:
        result *= prime_symbol(a, n)
    return result


def v2(n: int) -> int:
    """Return the exact binary valuation of a positive integer."""
    require(n > 0, 'positive valuation input')
    return (n & -n).bit_length() - 1


def step(n: int, sign: int = 1) -> int:
    """Take one actual shortcut step for the chosen carrier sign."""
    return (3 * n + sign) // 2 if n % 2 else n // 2


def reset(n: int, sign: int = 1) -> dict[str, int]:
    """Follow an odd run and an even run, checking primitive transport."""
    require(sign in (-1, 1) and n > 0 and n % 2 == 1, 'positive odd signed reset start')
    d = v2(n + sign)
    m = (n + sign) // 2**d
    after_odd = 3**d * m - sign
    e = v2(after_odd)
    nxt = after_odd // 2**e
    require(nxt + sign > 0, 'nonzero next signed core')
    D = v2(nxt + sign)
    mp = (nxt + sign) // 2**D
    state = n
    for time in range(d + e):
        require(state % 2 == int(time < d), 'actual maximal run guards')
        state = step(state, sign)
    require(state == nxt, 'actual reset endpoint')
    k = 2**e - 1
    r = gcd(m, mp)
    require(m % 2 == mp % 2 == 1, 'normalized odd integer cores')
    require(2 ** (D + e) * mp == 3**d * m + sign * k, 'literal signed reset carrier')
    require(r == gcd(m, k), 'exact common content')
    a, b, c = m // r, mp // r, k // r
    value = jacobi(b, a)
    expected = jacobi(2, a) ** (D + e) * jacobi(sign * c, a)
    require(value == expected and value in (-1, 1), 'primitive reset symbol')
    return {
        'd': d,
        'e': e,
        'D': D,
        'm': m,
        'mp': mp,
        'k': k,
        'r': r,
        'nxt': nxt,
        'symbol': value,
    }


def pd_cutoff(n: int) -> int:
    """Certify every pd comparison, including the unbounded tail."""
    left, right, H = (n + 1) ** 3, 1, 0
    while left >= right:
        left *= 27
        right *= 32
        H += 1
    require((n + 1) ** 3 * 27**H < 32**H, 'strict infinite-tail cutoff')
    state, initial = n, 3 * v2(n + 1)
    for time in range(H):
        require(3 * v2(state + 1) - 2 * time <= initial, 'all pre-cutoff pd scores')
        state = step(state)
    return H


def check_grids(checks: Checker) -> None:
    """Check the declared finite arithmetic domains with independent evaluations."""
    cases = 0
    for a in range(128):
        for n in range(1, 128, 2):
            require(
                jacobi(a, n) == jacobi_factored(a, n),
                'Euclidean versus factorized Jacobi',
            )
            cases += 1
    checks.check('8192 independent small Jacobi comparisons', cases == 8192)

    cases = one_gap = 0
    one_gap_signs = set()
    for n in range(3, 256, 2):
        state = n
        for _ in range(12):
            row = reset(state)
            if row['e'] == 1 and row['D'] >= 2:
                require(row['r'] == 1, 'unit carrier has no content')
                require(
                    row['symbol'] == (-1) ** (row['d'] * (row['D'] + 1)),
                    'one-gap supplementary law',
                )
                one_gap += 1
                one_gap_signs.add(row['symbol'])
            state = row['nxt']
            cases += 1
    checks.check(
        '1524 actual positive resets retain content and carrier', cases == 1524
    )
    checks.check(
        'one-gap comparison includes negative and positive cases',
        one_gap > 0 and one_gap_signs == {-1, 1},
    )

    cases, excluded = 0, []
    for d in range(1, 8):
        for m in range(1, 32, 2):
            after_odd = 3**d * m + 1
            if after_odd // 2 ** v2(after_odd) == 1:
                excluded.append((d, m))
                continue
            reset(2**d * m + 1, -1)
            cases += 1
    checks.check(
        '108 negative resets retain the sign factor and their own guards',
        cases == 108 and excluded == [(1, 1), (1, 5), (1, 21), (2, 7)],
    )

    cases = content_changes = 0
    for n in range(1, 128, 2):
        state = n
        m0 = (n + 1) // 2 ** v2(n + 1)
        A = B = C = 0
        old_g = m0
        for _ in range(6):
            row = reset(state)
            C = 3 ** row['d'] * C + 2**B * row['k']
            A += row['d']
            B += row['D'] + row['e']
            ms = row['mp']
            require(2**B * ms == 3**A * m0 + C, 'composed positive carry identity')
            g = gcd(m0, ms)
            require(g == gcd(m0, C), 'composed endpoint content')
            a = m0 // g
            value = jacobi(ms // g, a)
            expected = jacobi(2, a) ** B * jacobi(C // g, a)
            require(value == expected, 'composed endpoint symbol')
            residue = C % m0
            require(gcd(residue, m0) == g, 'fixed conductor content reconstruction')
            require(
                value == jacobi(2, a) ** (B % 2) * jacobi(residue // g, a),
                'fixed conductor endpoint reconstruction',
            )
            content_changes += int(g != old_g)
            old_g, state = g, row['nxt']
            cases += 1
    checks.check(
        '384 actual reset-prefix compositions and fixed-conductor reconstructions',
        cases == 384 and content_changes > 0,
    )


def check_small_controls(checks: Checker, data: dict) -> None:
    """Reconstruct the named failures of telescoping and pair invariance."""
    for key in ('triangle', 'pair_flip'):
        control = data[key]
        states, cores = control['states'], control['cores']
        require(len(states) == len(cores) == 3, 'three-state control')
        rows = [reset(state) for state in states[:2]]
        require([rows[0]['nxt'], rows[1]['nxt']] == states[1:], 'named reset states')
        require(
            [rows[0]['m'], rows[0]['mp'], rows[1]['mp']] == cores,
            'named primitive cores',
        )
        require(all(row['r'] == 1 for row in rows), 'control primitive pairs')
        require(
            [row['symbol'] for row in rows] == control['edge_symbols'],
            'named edge symbols',
        )
        for state in states:
            pd_cutoff(state)
    tri = data['triangle']
    a, _, c = tri['cores']
    endpoint = jacobi(c, a)
    checks.check(
        '43 to 49 to 37 defeats edge-to-endpoint telescoping',
        endpoint == tri['endpoint_symbol'] == -1
        and tri['edge_symbols'][0] * tri['edge_symbols'][1] == 1,
    )
    flip = data['pair_flip']
    checks.check(
        '33 to 25 to 19 defeats Psi invariance on primitive pairs',
        flip['edge_symbols'] == [1, -1] and all(m % 4 == 1 for m in flip['cores']),
    )
    row = reset(35)
    checks.check(
        '35 to 5 requires common-content removal',
        (row['m'], row['mp'], row['r'], row['symbol']) == (9, 3, 3, 1)
        and jacobi(row['mp'], row['m']) == 0,
    )


def check_deep_control(checks: Checker, control: dict) -> None:
    """Certify the deep primitive-pair failure and its complete pd futures."""
    depths, gaps = control['depths'], control['gaps']
    require(depths == [20, 22, 24] and gaps == [3, 5], 'deep control parameters')
    d0, d1, d2 = depths
    b0, b1 = d1 + gaps[0], d2 + gaps[1]
    C = 3**d1 * 7 + 2**b0 * 31
    modulus = 2 ** (b0 + b1 + 1)
    u = ((2 ** (b0 + b1) - C) * pow(3 ** (d0 + d1), -1, modulus)) % modulus
    m0 = u + control['parameter'] * modulus
    m1 = (3**d0 * m0 + 7) // 2**b0
    m2 = (3**d1 * m1 + 31) // 2**b1
    cores = [m0, m1, m2]
    require(cores == control['cores'], 'reconstruct named deep cores')
    states = [2**d * m - 1 for d, m in zip(depths, cores, strict=True)]
    rows = [reset(n) for n in states[:2]]
    require([row['e'] for row in rows] == gaps, 'deep maximal even gaps')
    require([row['nxt'] for row in rows] == states[1:], 'deep actual reset endpoints')
    require(all(row['r'] == 1 for row in rows), 'deep primitive content')
    require(
        [row['symbol'] for row in rows] == control['edge_symbols'], 'deep named symbols'
    )
    for row, p in zip(rows, [7, 31], strict=True):
        require(row['k'] == p, 'independent prime carrier')
        sign = (-1) ** (((row['m'] - 1) // 2) * ((p - 1) // 2))
        expected = jacobi(2, row['m']) ** (row['D'] + row['e'])
        expected *= sign * prime_symbol(row['m'], p)
        require(row['symbol'] == expected, 'independent prime-carrier phase')
    checks.check(
        'deep pd primitive pairs change symbol with fixed residues modulo eight',
        control['edge_symbols'] == [-1, 1] and all(m % 8 == 1 for m in cores),
    )
    cutoffs = [pd_cutoff(n) for n in states]
    require(cutoffs == control['pd_cutoffs'], 'named infinite-tail cutoffs')
    successor_cutoffs = [pd_cutoff(step(n)) for n in states]
    checks.check(
        'deep pd and lower-depth successor pd have certified whole futures',
        all(v2(step(n) + 1) == d - 1 for n, d in zip(states, depths, strict=True)),
    )
    print(f'Deep pd cutoffs: {cutoffs}; successor cutoffs: {successor_cutoffs}')


def check_matched_control(checks: Checker, control: dict) -> None:
    """Reconstruct opposite carrier phases with matching small residues."""
    d, D = control['depths']
    e, small_mod = control['gap'], control['residue_modulus']
    require((d, D, e, small_mod) == (20, 30, 11, 1680), 'matched control parameters')
    k = 2**e - 1
    modulus = 2 ** (D + e + 1)
    u = ((2 ** (D + e) - k) * pow(3**d, -1, modulus)) % modulus
    cores, values = [], []
    for t in control['parameters']:
        m = u + small_mod * modulus * t
        n = 2**d * m - 1
        row = reset(n)
        require((row['D'], row['e'], row['r']) == (D, e, 1), 'matched reset guards')
        require(
            [m % small_mod, row['mp'] % small_mod] == control['core_residues'],
            'both matched core residues',
        )
        phase = prime_symbol(m, 23) * prime_symbol(m, 89)
        phase *= (-1) ** (((m - 1) // 2) * ((k - 1) // 2))
        expected = jacobi(2, m) ** (D + e) * phase
        require(row['symbol'] == expected, 'independent composite-carrier phase')
        pd_cutoff(n)
        pd_cutoff(row['nxt'])
        pd_cutoff(step(n))
        cores.append(m)
        values.append(row['symbol'])
    checks.check(
        'same depths, gap and modulo-1680 cores allow opposite pd phases',
        cores == control['first_cores'] and values == control['symbols'] == [1, -1],
    )


def main() -> int:
    """Run the complete finite check and propagate every failure."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    data = json.loads(
        (Path(__file__).resolve().parent / 'assets' / 'witnesses.json').read_text()
    )
    check_grids(checks)
    check_small_controls(checks, data)
    check_deep_control(checks, data['deep_pair'])
    check_matched_control(checks, data['matched_residues'])
    print(
        'Scope: primitive arithmetic and finite controls; no H1 exclusion or source proof.'
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
