"""Exact finite real probe and literal control rewrite loops.

Run with uv run --no-sync python from the repository root. Uses fractions
and the shared Checker. The linear completions take about ten seconds. Checks the real model
only through its first failure, and four specified control cycles; proves
no universal real interpretation or target cycle exclusion.
"""

from __future__ import annotations

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def canonical(n: int) -> tuple[str | int, ...]:
    """Encode a positive integer with its leading unit and end marker."""
    return ('L', *('t' if b == '1' else 'f' for b in bin(n)[3:]), 'R')


def rules(q: int, offset: int) -> dict[str, tuple[tuple, tuple]]:
    """Build the literal mixed binary/base-q rule catalogue."""
    out = {'Df': (('f', 'R'), ('R',)), 'Dt': (('t', 'R'), ((q + offset) // 2, 'R'))}
    for b in range(2):
        for digit in range(q):
            carry, bit = divmod(q * b + digit, 2)
            out[f'A{b}{digit}'] = (('ft'[b], digit), (carry, 'ft'[bit]))
    for digit in range(q):
        out[f'B{digit}'] = (('L', digit), canonical(q + digit)[:-1])
    return out


def control(start: int, q: int, offset: int, checker: Checker) -> None:
    """Replay one stated control cycle, checking every rewrite."""
    catalogue = rules(q, offset)
    word = canonical(start)
    original = word
    number = start
    steps = 0
    for _ in range(100):
        name = 'Df' if number % 2 == 0 else 'Dt'
        position = len(word) - 2
        while True:
            left, right = catalogue[name]
            if not checker.check(
                'literal control rule applies',
                word[position : position + len(left)] == left,
            ):
                return
            word = word[:position] + right + word[position + len(left) :]
            steps += 1
            places = [i for i, symbol in enumerate(word) if isinstance(symbol, int)]
            if not places:
                break
            position = places[0] - 1
            previous, digit = word[position : position + 2]
            name = f'B{digit}' if previous == 'L' else f'A{"ft".index(previous)}{digit}'
        number = number // 2 if number % 2 == 0 else (q * number + offset) // 2
        checker.check(
            'exact canonical integer return at each map step', word == canonical(number)
        )
        if number == start:
            checker.check(
                'exact same-string control loop', word == original and steps > 0
            )
            return
    checker.check('control closes within its stated finite period', False)


def main() -> int:
    """Check the finite ordinary-real model and all four controls."""
    from util.coupled_output import probe as coupled_probe, rank_one_probe
    from util.general_output import probe as output_probe
    from util.permutation_accumulator import probe

    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    matrices = [
        [[Q(241, 256), Q(8)], [Q(1, 8), Q(8)]],
        [[Q(0), Q(509, 64)], [Q(35, 256), Q(8)]],
    ]
    constants = [[Q(10000), Q(-177)], [Q(35905), Q(-627)]]
    states = {1: [Q(0), Q(0)]}

    def state(n: int) -> list[Q]:
        if n not in states:
            x, b = state(n // 2), n % 2
            states[n] = [
                sum(matrices[b][i][j] * x[j] for j in range(2)) + constants[b][i]
                for i in range(2)
            ]
        return states[n]

    checker.check(
        'ordinary real maps preserve componentwise order',
        all(v >= 0 for matrix in matrices for row in matrix for v in row),
    )
    for n in range(2, 18):
        target = n // 2 if n % 2 == 0 else (3 * n + 1) // 2
        checker.check(
            f'exact real comparison at {n}', sum(state(n)) > sum(state(target))
        )
    checker.check('exact first failure at 18', sum(state(18)) <= sum(state(9)))
    for q, offset, starts in [(3, -1, (5, 17)), (5, 1, (13, 17))]:
        for start in starts:
            control(start, q, offset, checker)
    probes = probe()
    checker.check(
        '48 specified weighted-permutation accumulator inputs', len(probes) == 48
    )
    for record in probes:
        checker.check(
            f'fixed binary input infeasible: {record}', record['result'] == 'unsat'
        )
    output_probes = output_probe()
    checker.check('90 specified general-output completions', len(output_probes) == 90)
    for record in output_probes:
        checker.check(
            f'fixed transient with free output infeasible: {record}',
            record['result'] == 'unsat',
        )
    coupled_probes = coupled_probe()
    checker.check('1584 specified coupled completions', len(coupled_probes) == 1584)
    for record in coupled_probes:
        checker.check(
            f'fixed three-coordinate blocks infeasible: {record}',
            record['result'] == 'unsat',
        )
    rank_one_probes = rank_one_probe()
    checker.check('216 distinct-ternary-image completions', len(rank_one_probes) == 216)
    for record in rank_one_probes:
        checker.check(
            f'fixed four-coordinate blocks infeasible: {record}',
            record['result'] == 'unsat',
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
