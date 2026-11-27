"""Exact finite controls for separated carry potentials.

Full run: three finite graphs, all arithmetic families and both entry boxes.
Quick run: the smallest graph, with all remaining checks unchanged.
Expected runtime is tens of seconds; infinite statements use the written proof.
"""

import json
import math
from pathlib import Path

from tools import Checker, evidence_parser
from util import bellman, two_entry


def general_families(check):
    records = []
    for h in range(3, 13):
        modulus = 2 ** (2 * h + 1)
        r = ((2**h - 11) * pow(3**h, -1, 2 ** (h + 1))) % 2 ** (h + 1)
        u0 = ((2**h * r - 11) * pow(3**h, -1, modulus)) % modulus
        u = next(u0 + j * modulus for j in range(3) if (u0 + j * modulus) % 3 == 1)
        check(u > 1 and math.gcd(u, 6) == 1 and r % 2 == 1, 'CRT source bank')
        period = 2 ** (2 * h)
        check(pow(3, period, modulus) == 1, 'exact exponent period')
        for j in range(2 if h <= 5 else 1):
            a = b = h + period * j
            m, remainder = divmod(u * 3**a + 11, 2**h)
            n, remainder2 = divmod(3**b * m + 11, 2**h)
            check(remainder == remainder2 == 0, 'integral growth quotients')
            check(math.gcd(m, 6) == math.gcd(n, 6) == 1, 'prime-to-six growth banks')
            check(m % 2 ** (h + 1) == r, 'first exact odd quotient')
            check((3**b * m + 11) % 2 ** (h + 1) == 2**h, 'second exact odd quotient')
            k = h
            while 2**k * u <= 3**h:
                k += 1
            toll = 2**k * u - 3**h
            bellman.edge(1, u, h, k, toll, h)
            bellman.edge(u, m, a, h, 11, h)
            bellman.edge(m, n, b, h, 11, h)
            check(3 ** (a + b + h) > 11 * 3**b + 11 * 2**h, 'case-II positive exclusion')
            check(all((3**e + 11) % 8 != 0 for e in range(h, h + 8)),
                  'case-II prefix integrality exclusion')
            records.append({'h': h, 'j': j, 'u': u, 'r': r, 'A': a, 'B': b,
                            'bank_bits': [m.bit_length(), n.bit_length()]})
    check(len(records) == 13, 'declared CRT family coverage')
    return records


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path,
                        default=Path(__file__).resolve().parent / 'output')
    args = parser.parse_args()
    checker = Checker(quiet=True)

    def check(condition, message):
        if not checker.check(message, bool(condition)):
            raise RuntimeError(message)

    bellman.check = check
    two_entry.check = check
    report = {
        'families': [bellman.families(3, 6, 1), bellman.families(4, 54, 7),
                     bellman.families(3, 432, 13)],
        'closing': bellman.closing_tests(),
        'fixed_valuations': bellman.polynomial_valuation_tests(),
        'single_entry': bellman.entry_tests(),
        'two_entry': [two_entry.run(0), two_entry.run(1)],
        'general_separation': general_families(check),
    }
    expected = {'nondegenerate': 4600, 'I.a': 51, 'I.b': 2, 'I.c': 17}
    for row in report['two_entry']:
        check(row['candidate_counts'] == expected, 'complete declared degeneration coverage')
    graph_parameters = [(3, 31, 48)] if args.quick else [(3, 31, 48), (3, 97, 96), (4, 97, 96)]
    report['graphs'] = [bellman.finite_graph(*parameters) for parameters in graph_parameters]
    for row in report['graphs']:
        check(row['raw_edges_checked'] == len(row['banks']) ** 2 * (row['Dmax'] - row['h'] + 1),
              'complete declared graph exponent coverage')
    report['scope'] = 'Finite exact controls; no asymptotic cycle bound or independent tier.'
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir / 'checks.json').write_text(json.dumps(report, indent=2) + '\n')
    print(report['scope'])
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
