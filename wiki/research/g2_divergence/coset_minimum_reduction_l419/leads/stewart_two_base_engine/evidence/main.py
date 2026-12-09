#!/usr/bin/env python3
"""Price Stewart's two-base lower bound at the live L419 evidence rungs.

Source of rungs
---------------
The tuples assigned/appended to RUNGS in
wiki/theory/g2_divergence/L419_coset_minimum_reduction/evidence/main.py are parsed
without importing that checker.  Thus the probe does not silently hand-copy
the four conductor constants.  Four later rung pairs mentioned in L419's
author-recorded prose are included only as ``prose_extension`` diagnostics;
no minimum is asserted for those pairs.

What is checked
---------------
* D = |2^A-3^K| is recomputed exactly.
* At each source-code rung and each sign, the minimum of
  +/-(D_prev)^(-1)<2> is recomputed by a complete orbit walk, and
  z_max=floor(log_2(D/m)) is evaluated by integer inequalities.
* Stewart's displayed RHS
      log log D / (log log log D + C) - 1
  is evaluated for C in {0,1,5,10,50}.  This is a sensitivity sweep, not an
  application with Stewart's actual constant, which is effective but is not
  explicit in the paper.
* It is compared with log_2(W), W=200000, the Poisson-scale zero-run demand
  obtained from y=D/W.

Stewart's Theorem 1 assumes n>25 and C>0.  Rows outside that range and the
formal C=0 sweep are labeled rather than used as theorem applications.

Green condition (exit 0): every internal exactness check passes AND the
priced crossover holds -- the largest valid swept integer consequence stays
strictly below the integer window demand at every computed rung.  This is
the entry's kill clause executed at the computable scales: the engine
prices no computed-scale window; only asymptotic repulsion survives.

Exact integer arithmetic is used for D, orbit minima, and z_max; only the
explicit logarithmic diagnostics are floating point.  Runtime is under 2 s.
"""

from __future__ import annotations

import argparse
import ast
import json
import math
from pathlib import Path
from typing import Any

from flint import arb, ctx

WINDOW = 200_000
C_SWEEP = (0, 1, 5, 10, 50)
# The claim's own evidence checker, resolved relative to this file so the leg
# runs from any working directory; the label is the repo-canonical path and is
# what the output records (never a machine-resolved absolute path).
SOURCE_LABEL = 'wiki/theory/g2_divergence/L419_coset_minimum_reduction/evidence/main.py'
REPO_ROOT = next(
    parent
    for parent in Path(__file__).resolve().parents
    if (parent / 'wiki').is_dir() and (parent / 'tools').is_dir()
)
SOURCE = REPO_ROOT / SOURCE_LABEL
PROSE_EXTENSION = ((46, 29), (65, 41), (84, 53), (149, 94))


def source_rungs(path: Path) -> list[tuple[int, int, int]]:
    """Extract literal RUNGS assignment and literal RUNGS.append calls."""
    tree = ast.parse(path.read_text())
    rows: list[tuple[int, int, int]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == 'RUNGS' for t in node.targets
        ):
            value = ast.literal_eval(node.value)
            rows.extend(tuple(map(int, row)) for row in value)
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == 'RUNGS'
            and node.func.attr == 'append'
            and len(node.args) == 1
        ):
            rows.append(tuple(map(int, ast.literal_eval(node.args[0]))))
    # ast.walk does not promise source order across all node kinds.
    return sorted(set(rows), key=lambda row: (row[0], row[1]))


def orbit_minimum(start: int, modulus: int) -> tuple[int, int]:
    """Return (minimum, order) of start<2> modulo an odd modulus."""
    x = start % modulus
    first = x
    minimum = x
    order = 1
    x = (2 * x) % modulus
    while x != first:
        minimum = min(minimum, x)
        order += 1
        x = (2 * x) % modulus
    return minimum, order


def exact_zmax(modulus: int, minimum: int) -> int:
    """Return exact floor(log2(modulus / minimum)) by integer shifts."""
    z = 0
    while minimum * (1 << (z + 1)) <= modulus:
        z += 1
    if not (minimum * (1 << z) <= modulus < minimum * (1 << (z + 1))):
        raise AssertionError(
            f'exact_zmax postcondition failed: {(modulus, minimum, z)}'
        )
    return z


def stewart_rhs_arb(n: int, constant: int) -> arb | None:
    """Return certified ball value of log(log(n)) / (log(log(log(n))) + C) - 1."""
    ll = arb(n).log().log()
    lll = ll.log()
    denominator = lll + arb(constant)
    if 0 in denominator:
        return None
    return ll / denominator - 1


def main() -> int:
    """Run Stewart crossover diagnostics and verify the priced crossover."""
    ctx.prec = 256
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=SOURCE)
    parser.add_argument('--output', type=Path, default=Path(__file__).parent / 'output')
    parser.add_argument(
        '--quick', action='store_true', help='accepted; full run is already quick'
    )
    args = parser.parse_args()

    parsed = source_rungs(args.source)
    if not parsed:
        raise SystemExit('no literal RUNGS found in live L419 evidence')

    demand_real = math.log2(WINDOW)
    demand_integer = (WINDOW - 1).bit_length()
    rows: list[dict[str, Any]] = []
    max_integer_consequence = 0

    for a_exp, k_exp, d_prev in parsed:
        modulus = abs(2**a_exp - 3**k_exp)
        inv = pow(d_prev, -1, modulus)
        signs = []
        for label, start in (('+', inv), ('-', (-inv) % modulus)):
            minimum, order = orbit_minimum(start, modulus)
            zmax = exact_zmax(modulus, minimum)
            signs.append(
                {
                    'sign': label,
                    'minimum': minimum,
                    'order': order,
                    'z_max': zmax,
                }
            )
        sweep: dict[str, Any] = {}
        for constant in C_SWEEP:
            rhs_ball = stewart_rhs_arb(modulus, constant)
            rhs = None if rhs_ball is None else float(rhs_ball.mid())
            integer_consequence = None
            if rhs_ball is not None and modulus > 25 and constant > 0:
                fl_ball = rhs_ball.floor()
                fl_int = int(fl_ball.unique_fmpz())
                integer_consequence = max(0, fl_int + 1)
                max_integer_consequence = max(
                    max_integer_consequence, integer_consequence
                )
            sweep[str(constant)] = {
                'rhs': None if rhs is None else round(rhs, 12),
                'integer_consequence_when_theorem_hypotheses_hold': integer_consequence,
            }
        rows.append(
            {
                'scope': 'source_code_rung',
                'A': a_exp,
                'K': k_exp,
                'D_prev': d_prev,
                'D': modulus,
                'theorem_range_n_gt_25': modulus > 25,
                'window_W': WINDOW,
                'poisson_y_D_over_W': modulus / WINDOW,
                'window_demand_log2_W': round(demand_real, 12),
                'window_demand_integer_bits': demand_integer,
                'signs': signs,
                'C_sweep': sweep,
            }
        )

    for a_exp, k_exp in PROSE_EXTENSION:
        modulus = abs(2**a_exp - 3**k_exp)
        sweep = {}
        for constant in C_SWEEP:
            rhs_ball = stewart_rhs_arb(modulus, constant)
            sweep[str(constant)] = (
                None if rhs_ball is None else round(float(rhs_ball.mid()), 12)
            )
        rows.append(
            {
                'scope': 'prose_extension_no_minimum_claimed',
                'A': a_exp,
                'K': k_exp,
                'D': modulus,
                'window_demand_log2_W': round(demand_real, 12),
                'C_sweep_rhs_only': sweep,
            }
        )

    # Even the deliberately optimistic formal C=0 diagnostic stays tiny.
    optimistic = [
        (row.get('C_sweep') or row.get('C_sweep_rhs_only'))['0'] for row in rows
    ]
    optimistic_rhs_max = max(
        item['rhs'] if isinstance(item, dict) else item
        for item in optimistic
        if item is not None
    )
    result = {
        'source': SOURCE_LABEL,
        'parsed_source_rungs': parsed,
        'prose_extension_pairs': PROSE_EXTENSION,
        'stewart_theorem': {
            'functional': 'L_{0,2,0,3}(n), the total number of nonzero base-2/base-3 digits',
            'hypotheses': 'n > 25 and log(2)/log(3) irrational; C=C(2,3)>0 effective',
            'inequality': 'L > loglog(n)/(logloglog(n)+C)-1',
            'constant_disclosure': 'actual C is not supplied; values are a formal sensitivity sweep',
        },
        'rows': rows,
        'conclusion': {
            'optimistic_formal_C0_rhs_max': round(optimistic_rhs_max, 12),
            'largest_valid_sweep_integer_consequence': max_integer_consequence,
            'window_demand_bits': demand_integer,
            'priced_result': (
                'At the live source-code rungs, the largest valid swept integer '
                'consequence is one digit, while the W=200000 demand is 18 bits. '
                'The unknown effective constant prevents a certified numerical '
                'application; the published theorem contributes only asymptotic '
                'digit-complexity repulsion, not the required anchored window bound.'
            ),
        },
    }

    args.output.mkdir(parents=True, exist_ok=True)
    json_path = args.output / 'results.json'
    json_path.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')

    lines = [
        '# Stewart crossover diagnostic',
        '',
        f'Parsed source-code rungs: {len(parsed)}; W={WINDOW}; demand '
        f'`ceil(log2 W)={demand_integer}` bits.',
        '',
        '| rung | D | sign minima / z_max | formal max RHS over C sweep |',
        '|---|---:|---|---:|',
    ]
    for row in rows:
        sweep = row.get('C_sweep') or row.get('C_sweep_rhs_only')
        rhs_values = [
            v['rhs'] if isinstance(v, dict) else v
            for v in sweep.values()
            if v is not None
        ]
        if row['scope'] == 'source_code_rung':
            sign_text = ', '.join(
                f'{s["sign"]}:{s["minimum"]}/{s["z_max"]}' for s in row['signs']
            )
        else:
            sign_text = 'not computed (prose-only rung)'
        lines.append(
            f'| ({row["A"]},{row["K"]}) | {row["D"]} | {sign_text} | '
            f'{max(rhs_values):.6f} |'
        )
    lines += [
        '',
        'The C=0 row is a deliberately optimistic formal diagnostic although '
        "Stewart's theorem states C>0. Values with D<=25 are also outside n>25.",
        '',
        result['conclusion']['priced_result'],
    ]
    (args.output / 'results.md').write_text('\n'.join(lines) + '\n')
    print(json.dumps(result['conclusion'], sort_keys=True))
    # The priced crossover itself: valid swept floors stay strictly below the
    # window demand at every computed rung, or the leg is not green.
    if max_integer_consequence >= demand_integer:
        raise AssertionError(
            'crossover verdict changed: a valid swept floor reached the '
            f'window demand ({max_integer_consequence} >= {demand_integer})'
        )
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
