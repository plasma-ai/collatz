"""Search finite rewrite potentials, verify every returned LP certificate exactly."""

import os

for variable in (
    'OMP_NUM_THREADS',
    'OPENBLAS_NUM_THREADS',
    'MKL_NUM_THREADS',
    'VECLIB_MAXIMUM_THREADS',
    'NUMEXPR_NUM_THREADS',
):
    os.environ[variable] = '1'

from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import sys
import time
import warnings

import numpy as np
from scipy.optimize import linprog, OptimizeWarning
from scipy.sparse import coo_matrix

from .rewrites import context_constraints
from .constraints import residue_constraints, strategy_constraints

OUTPUT = Path(__file__).resolve().parents[1] / 'output'
OUTPUT.mkdir(exist_ok=True)

warnings.filterwarnings('ignore', category=OptimizeWarning)


def peel(constraints, label):
    """Try the full finite lexicographic closure of nonnegative count weights.

    On the remaining rules maximize the number of positive decreases. Since
    the feasible cone is closed under addition/scaling, an optimum has d_i=1
    precisely on every removable row. Retain exact checks; numerical optimality
    is not used to certify the final core.
    """
    unique = {}
    for r, d, pair in constraints:
        unique[(r, tuple(sorted(d.items())))] = pair
    rows = [(r, dict(items), pair) for (r, items), pair in unique.items()]
    patterns = sorted({s for _, d, _ in rows for s in d})
    index = {s: i for i, s in enumerate(patterns)}
    original_count = len(rows)
    levels = []
    certificate = None
    from scipy.sparse import hstack, eye

    started = time.monotonic()
    while rows:
        ri, ci, vv = [], [], []
        for i, (_, d, _) in enumerate(rows):
            for s, v in d.items():
                ri.append(i)
                ci.append(index[s])
                vv.append(v)
        D = coo_matrix((vv, (ri, ci)), shape=(len(rows), len(patterns))).tocsr()
        primal = linprog(
            np.r_[np.zeros(len(patterns)), -np.ones(len(rows))],
            A_ub=hstack((-D, eye(len(rows)))),
            b_ub=np.zeros(len(rows)),
            bounds=[(0, None)] * len(patterns) + [(0, 1)] * len(rows),
            method='highs',
            options={'threads': 1, 'time_limit': 20.0},
        )
        if not primal.success:
            break
        w = [
            Fraction(float(x)).limit_denominator(10**6)
            for x in primal.x[: len(patterns)]
        ]
        differences = [sum(v * w[index[s]] for s, v in d.items()) for _, d, _ in rows]
        if not exact_nonnegative(w) or not exact_nonnegative(differences):
            break
        removed = [i for i, d in enumerate(differences) if d > 0]
        if removed:
            levels.append(
                {
                    'removed': len(removed),
                    'weights': {s: str(w[i]) for s, i in index.items() if w[i]},
                }
            )
            rows = [row for row, delta in zip(rows, differences) if delta == 0]
            continue
        dual = linprog(
            np.ones(len(rows)),
            A_ub=D.T,
            b_ub=np.zeros(len(patterns)),
            bounds=(1, None),
            method='highs',
            options={'threads': 1, 'time_limit': 20.0},
        )
        if not dual.success:
            break
        multipliers = [Fraction(float(x)).limit_denominator(10**6) for x in dual.x]
        summed = Counter()
        for t, (_, d, _) in zip(multipliers, rows):
            for s, v in d.items():
                summed[s] += t * v
        if all(t > 0 for t in multipliers) and all(v <= 0 for v in summed.values()):
            certificate = {
                'terms': [
                    {'multiplier': str(t), 'rule_id': r, 'difference': d, 'context': p}
                    for t, (r, d, p) in zip(multipliers, rows)
                ],
                'sum': {s: str(v) for s, v in summed.items() if v},
            }
        break
    status = (
        'complete_lex_rank'
        if not rows
        else ('exact_stalled_core' if certificate else 'unknown')
    )
    report = {
        'label': label,
        'status': status,
        'initial_rows': original_count,
        'remaining_rows': len(rows),
        'levels': levels,
        'certificate': certificate,
        'seconds': time.monotonic() - started,
    }
    (OUTPUT / (label + '.json')).write_text(
        json.dumps(report, sort_keys=True, indent=2) + '\n'
    )
    print(
        json.dumps(
            {
                k: (len(v) if k == 'levels' else v)
                for k, v in report.items()
                if k != 'certificate'
            },
            sort_keys=True,
        ),
        flush=True,
    )
    return report


def exact_nonnegative(v):
    return all(x >= 0 for x in v)


def solve(all_rules, constraints, strict_ids, label):
    unique = {}
    for rule_id, difference, pair in constraints:
        unique[(rule_id, tuple(sorted(difference.items())))] = pair
    constraints = [(r, dict(items), pair) for (r, items), pair in unique.items()]
    patterns = sorted({s for _, d, _ in constraints for s in d})
    index = {s: i for i, s in enumerate(patterns)}
    ri, ci, vals = [], [], []
    for i, (_, d, _) in enumerate(constraints):
        for s, v in d.items():
            ri.append(i)
            ci.append(index[s])
            vals.append(v)
    matrix = coo_matrix(
        (vals, (ri, ci)), shape=(len(constraints), len(patterns))
    ).tocsr()
    b = np.array([int(r in strict_ids) for r, _, _ in constraints])
    options = {'threads': 1, 'time_limit': 20.0}
    started = time.monotonic()
    primal = linprog(
        np.zeros(len(patterns)),
        A_ub=-matrix,
        b_ub=-b,
        bounds=(0, None),
        method='highs',
        options=options,
    )
    report = {
        'label': label,
        'strict_ids': list(strict_ids),
        'constraints': len(constraints),
        'variables': len(patterns),
        'lp_status': primal.status,
    }
    if primal.success:
        w = [Fraction(float(x)).limit_denominator(10**6) for x in primal.x]
        checked = exact_nonnegative(w) and all(
            sum(v * w[index[s]] for s, v in d.items()) >= int(r in strict_ids)
            for r, d, _ in constraints
        )
        report['status'] = 'exact_feasible' if checked else 'unverified_float_model'
        if checked:
            report['weights'] = {s: str(w[i]) for i, s in enumerate(patterns) if w[i]}
    elif primal.status == 2:
        dual = linprog(
            np.ones(len(constraints)),
            A_ub=matrix.T,
            b_ub=np.zeros(len(patterns)),
            A_eq=b.reshape(1, -1),
            b_eq=[1],
            bounds=(0, None),
            method='highs',
            options=options,
        )
        if not dual.success:
            report['status'] = 'float_infeasible_without_certificate'
            report['dual_status'] = dual.status
        else:
            multipliers = [Fraction(float(x)).limit_denominator(10**6) for x in dual.x]
            summed = Counter()
            bound = Fraction(0)
            support = []
            for multiplier, (r, d, pair) in zip(multipliers, constraints):
                if multiplier:
                    for s, v in d.items():
                        summed[s] += multiplier * v
                    bound += multiplier * int(r in strict_ids)
                    support.append(
                        {
                            'multiplier': str(multiplier),
                            'rule_id': r,
                            'difference': d,
                            'context': pair,
                        }
                    )
            checked = (
                exact_nonnegative(multipliers)
                and bound > 0
                and all(v <= 0 for v in summed.values())
            )
            report['status'] = (
                'exact_infeasible' if checked else 'unverified_float_dual'
            )
            report['support_size'] = len(support)
            if checked:
                # This exact identity, not the numerical LP status, excludes the template.
                report['certificate'] = {
                    'positive_bound': str(bound),
                    'sum': {s: str(v) for s, v in summed.items() if v},
                    'terms': support,
                }
    else:
        report['status'] = 'unknown'
        report['message'] = primal.message
    report['seconds'] = time.monotonic() - started
    path = OUTPUT / (label + '.json')
    path.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
    print(
        json.dumps(
            {k: v for k, v in report.items() if k not in ('certificate', 'weights')},
            sort_keys=True,
        ),
        flush=True,
    )
    return report


def main():
    for k in (1, 2, 3):
        all_rules, constraints = context_constraints(k)
        solve(all_rules, constraints, (9, 10), f'rank_window_{k}_dynamic')
        for r in range(len(all_rules)):
            solve(all_rules, constraints, (r,), f'rank_window_{k}_rule_{r}')
    for modulus in (2, 3, 6, 8, 9, 12, 18, 24, 27, 48, 72, 81, 243):
        all_rules, constraints = residue_constraints(modulus)
        solve(all_rules, constraints, (9, 10), f'rank_residue_{modulus}_dynamic')
    for base, offset in ((3, -1), (5, 1)):
        all_rules, constraints = residue_constraints(6, base, offset)
        solve(
            all_rules,
            constraints,
            (len(all_rules) - 2, len(all_rules) - 1),
            f'rank_control_{base}_{offset}',
        )


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'guarded':
        for k in (2, 3, 4, 5):
            peel(strategy_constraints(k, guarded=True)[1], f'rank_guarded_{k}_peel')
    elif len(sys.argv) > 1 and sys.argv[1] == 'partial':
        for k in (2, 3, 4, 5):
            peel(strategy_constraints(k, partial=True)[1], f'rank_partial_{k}_peel')
    elif len(sys.argv) > 1 and sys.argv[1] == 'peel':
        for k in (1, 2, 3):
            peel(context_constraints(k)[1], f'rank_window_{k}_peel')
        for k in (1, 2, 3, 4, 5):
            peel(strategy_constraints(k)[1], f'rank_strategy_{k}_peel')
        for modulus in (2, 6, 9, 24, 81):
            peel(residue_constraints(modulus)[1], f'rank_residue_{modulus}_peel')
    else:
        main()
