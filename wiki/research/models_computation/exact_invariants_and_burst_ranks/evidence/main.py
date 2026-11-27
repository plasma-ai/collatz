"""Check partial chart feasibility and exact boundary closure for burst ranks.

From the repository root:
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/evidence/main.py

Read the retained rational chart, check all 95 covered and 160 omitted edges
on odd u<=63 and 1<=k<=8, close every source trajectory, and verify the
quotient on all members of its observed fibers. All arithmetic is integral
or Fraction arithmetic. Requires the standard library and tools.Checker;
runtime is a few seconds or less. No solver, network or source PDF is used.
No finite feasible chart or orbit census is interpreted as a global rank.
"""

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def address(n):
    if n <= 0 or n % 2 == 0:
        raise ValueError('positive odd integer required')
    x = n + 1
    k = (x & -x).bit_length() - 1
    return k, x >> k


def quotient(n):
    k, v = address(n)
    s = 0
    while v % 3 == 0:
        v //= 3
        s += 1
    return k + s, v


def burst(n):
    address(n)
    count = 0
    while n % 2:
        n = (3 * n + 1) // 2
        count += 1
        if count > 1000:
            raise RuntimeError('unfinished witness odd run')
    while n % 2 == 0:
        n //= 2
    return n


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    asset = Path(__file__).resolve().parent / 'assets' / 'partial_affine_chart.json'
    raw = json.loads(asset.read_text())['table']
    table = {int(u): tuple(map(Fraction, values)) for u, values in raw.items()}
    check.check('exact chart domain', set(table) == set(range(1, 64, 2)))
    check.check('chart lower bounds on full rays',
                all(a >= 0 and a + b >= 0 for a, b in table.values()))
    covered, omitted = [], []
    edges = {}
    max_length = 0
    sources = [2**k * u - 1 for u in range(1, 64, 2) for k in range(1, 9)
               if (k, u) != (1, 1)]
    for start in sources:
        k, u = address(start)
        end = burst(start)
        kp, up = address(end)
        if up in table:
            a, b = table[u]
            ap, bp = table[up]
            check.check(f'partial chart margin at {start}', a * k + b >= ap * kp + bp + 1)
            covered.append((start, end))
        else:
            omitted.append((start, end))
        n, length = start, 0
        while n != 1:
            if length >= 256:
                raise RuntimeError(f'unfinished trajectory from {start}; no classification made')
            following = burst(n)
            edges[n] = following
            n = following
            length += 1
        max_length = max(max_length, length)
    check.check('complete initial coverage counts',
                len(sources) == 255 and len(covered) == 95 and len(omitted) == 160)
    check.check('first omitted boundary edge', omitted[0] == (127, 1093))
    units = {address(n)[1] for edge in edges.items() for n in edge}
    check.check('exact closed panel', len(edges) == 610 and len(units) == 370 and max_length == 40)
    witness = (41, 31, 121, 91, 103, 175, 445, 167)
    check.check('affine obstruction belongs to closed panel',
                all(edges.get(n) == following for n, following in zip(witness, witness[1:])))

    quotient_edges = {}
    for n, following in edges.items():
        q = quotient(n)
        if q in quotient_edges:
            check.check(f'equal actual successor in class {q}', quotient_edges[q] == following)
        quotient_edges[q] = following
    checks = 0
    for (j, v), following in quotient_edges.items():
        x = 3**j * v - 1
        exponent = (x & -x).bit_length() - 1
        check.check(f'quotient successor formula {j},{v}', x >> exponent == following)
        for k in range(1, j + 1):
            n = 2**k * 3**(j - k) * v - 1
            check.check(f'fiber member {j},{v},{k}', quotient(n) == (j, v) and burst(n) == following)
            checks += 1
    check.check('declared quotient finite coverage', len(quotient_edges) == 479 and checks == 1454)
    simple_path = (27, 31, 121, 91)
    check.check('run-length-only correction obstruction',
                all(burst(n) == following for n, following in zip(simple_path, simple_path[1:]))
                and address(27)[0] == address(91)[0] == 2 and 91 > 27)
    print('95 covered / 160 omitted edges; all 255 sources close to 1; 610 edges, 479 quotient classes.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
