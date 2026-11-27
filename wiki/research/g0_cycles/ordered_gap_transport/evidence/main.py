"""Exact first tests for ordered-gap rounding and residue-filtered matching.

Run from the repository root:
  uv run --no-sync python wiki/research/g0_cycles/ordered_gap_transport/evidence/main.py

Inputs: assets/cases.json and the named critical word in the neighboring
changing_mass_trace/evidence/assets/witnesses.json. Arithmetic is integer or
Fraction throughout. Checks literal rows, primitive ordered sets, spacing cuts,
the hypotheses of L2160, sampled signed cuts, L2161's explicit matching,
fixed-box residue refinement, value-consistency pruning, and all controls.
The infinite cut family is justified by L2160's proof, not by sampling.
Expected runtime: under one minute. No reduced mode, external solver, or cache.
"""

from fractions import Fraction as F
import json
from math import gcd, lcm
from pathlib import Path

from tools import Checker, evidence_parser
from util.transport import (
    aggregate, cut_slack, domain_graph, lifted_edges, maximum_matching,
    ordered_system, phases, prune, rank_domains, residue,
)


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    base = Path(__file__).resolve().parent
    data = json.loads((base / 'assets' / 'cases.json').read_text())
    critical = json.loads((base.parents[1] / data['critical_fixture']).read_text())
    k, total = data['mechanical_length'], data['mechanical_sum']
    mechanical = [(i + 1) * total // k - i * total // k for i in range(k)]
    cases = [
        (r['name'], r['m'], r['c'], r['exponents'], list(map(F, r['states'])))
        for r in data['controls']
    ]
    cases += [
        ('six', 3, 1, data['six_exponents'],
         [F(n, data['six_denominator']) for n in data['six_numerators']]),
        ('critical', 3, 1, critical['critical_word'], phases(critical['critical_word'])),
        ('mechanical', 3, 1, mechanical, phases(mechanical)),
    ]
    results = {}
    systems = {}
    expected_spacing = {'six': (5, 5, 5), 'critical': (42, 60, 77),
                        'mechanical': (0, 0, 0)}
    for name, m, c, word, values in cases:
        checker.check(f'{name}: distinct positive rational states',
                      len(set(values)) == len(values) and min(values) > 0)
        checker.check(f'{name}: all literal rows', all(
            m * x + c == (1 << e) * values[(i + 1) % len(values)]
            for i, (x, e) in enumerate(zip(values, word))))
        ys, es, pi, x, matrix, rhs = ordered_system(values, word, m, c)
        systems[name] = ys, es, pi, x, matrix, rhs
        common_q = lcm(*(y.denominator for y in ys))
        checker.check(f'{name}: all matching-lift lattice hypotheses',
                      gcd(common_q, 2 * m * 12) == 1
                      and all(int(y * common_q) % 2 == 1 for y in ys))
        gaps = [b - a for a, b in zip(ys, ys[1:])]
        parity = [(1 + (a == 1) + (b == 1)) % 2 for a, b in zip(es, es[1:])]
        bounds = [1 << (a + 1 if a == b else min(a, b))
                  for a, b in zip(es, es[1:])]
        counts = (sum(g < 2 for g in gaps),
                  sum(z < bit for z, bit in zip(x[1:], parity)),
                  sum(g < bound for g, bound in zip(gaps, bounds)))
        checker.check(f'{name}: spacing diagnostics',
                      counts == expected_spacing.get(name, (0, 0, 0)))
        # The parity cut is the modulus-two sum of adjacent rank rows.
        if m == 3 and c == 1:
            for i, bit in enumerate(parity):
                row = [a + b for a, b in zip(matrix[i], matrix[i + 1])]
                checker.check(f'{name}: adjacent cut at rank {i + 1}',
                              [a % 2 for a in row] ==
                              [int(j == i + 1) for j in range(len(x))]
                              and (rhs[i] + rhs[i + 1]) % 2 == bit)
        if name in {r['name'] for r in data['controls']}:
            checker.check(f'{name}: ordinary positive odd lattice',
                          all(y.denominator == 1 and y.numerator % 2 == 1 for y in ys)
                          and min(x) >= 0)
            for lo in range(len(ys)):
                for hi in range(lo, len(ys)):
                    weights = [int(lo <= i <= hi) for i in range(len(ys))]
                    row, b = aggregate(matrix, rhs, weights)
                    checker.check(f'{name}: interval {lo + 1}:{hi + 1} cuts',
                                  all(cut_slack(row, b, x, d) >= 0
                                      for d in range(2, 65)))
        results[name] = {'K': len(ys), 'spacing_failures': counts, 'matching': {}}
        for modulus in (1, 4, 12):
            width = max(2 * m, 1 << (max(es) + 1)) * modulus
            domains = rank_domains(ys, width, modulus)
            edges = lifted_edges(ys, es, pi, modulus, m, c)
            checker.check(f'{name}: lifted matching modulo {modulus}', all(
                u in domains[i] and v in domains[pi[i]]
                and m * u + c == (1 << es[i]) * v
                and u % 2 == v % 2 == 1
                and residue(F(u), modulus) == residue(ys[i], modulus)
                and residue(F(v), modulus) == residue(ys[pi[i]], modulus)
                for i, (u, v) in enumerate(edges)))
            inverse = {j: i for i, j in enumerate(pi)}
            mismatch = sum(edges[i][0] != edges[inverse[i]][1] for i in range(len(ys)))
            fixed_rounds, fixed = prune(domains, es, pi, m, c)
            free_rounds, free = prune(domains, es, pi, m, c, fixed=False)
            if name in expected_spacing:
                checker.check(f'{name}: coupling repair modulo {modulus}',
                              mismatch > 0 and not any(fixed) and not any(free))
                if name == 'mechanical' and modulus == 12:
                    checker.check('mechanical: four propagation rounds modulo twelve',
                                  fixed_rounds == free_rounds == 4 and mismatch == 202)
            else:
                checker.check(f'{name}: coupling preserves the control modulo {modulus}',
                              mismatch == 0 and all(int(y) in s for y, s in zip(ys, fixed))
                              and all(int(y) in s for y, s in zip(ys, free)))
            results[name]['matching'][modulus] = {
                'width': width, 'mismatched_ranks': mismatch,
                'fixed_pruning_rounds': fixed_rounds, 'free_pruning_rounds': free_rounds,
            }

    ys, es, pi, x, matrix, rhs = systems['mechanical']
    denominator = lcm(*(z.denominator for z in x))
    checker.check('mechanical: exact large-gap bounds',
                  len(ys) == 306 and sum(mechanical) == 485 and max(es) == 2
                  and F(72058) < min(ys) < F(72059)
                  and F(163) < min(b - a for a, b in zip(ys, ys[1:])) < F(164)
                  and F(80) < min(x) < F(81))
    checker.check('mechanical: all bounded-weight theorem hypotheses',
                  min(x) >= 77 and denominator > 1
                  and all(gcd(denominator, d) == 1 for d in range(2, 82)))
    checker.check('mechanical: disjoint rank boxes at modulus twelve',
                  all(b - a > 98 for a, b in zip(ys, ys[1:])))
    weights_to_test = [[11] * k, [-11] * k, [11 if i % 2 else -11 for i in range(k)],
                       [1 << (max(es) - e) for e in es],
                       [(1 << (max(es) - e)) if i < k // 2 else 0
                        for i, e in enumerate(es)]]
    weights_to_test += [[((17 * i + 7 * t) % 23) - 11 for i in range(k)]
                       for t in range(23)]
    moduli = [2, 3, 4, 7, 11, 32, 59, 77, 81, 82, 127, 257, 1024, 4096, denominator]
    for number, weights in enumerate(weights_to_test):
        row, b = aggregate(matrix, rhs, weights)
        checker.check(f'signed aggregate {number}: coefficient steps at most 77',
                      max(abs(a - z) for a, z in zip(row, row[1:] + [0])) <= 77)
        checker.check(f'signed aggregate {number}: sample cuts',
                      all(cut_slack(row, b, x, d) >= 0 for d in moduli))

    # A diagnostic boundary: full-cycle elimination needs enormous weights and
    # does separate the fixed rational word. It is not a new uniform supplier.
    weights = [0] * k
    rank, prefix = 0, 0
    for t in range(k):
        weights[rank] = 3 ** (k - 1 - t) * (1 << prefix)
        prefix += es[rank]
        rank = pi[rank]
    row, b = aggregate(matrix, rhs, weights)
    delta = (1 << prefix) - 3 ** k
    checker.check('full-cycle elimination is only the singleton nonintegrality cut',
                  rank == 0 and row == [delta] + [0] * (k - 1)
                  and b == delta * x[0] and b % delta != 0
                  and max(weights) > 11 and cut_slack(row, b, x, delta) < 0)

    refinement = {}
    for modulus, size in [(1, 306), (4, 306), (12, 306), (24, 306), (48, 179)]:
        domains = rank_domains(ys, 96, modulus)
        graph = domain_graph(domains)
        matched = maximum_matching(graph)
        checker.check(f'fixed-width residue refinement modulo {modulus}',
                      all(domains) and matched == size)
        refinement[modulus] = matched
        if modulus == 48:
            checker.check('Hall deficiency has 127 isolated source ranks',
                          sum(not neighbors for neighbors in graph) == 127)
    checker.check('required critical fixture remains rational with large minimum',
                  len(systems['critical'][0]) == 918
                  and min(systems['critical'][0]) > 8000
                  and systems['critical'][0][0].denominator > 1)
    print(json.dumps({'fixtures': results, 'width_96_matching_sizes': refinement}, indent=2))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
