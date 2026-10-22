"""Check literal signed blocks, mixed-run identities and norm costs exactly.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/\
reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/evidence/main.py

Inputs: assets/blocks.json, assets/mixed_runs.json, assets/pd_jumps.json,
assets/return_phases.json, assets/coupled_panels.json, and assets/nested_panels.json.
Integers and Fraction
reconstruct six unbounded-family
members at ranks 2, 3, 4, 5, 8 and 12, four retained natural panels, twenty
first-return profiles, three exact-threshold examples, and the future-score
envelope for seeds 1..63 through time 96. Seventeen further retained panel
cases on natural completions check two-run forcing, exact scalar transport
with its integer boundary correction, isolated-zero full-content saturation,
and first active
three-run transfers. Eight additional natural completions check contracting
consecutive pd returns, primitive saturation and discrete sign changes over
120 panel ranks; four more check the full pointed convolution and rank
recurrence through later-block rank ten, with later return coefficients and nonzero
boundary corrections. Three finite chains check the exact pd prefix, the
contracting gap and the failing scalar rank budget at every specified jump.
Every completion branch and selected pd position is checked
using the proved infinite-future bound. Matrices are generated from actual
natural trajectories and compared with a separate kernel/reciprocal construction.
The return-phase input adds ten two-block and seven pointed panels,
plus two consecutive triples and six joint three-run panels on one natural
completion. Direct column
differences evaluate these original matrices by an exact triangular solve;
the eight-row and twelve-row boundary cases are also checked by Bareiss elimination.
Every reciprocal phase through the declared cutoffs, both reset coefficients,
full row and column contents, prime contents and transported residues are checked.
Fourteen coupled panels add both incomplete convolutions, the first second-bridge
sampling at the prescribed long-pd-block ranks, a nontrivial odd content of five,
and full primitive phases across a sign-changing rank sweep. Original matrices
are evaluated independently of the polynomial forcing; cases of at most fourteen
rows also check every inverse coordinate and the Bareiss determinant.
The nested input adds one five-run completion in two block partitions and two
four-run completions at canonical pd ranks. Their arbitrary-block forcing is
compared with original leading matrices, separate integer kernels, and every
finite rank update. Exact zero-force stretches, the first nonzero pulse, full
content transport and stabilized ternary phases are checked. No infinite phase
or density assertion is inferred from the finite samples.
The large-family pd checks use the proved infinite-tail bound, not observed
termination. No files are written. Standard library plus tools; below 2 GiB
and normally about two minutes. Default and --quick have identical coverage.

These are finite author checks. The pages' proofs, not this grid, establish
the universal cost and selection statements. No H1 orbit, uniform height
estimate, external source theorem, or independent verification is certified.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd
from pathlib import Path
from typing import Any

from util.coupled_panels import crossing_checks, first_coupling_checks, forcing_checks
from util.mixed_runs import (
    bridge_checks,
    consecutive_checks,
    first_overlap_checks,
)
from util.nested_panels import forcing_checks as nested_forcing_checks, four_run_checks
from util.panels import (
    certified_scores,
    depth,
    evaluated_reciprocal,
    one_run_panel,
    reciprocal,
    require,
    step,
    trajectory,
    valuation,
    zero_coefficients,
)
from util.pd_jumps import amortized_checks, contraction_checks, rank_checks
from util.return_phases import chain_checks, joint_checks, panel_checks, phase_checks

from tools import Checker, evidence_parser


def score_checks(data: dict[str, Any]) -> None:
    """Check the exact envelope, drop bound and grouped pd blocks."""
    domain = data['pd_score_domain']
    first, last, prefix = (domain['first_seed'], domain['last_seed'], domain['prefix'])
    require((first, last, prefix) == (1, 63, 96), 'score-domain coverage')
    for seed in range(first, last + 1):
        scores, maxima = certified_scores(seed, prefix)
        pd = [score == maximum for score, maximum in zip(scores, maxima)]
        for t in range(prefix):
            drop = maxima[t] - maxima[t + 1]
            require(0 <= drop <= 5, 'future envelope drop')
            require(drop == 0 or pd[t], 'drop supported on pd')
        require(
            5 * sum(pd[:-1]) >= maxima[0] - maxima[-1],
            'exact pd-count inequality',
        )
        orbit = trajectory(seed, prefix)
        for t in range(prefix):
            if orbit[t] % 2 and (t == 0 or orbit[t - 1] % 2 == 0):
                end = min(t + depth(orbit[t]), prefix + 1)
                flags = pd[t:end]
                require(
                    flags == sorted(flags, reverse=True),
                    'pd times are a run prefix',
                )


def long_control_checks(data: dict[str, Any]) -> None:
    """Check full literal controls, complete row content and infinite pd bounds."""
    require(
        [row[0] for row in data['long_run_cores']] == [2, 3, 4, 5, 8, 12],
        'long-control coverage',
    )
    for rank, expected_core in data['long_run_cores']:
        d = 25 * rank
        modulus = 2 ** (rank + 1)
        core = (1 + 2**rank) * pow(3**d, -1, modulus) % modulus
        require(core == expected_core, 'retained long-control core')
        seed = 2**d * core - 1
        exit_state = trajectory(seed, d)[-1]
        require(exit_state == 3**d * core - 1, 'literal even exit')
        require(valuation(exit_state, 2) == rank, 'exact outgoing zero count')
        result = one_run_panel(seed, rank)
        require(
            result.inverse == [1, -3] + [0] * (rank - 2),
            'signed cancellation inside long block',
        )
        require(result.value == -exit_state // 2**rank, 'long-block signed value')
        require(
            valuation(result.value, 2) == valuation(result.value, 3) == 0,
            'full binary and ternary content',
        )
        require(
            all(gcd(*row) == 1 for row in result.matrix)
            and all(gcd(*column) == 1 for column in zip(*result.matrix)),
            'primitive matrix rows and columns',
        )
        require(
            Fraction(abs(result.value), result.threshold)
            > Fraction(3, 2) ** (rank - 1),
            'unbounded excess over the same threshold',
        )
        z = exit_state // 2**rank
        require(z + 1 < 2 * 3**d, 'post-gap size bound')
        for offset in range(rank + 1):
            # This bounds every subsequent time after the zero block.
            bound = Fraction(
                (z + 1) ** 3 * 2 ** (5 * offset),
                2 ** (5 * d + 2 * rank),
            )
            require(bound < 1, 'whole-future pd inequality')
        require(
            Fraction(8 * 27**d * 2 ** (3 * rank), 32**d) < 1,
            'uniform pd bound for the whole family',
        )


def natural_panel_checks(data: dict[str, Any]) -> None:
    """Compare matrices, reciprocals and retained signed natural values."""
    require(
        [(entry['seed'], entry['rank']) for entry in data['natural_panels']]
        == [(31, 3), (127, 4), (511, 5), (4095, 4)],
        'natural-panel coverage',
    )
    for entry in data['natural_panels']:
        seed, rank = entry['seed'], entry['rank']
        result = one_run_panel(seed, rank)
        exit_state = trajectory(seed, depth(seed))[-1]
        coefficients = zero_coefficients(exit_state, rank)
        inverse = reciprocal(coefficients)
        require(inverse == entry['inverse'], 'retained natural reciprocal')
        require(inverse == result.inverse, 'Toeplitz and original inverse')
        require(result.value == entry['value'], 'retained signed determinant')
        core = (seed + 1) // 2 ** depth(seed)
        numerator = 1 + 3 ** depth(seed) * core * evaluated_reciprocal(inverse)
        require(numerator == 2**rank * result.value, 'reciprocal same-value identity')
        for i in range(rank):
            for j in range(i + 1, rank):
                require(
                    result.kernel[i][j] == coefficients[j - i],
                    'same-exit Toeplitz kernel',
                )


def block_checks() -> None:
    """Check signed block elimination on a literal natural pd control."""
    rank, d = 4, 100
    core = (1 + 2**rank) * pow(3**d, -1, 2 ** (rank + 1)) % 2 ** (rank + 1)
    result = one_run_panel(2**d * core - 1, rank)
    kernel = result.kernel
    right_inverse = [[1, -kernel[2][3]], [0, 1]]
    transfer = [
        [
            sum(kernel[i][2 + k] * right_inverse[k][j] for k in range(2))
            for j in range(2)
        ]
        for i in range(2)
    ]
    require(transfer == [[9, 0], [3, 0]], 'exact signed block transfer')
    require(
        all(value % 3 == 0 for row in transfer for value in row),
        'restored block transfer lattice',
    )
    produced = [
        -sum(result.inverse[i] * transfer[i][j] for i in range(2)) for j in range(2)
    ]
    require(
        produced == result.inverse[2:] == [0, 0],
        'particular cancellation despite nonzero transfer',
    )


def first_return_checks(data: dict[str, Any]) -> None:
    """Check first-return formulas and the scope of their threshold classification."""
    rows = data['first_return_deltas']
    require(
        [(row[0], row[1]) for row in rows]
        == [(g, length) for g in range(1, 5) for length in range(1, 6)],
        'first-return coverage',
    )
    for g, length, expected_t, expected_delta in rows:
        rank = g + length + 1
        d = 25 * rank
        modulus = 2**rank
        phase = 1 + 2**g * (2**length - 1)
        core = phase * pow(3**d, -1, modulus) % modulus
        seed = 2**d * core - 1
        result = one_run_panel(seed, rank)
        exit_state = 3**d * core - 1
        require(valuation(exit_state, 2) == g, 'first-return zero block')
        require(depth(exit_state // 2**g) == length, 'first-return odd block')
        coefficients = zero_coefficients(exit_state, rank)
        baseline = [3**k if k < g else 0 for k in range(rank)]
        require(
            coefficients[:-1] == baseline[:-1] and coefficients[-1] == 3**g,
            'first return has the literal finite unit',
        )
        old_inverse, actual_inverse = reciprocal(baseline), reciprocal(coefficients)
        require(
            actual_inverse[:-1] == old_inverse[:-1]
            and actual_inverse[-1] == old_inverse[-1] - 3**g,
            'exact first-return coefficient change',
        )
        t_value = evaluated_reciprocal(old_inverse)
        delta = 3**length * t_value - 2 ** (g + length)
        require(
            t_value == expected_t and delta == expected_delta, 'retained return delta'
        )
        require(
            1 + 3 ** (d - length) * core * delta == 2**rank * result.value,
            'first-return same determinant',
        )
        require(
            result.value * 2**rank % 3 ** (d - length) == 1,
            'stronger return congruence',
        )
        equality = g == length == 1 and d % 2 == 1 and core == 1
        require(
            (abs(result.value) == result.threshold) == equality,
            'first-return threshold classification',
        )


def sharp_checks(data: dict[str, Any]) -> None:
    """Check sharp natural examples and their two distinct full-future pd warrants."""
    require(data['sharp_depths'] == [5, 43, 101], 'sharp-example coverage')
    for d in data['sharp_depths']:
        seed = 2**d - 1
        result = one_run_panel(seed, 3)
        require(
            result.value == (1 - 3 ** (d - 1)) // 8
            and abs(result.value) == result.threshold,
            'sharp exact value',
        )
        if d >= 43:
            require(
                3**6 * 27 ** (d - 2) < 32 ** (d - 2),
                'sharp example whole-future pd bound',
            )
        else:
            orbit = [seed]
            while orbit[-1] != 1:
                require(len(orbit) < 10000, 'sharp termination cap')
                orbit.append(step(orbit[-1]))
            require(len(orbit) - 1 == 67, 'retained seed-31 termination')
            scores = [3 * depth(state) - 2 * t for t, state in enumerate(orbit)]
            # All later scores of the 1,2 cycle are below the first 1 score.
            require(
                all(scores[t] == max(scores[t:]) for t in range(3)),
                'seed-31 full-future pd rows',
            )


def main() -> int:
    """Run every declared finite leg and return its honest exit status."""
    evidence_parser(__doc__).parse_args()
    data = json.loads((Path(__file__).parent / 'assets' / 'blocks.json').read_text())
    checker = Checker()
    require(3**15 < 2**24, 'pd density rational comparison')
    require(32**24 > 27**25, 'uniform pd family rational comparison')
    require(3**6 * 27**41 < 32**41, 'sharp family rational comparison')
    checker.check('exact constants', True)
    for label, check in [
        ('certified future envelopes and pd counts', score_checks),
        ('literal long pd blocks and full content', long_control_checks),
        ('same natural matrices and reciprocals', natural_panel_checks),
        ('first-return coefficient and value formulas', first_return_checks),
        ('sharp natural pd panels', sharp_checks),
    ]:
        check(data)
        checker.check(label, True)
    block_checks()
    checker.check('signed block operator versus produced vector', True)
    mixed_data = json.loads(
        (Path(__file__).parent / 'assets' / 'mixed_runs.json').read_text()
    )
    for label, check in [
        ('literal bridge forcing and paid scalar correction', bridge_checks),
        ('consecutive-run core compression and full content', consecutive_checks),
        ('first active three-run transfer and exact costs', first_overlap_checks),
    ]:
        check(mixed_data)
        checker.check(label, True)
    jump_data = json.loads(
        (Path(__file__).parent / 'assets' / 'pd_jumps.json').read_text()
    )
    for label, check in [
        ('contracting pd returns and full primitive norm costs', contraction_checks),
        ('pointed literal rank recurrence and paid boundary', rank_checks),
        ('several pd gaps and the scalar rank budget', amortized_checks),
    ]:
        check(jump_data)
        checker.check(label, True)
    phase_data = json.loads(
        (Path(__file__).parent / 'assets' / 'return_phases.json').read_text()
    )
    for label, check in [
        ('literal return polynomials and every reciprocal phase', phase_checks),
        ('original return panels and complete primitive content', panel_checks),
        ('several coherent literal-return pairs on one natural orbit', chain_checks),
        ('joint three-run phases, all endpoints and full content', joint_checks),
    ]:
        check(phase_data)
        checker.check(label, True)
    coupled_data = json.loads(
        (Path(__file__).parent / 'assets' / 'coupled_panels.json').read_text()
    )
    for label, check in [
        ('coupled literal forcing and both truncated bridge products', forcing_checks),
        (
            'first coupling at long pd ranks and complete odd content',
            first_coupling_checks,
        ),
        ('rank crossing and the three full primitive phases', crossing_checks),
    ]:
        check(coupled_data)
        checker.check(label, True)
    nested_data = json.loads(
        (Path(__file__).parent / 'assets' / 'nested_panels.json').read_text()
    )
    for label, check in [
        (
            'arbitrary nested forcing and exact finite ternary phases',
            nested_forcing_checks,
        ),
        ('nested pure halving, paid pulse and full content transport', four_run_checks),
    ]:
        check(nested_data)
        checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
