"""Exact finite evidence for parity-cylinder separation.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/evidence/main.py

The full check exhausts M=2,4,8,16 and B=1,3,5,7 (263248 words),
checking each raw representative by direct shortcut iteration. It recomputes
all raw, terminal-odd and next-depth minima and all tied minimizing words.
It checks 64 finite global rational trajectories, carry-state distinctness,
and complete bounded-height joins through M=128. Only Python integers and
standard-library arithmetic are used, with the shared Checker harness.
Runtime is normally under a minute; memory is well below 2 GiB.

--quick omits the M=16 exhaustive census, uses global controls through M=8,
and runs height joins through M=16. Neither mode proves a cofinal estimate,
an infinite realizer, irrationality, or any verification tier.
"""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser
from util.height_search import bounded_prefixes, cylinders, height_test

ASSETS = Path(__file__).resolve().parent / 'assets'
DENOMINATORS = (1, 3, 5, 7)


def require(ok: bool, message: str) -> None:
    """Fail an arithmetic obligation even under optimized Python."""
    if not ok:
        raise ArithmeticError(message)


def valuation(value: int, prime: int = 2) -> int | None:
    """Return the exact valuation, with None for zero."""
    if value == 0:
        return None
    value = abs(value)
    if prime == 2:
        return (value & -value).bit_length() - 1
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def direct(Y: int, B: int, d: int, a: int, word: str) -> list[int]:
    """Iterate individual shortcut steps, rejecting any wrong parity."""
    anchors = [Y]
    for bit in word:
        for _ in range(d):
            require(Y % 2 == 1, 'an odd shortcut step has even input')
            Y = (3 * Y + B) // 2
        for _ in range(a - d + int(bit)):
            require(Y % 2 == 0, 'an even shortcut step has odd input')
            Y //= 2
        anchors.append(Y)
    return anchors


def polynomial(word: str, D: int, a: int) -> tuple[int, int]:
    """Evaluate the defining sum directly, without the discovery recursion."""
    M = len(word)
    powers = [D**i for i in range(M)]
    T = s = 0
    for j, bit in enumerate(word):
        T += (1 << (a * j + s)) * powers[M - 1 - j]
        s += int(bit)
    return T, 1 << (a * M + s)


def census(n: int, B: int) -> dict:
    """Recompute the complete three-cylinder census at one fixed scale."""
    M, d = 1 << n, n + 6
    D = 3**d
    a = D.bit_length() - 3
    F = D - (1 << d)
    DM = D**M
    require((1 << (a + 2)) < D < (1 << (a + 3)), 'wrong gap floor')
    require(a > d, 'run followed by a positive gap is required')
    inverse = pow(DM, -1, 1 << ((a + 1) * M + d + 2))
    best: list[int | None] = [None, None, None]
    rows: list[list[dict]] = [[], [], []]
    terminal_residues = set()
    t = valuation(B, 3)
    require(t is not None and t < d, 'carry distinctness hypothesis fails')
    power3 = 3**t

    for mask in range(1 << M):
        word = format(mask, f'0{M}b')
        T, N = polynomial(word, D, a)
        raw = (-B * F * T * inverse) % N
        anchors = direct(raw, B, d, a, word)
        K = anchors[-1]
        require(DM * raw == -B * F * T + N * K, 'cleared identity failed')
        require(T % 2 == 1 and T % 3 != 0, 'endpoint coefficient units failed')
        require(K % power3 == 0 and K % (3 * power3) != 0, 'carry 3-valuation')
        require(0 < K * N < DM * (N + 2 * B), 'real carry bound failed')
        terminal_residues.add(K % DM)

        for level, (extra, endpoint) in enumerate((
            (0, 0), (1, B), (d + 2, B * ((1 << (d + 1)) - 1)),
        )):
            modulus = N << extra
            R = ((N * endpoint - B * F * T) * inverse) % modulus
            Y = R if 2 * R < modulus else R - modulus
            delta = abs(Y)
            if best[level] is None or delta < best[level]:
                best[level], rows[level] = delta, []
            if delta == best[level]:
                rows[level].append({
                    'bits': word, 'T': T, 'N': N, 'modulus': modulus,
                    'residue': R, 'centered': Y, 'delta': delta,
                })

    require(len(terminal_residues) == 1 << M, 'terminal states merged')
    for level, winners in enumerate(rows):
        for row in winners:
            anchors = direct(row['centered'], B, d, a, row['bits'])
            row['anchors'] = anchors
            row['terminal_odd'] = bool(anchors[-1] % 2)
            row['terminal_depth'] = valuation(anchors[-1] + B)
            if level >= 1:
                require(row['terminal_odd'], 'odd refinement failed')
            if level == 2:
                require(row['terminal_depth'] == d + 1, 'next depth refinement')

    return {
        'n': n, 'M': M, 'd': d, 'D': D, 'a': a, 'F': F,
        'B': B, 'count': 1 << M, 'minima': best,
        'raw': rows[0], 'terminal_odd': rows[1], 'next_depth': rows[2],
    }


def global_control(row: dict) -> None:
    """Check a retained actual finite trajectory, its index, and literal height."""
    n, B, p = row['n'], row['B'], row['p']
    M, k = 1 << n, (1 << n) - 1
    require(gcd(p, B) == 1 and p * row['sign'] > 0, 'seed/sign convention')
    Y, position, ones, carry = p, 0, 0, 0
    anchors = []
    positions = []
    counts = []
    carries = []
    depths = []
    bits = []
    for j in range(2 * M):
        d = (j + 1).bit_length() - 1 + 6
        a = (3**d).bit_length() - 3
        bit = 0 if row['kind'] == 'short' else j % 2
        depths.append(d)
        bits.append(str(bit))
        anchors.append(Y)
        positions.append(position)
        counts.append(ones)
        carries.append(carry)
        require(valuation(Y + B) == d, 'actual anchor depth failed')
        for parity in [1] * d + [0] * (a - d + bit):
            require(Y % 2 == parity, 'global direct trajectory parity failed')
            if parity:
                Y = (3 * Y + B) // 2
                carry = 3 * carry + (1 << position)
                ones += 1
            else:
                Y //= 2
            position += 1
    require(position == row['parity_length'], 'global prefix length failed')
    d = n + 6
    D = 3**d
    a = D.bit_length() - 3
    F = D - (1 << d)
    T, N = polynomial(''.join(bits[k:k + M]), D, a)
    require(depths[k:k + M] == [d] * M, 'plateau indexing failed')
    require(depths[k + M] == d + 1, 'following run index failed')
    require(
        D**M * anchors[k] == -B * F * T + N * anchors[k + M],
        'global literal identity failed',
    )
    require(
        D**M * (anchors[k] + B) != -B * F * T + N * (anchors[k + M] + B),
        'the y versus y+1 mutation was not detected',
    )
    r, A, C = positions[k], counts[k], carries[k]
    require((1 << r) * anchors[k] == 3**A * p + B * C, 'prefix carry identity')
    require(0 <= C <= 2 * 3**A, 'finite real sum bound')
    require((1 << (r + k)) <= 3**A < (1 << (r + 3 * k)), 'actual E_k bound')
    require(
        abs(anchors[k]) * (1 << r) <= 3**A * (abs(p) + 2 * B),
        'same-seed literal height bound',
    )


def replay_height(row: dict) -> None:
    """Rebuild every interval hit and check its direct finite rejection."""
    actual = height_test(row['n'], row['B'], row['exponent'])
    require(actual == row, 'retained height join differs from complete reconstruction')
    require(not actual['survivors'] and not actual['short_survivors'], 'height witness survives')
    d, a, B, M = row['d'], row['a'], row['B'], row['M']
    require(
        row['prefix_length'] <= row['short_target'] <= M,
        'prefix does not precede both targets',
    )
    for candidate in row['candidates']:
        require(abs(candidate['Y']) <= (1 << row['exponent']), 'candidate too large')
        direct(candidate['Y'], B, d, a, candidate['word'])
    for outcome in row['outcomes']:
        anchors = direct(outcome['Y'], B, d, a, outcome['word'])
        require(anchors[-1] == outcome['terminal'], 'wrong failure endpoint')
        require(outcome['runs_checked'] == len(outcome['word']), 'wrong failure index')
        Y = anchors[-1]
        depth = valuation(Y + B)
        for target in (M, row['short_target']):
            require(len(outcome['word']) < target, 'failure does not reject this target')
            if depth == d:
                exit_value = ((3**d) * Y + B * ((3**d) - (1 << d))) // (1 << d)
                gap = valuation(exit_value)
                if len(outcome['word']) == target - 1:
                    allowed = exit_value % (1 << (a - d)) == 0
                else:
                    allowed = gap in (a - d, a - d + 1)
                require(not allowed, 'claimed failure admits an actual next hop')


def main() -> int:
    """Recompute the declared domain and propagate every failure."""
    args = evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    minima = json.loads((ASSETS / 'cylinder_minima.json').read_text())
    controls = json.loads((ASSETS / 'global_controls.json').read_text())
    searches = json.loads((ASSETS / 'height_search.json').read_text())
    expected_minima = {(n, B) for n in range(1, 5) for B in DENOMINATORS}
    expected_controls = {
        (n, B, kind, sign) for n in range(1, 5) for B in DENOMINATORS
        for kind in ('short', 'alternating') for sign in (1, -1)
    }
    expected_searches = {(n, B) for n in range(1, 8) for B in DENOMINATORS}
    checks.check('exact census asset domain', len(minima) == 16 and {
        (row['n'], row['B']) for row in minima
    } == expected_minima)
    checks.check('exact global-control asset domain', len(controls) == 64 and {
        (row['n'], row['B'], row['kind'], row['sign']) for row in controls
    } == expected_controls)
    checks.check('exact height-search asset domain', len(searches) == 28 and {
        (row['n'], row['B']) for row in searches
    } == expected_searches and all(
        row['exponent'] == 25 * (1 << row['n']) // 8 for row in searches
    ))
    if not checks.passed:
        return checks.finish()

    words = 0
    last_n = 3 if args.quick else 4
    for row in minima:
        if row['n'] > last_n:
            continue
        actual = census(row['n'], row['B'])
        words += actual['count']
        checks.check(f"M={row['M']}, B={row['B']}: full minima and literal controls", actual == row)
        checks.check(
            f"M={row['M']}, B={row['B']}: finite 2^(6M) threshold",
            actual['minima'][0] > (1 << (6 * row['M'])),
        )
        H = actual['minima'][0]
        expected = sorted((r['centered'], r['bits']) for r in actual['raw'])
        checks.check(
            f"M={row['M']}, B={row['B']}: exact-boundary interval join",
            bounded_prefixes(row['d'], row['B'], row['M'], H) == expected
            and not bounded_prefixes(row['d'], row['B'], row['M'], H - 1),
        )
    checks.check('complete enumerated word count', words == (1104 if args.quick else 263248))

    control_count = 0
    for row in controls:
        if row['n'] <= last_n:
            global_control(row)
            control_count += 1
    checks.check('global finite trajectory controls', control_count == (48 if args.quick else 64))
    search_count = 0
    for row in searches:
        if row['n'] <= (4 if args.quick else 7):
            replay_height(row)
            search_count += 1
    checks.check('complete bounded-height joins and direct rejections', search_count == (16 if args.quick else 28))

    # The carry residue theorem explicitly assumes D does not divide B.
    d = 7
    D = 3**d
    boundary = cylinders(d, D, 1)
    checks.check('D-divides-B boundary is outside the distinctness theorem', {
        row.terminal % D for row in boundary
    } == {0})
    control = minima[0]['next_depth'][0]
    wrong_word = ''.join('1' if bit == '0' else '0' for bit in control['bits'])
    rejected = False
    try:
        direct(control['centered'], 1, 7, 9, wrong_word)
    except ArithmeticError:
        rejected = True
    checks.check('bit/gap reversal mutation rejected by direct iteration', rejected)
    print('Finite evidence only; the cofinal fixed-denominator estimate remains open.')
    if args.quick:
        print('Quick mode: reduced exhaustive, global-control and height-search domains.')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
