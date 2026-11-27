"""Exact evidence for L3165--L3168, including retained finite certificates.

Full deterministic domain: binary determinants through order 14; arbitrary-tape
value and Hasse tests on six tapes; complete term lattices through order 7;
sparse lattices through order 14; three cyclic controls and the seed-seven root.
Arithmetic is exact (Python integers, fractions, and python-flint). No test
proves cofinal short-vector supply or the existence of an integer H1 realizer.
Run from the repository root; see the evidence index for command and scope.
"""

from __future__ import annotations

import json
from math import gcd, lcm
from pathlib import Path

from flint import fmpq_mat
from util import (
    adaptive_clock_cost,
    nonperiodic_content as core,
    nonperiodic_ensemble,
    odd_entry_lattice,
    sparse_term_lattice,
    universal_weighted_clock,
)

from tools import evidence_parser


def check_retained_certificates():
    """Check inputs mathematically, without requiring a particular LLL output."""
    asset = Path(__file__).parent / 'assets' / 'finite_certificates.json'
    data = json.loads(asset.read_text())
    core.ck(set(data) == {'base_hnf', 'full', 'sparse'}, 'certificate input domains')
    core.ck(set(data['base_hnf']) == {'4', '5'}, 'both induction base orders retained')
    for order, rows in data['base_hnf'].items():
        n = int(order)
        actual = odd_entry_lattice.nonzero_rows(odd_entry_lattice.BASES[n])
        core.ck(rows == actual, 'retained HNF equals freshly generated full term lattice')
        determinant = abs(int(fmpq_mat(rows).det()))
        two, three = (288, 164) if n == 4 else (643, 389)
        core.ck(determinant == 2**two * 3**three, 'exact finite index base')

    beta = core.build_beta(200)
    _, _, S, T, _ = core.coordinates(beta)
    for kind, bases, domain in (
        ('full', odd_entry_lattice.BASES, set(range(3, 8))),
        ('sparse', sparse_term_lattice.BASES, set(range(3, 15))),
    ):
        groups = data[kind]
        core.ck({g['n'] for g in groups} == domain and len(groups) == len(domain),
                'retained residue certificates have the full declared order domain')
        for group in groups:
            n = group['n']
            polys = group['polynomials']
            precisions = group['precision_lower_bounds']
            heights = group['height_upper_bounds']
            core.ck(len(polys) == len(precisions) == len(heights) > 0,
                    'nonempty certificate family with aligned bounds')
            matrix = fmpq_mat(bases[n])
            inverse = matrix.inv()
            roots = set(range(3))
            for supplied, lower, upper in zip(polys, precisions, heights, strict=True):
                p = [int(c) for c in supplied]
                core.ck(0 < len(p) <= n + 1 and any(p), 'certificate degree domain')
                p += [0] * (n + 1 - len(p))
                core.ck(gcd(*p) == 1, 'retained polynomial is primitive')
                coordinates = fmpq_mat([p]) * inverse
                denominator = lcm(*(int(x.denominator) for x in coordinates.entries()))
                # Multiplying by this least denominator gives an actual lattice
                # member with full content denominator, since p is primitive.
                integer_coordinates = coordinates * denominator
                core.ck(all(x.denominator == 1 for x in integer_coordinates.entries()),
                        'integral combination of freshly computed lattice basis')
                core.ck(integer_coordinates * matrix == fmpq_mat([p]) * denominator,
                        'retained polynomial membership identity')
                available = n * T[n - 1] - core.vp(denominator, 2)
                core.ck(available >= lower, 'retained precision after complete content removal')
                norm = sum(abs(c) for c in p)
                core.ck(norm.bit_length() <= upper, 'retained full norm bit bound')
                roots &= {r for r in range(3) if sum(c * r**j for j, c in enumerate(p)) % 3 == 0}
            core.ck(not roots, 'retained family has no common root modulo three')
    return {'full_orders': 5, 'sparse_orders': 12, 'induction_bases': 2}


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--output', type=Path, help='Optional disposable JSON output path')
    args = parser.parse_args()
    reports = {}
    for name, module in (
        ('binary', core),
        ('universal', universal_weighted_clock),
        ('quadratic_ensemble', nonperiodic_ensemble),
        ('adaptive_clock', adaptive_clock_cost),
        ('full_term_lattice', odd_entry_lattice),
        ('sparse_term_lattice', sparse_term_lattice),
    ):
        before = core.CHECKS
        reports[name] = module.run()
        print(f'{name}: {core.CHECKS - before} exact checks', flush=True)
    reports['retained_certificates'] = check_retained_certificates()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(reports, indent=2) + '\n')
    return core.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
