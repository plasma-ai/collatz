"""Reconstruct exact native source certificates and their limited failures.

Full deterministic coverage includes 157704 scalar-cover countertests,
1024 ten-block native cylinders, 8166 periodic shadows, 4096 paired splits,
4104 complete divisor graphs and 291 targeted divisor graphs, all ternary
coefficient filters of degree at most eight, two negative-cycle dictionaries,
510 grouped words and 64 sparse native prefixes. All arithmetic is exact.
No finite check proves a uniform source floor, a stopping assertion or Collatz
boundedness. No external files, compiler, network or Lean are required.
--quick runs the same coverage. Output contains reproducible diagnostics only.
"""

from fractions import Fraction as F
from itertools import product
import json
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser
from util import carries, filters, grouping, native, zbridge

OUTPUT = Path(__file__).resolve().parent / 'output'
P, Q, A, R = 243, 128, 106, 115


def need(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def scalar_checks():
    result = native.scalar_audit()
    need(result['exact_checks'] == 157704, 'complete scalar countertest range')
    return result


def native_cube():
    count = 0
    for k in range(1, 7):
        modulus = P**k
        images = [native.g_word(bits)[-1]
                  for bits in product((0, 1), repeat=k)]
        for u in (1, R, Q, P, P+1, R*Q**(k-1)):
            points = sorted({u*h % modulus for h in images})
            gaps = [y-x for x, y in zip(points, points[1:])]
            gaps.append(points[0]+modulus-points[-1])
            direct = min(F(1), F(R*(modulus-max(gaps))+u, R*modulus))
            need(direct == native.cover_span(P, Q, k, u),
                 ('native cube interface', k, u))
            count += 1
    return {'native_cube_checks': count, 'conjugacy': native.native_audit(),
            'paired_crt': native.paired_audit()}


def residue_graphs():
    count = 0
    for d in range(2, 301):
        if gcd(d, 6) != 1:
            continue
        qi = pow(Q, -1, d)
        graph = {s: [(((P*s+A+e)*qi) % d, e, e) for e in (0, 1)]
                 for s in range(d)}
        components = carries.sccs(graph)
        need(len(components) == 1 and len(components[0]) == d,
             ('residue transitivity', d))
        inverse = {graph[s][0][0]: s for s in graph}
        need(len(inverse) == d, ('permutation', d))
        for s in graph:
            need(graph[inverse[s]][1][0] == (s+qi) % d,
                 ('unit translation', d, s))
        count += 1
    need(count == 99, 'complete coprime residue range')
    return {'moduli': count}


def divisor_graphs():
    divisors = set(range(2, 4097))
    divisors.update(v for k in range(1, 4) for v in (Q**k-1, Q**k, Q**k+1))
    divisors.update(v for k in range(1, 3) for v in (P**k-1, P**k, P**k+1))
    states = 0
    for d in sorted(divisors):
        result = carries.audit(d)
        need(not result['branches'], ('recurrent branching', d))
        need(all(e == z for e, z, _, _ in result['recurrent_edges']),
             ('nonconstant cycle in initial palette', d))
        states += result['states']
    need((len(divisors), states) == (4104, 129713), 'complete initial palette')
    targeted = set()
    for a, b in product((-1, 0, 1), repeat=2):
        d0 = (a+P*((b-a)*pow(P, -1, Q) % Q)) % (P*Q)
        targeted.update(range(d0, 1000001, P*Q))
    targeted.update((42664, 42666))
    targeted = {d for d in targeted if d >= 2}
    nontrivial = []
    for d in sorted(targeted):
        result = carries.audit(d)
        need(not result['branches'], ('targeted branching', d))
        if result['recurrent_states'] > result['components']:
            nontrivial.append(result)
    need(len(targeted) == 291 and [r['d'] for r in nontrivial] == [42666],
         'complete targeted residue palette')
    edges = nontrivial[0]['recurrent_edges']
    need((-39454, -39569, 0, 0) in edges and
         (-39569, -39454, 1, 1) in edges, 'periodic carry calibration')
    return {'initial_divisors': len(divisors), 'initial_states': states,
            'targeted_divisors': len(targeted), 'nontrivial': nontrivial}


def filter_checks():
    stated = (-1, 0, -1, 0, 1, 1, 1, 1, -1)
    found = []
    for m in range(1, 9):
        weights = [P**i*Q**(m-i) for i in range(m+1)]
        for coefficients in product((-1, 0, 1), repeat=m+1):
            if coefficients[-1] == 0 or sum(coefficients) != 1:
                continue
            value = sum(a*b for a, b in zip(coefficients, weights))
            if 0 < value < Q**m:
                found.append(coefficients)
    need(found == [stated], 'complete small filter coefficient range')
    domain = filters.domain(stated)
    need(domain['component_sizes'] == [1, 1, 4, 7, 7, 16] and
         domain['recurrent_states'] == 36 and len(domain['branches']) == 2,
         'exact first filter domain')
    failure = native.filter_audit()
    need(failure['g_source'] == '1771072261576766039' and
         failure['candidate_g'] == '19769569908359117' and
         failure['candidate_next'] == '37531292872900512',
         'native failed-filter witness')
    quinary = sum(c*F(3125, 128)**i for i, c in enumerate(stated))
    need(quinary < 0, 'ternary filter does not contract the quinary grammar')
    return {'domain': domain, 'failure': failure, 'quinary_value': str(quinary)}


def z_checks():
    fixtures = [zbridge.fixture(5, '110'), zbridge.fixture(17, '11110111000')]
    need([row['proper_residues'] for row in fixtures] == [[0, 7], [0, 221]],
         'proper stopped residues')
    need([row['sparse_gap'] for row in fixtures] == [19, 42], 'exact sparse gaps')
    need(all(row['finite_words'] == 256 and row['band_nonempty'] == 9
             for row in fixtures), 'complete binary and real-band tests')
    grouped = grouping.grouping()
    need(sum(row['words'] for row in grouped) == 510, 'grouped anchor range')
    sparse = [grouping.sparse(5, '110'), grouping.sparse(17, '11110111000')]
    need([len(row['rows']) for row in sparse] == [32, 32] and
         [max(v['blocks'] for v in row['rows']) for row in sparse] == [101, 216],
         'complete sparse source fixtures')
    return {'fixtures': fixtures, 'counterexamples': zbridge.counterchecks(),
            'grouping': grouped, 'sparse': sparse}


def main():
    evidence_parser(__doc__).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    checker = Checker()
    results = {}
    checks = [('full scalar covers', scalar_checks),
              ('native conjugacy and joint CRT', native_cube),
              ('restricted natural shadows', native.shadow_audit),
              ('coprime source residues', residue_graphs),
              ('bounded divisor graphs', divisor_graphs),
              ('filter domain and failures', filter_checks),
              ('negative cycles and Z-band repairs', z_checks)]
    for name, check in checks:
        try:
            results[name] = check()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)
    (OUTPUT / 'details.json').write_text(json.dumps(results, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
