"""Replay normal forms, finite chart closures, and actual-source boundary returns.

Run from the repository root:
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/source_boundaries/evidence/main.py

Full domain: normal-form identities on seven retained complete rational sources;
all padding words of lengths 1..5 over 0..10 for offsets below 2000; the 7646
specified eventual-transition seeds and their 115 cycles; every exceptional
transition in 15 complete all-letter graphs; 30100 phase/seed return tests;
the complete two-run modular obstruction and two finite count searches;
seven two/three-run and seven sparse boundary targets; fourteen native controls.
Uses exact integers/Fractions, standard library and tools.Checker. Loads the
declared neighboring chart_components/evidence/util/core.py and its retained
word assets by tree-relative paths. No private inputs or cached success output.
Expected runtime: under three minutes, one process, below 4 GiB. Every failed
obligation exits nonzero, including under -O. Infinite statements also require
the owning pages' arguments. This replay proves no uniform ordinary-source
supplier, chart classification, or exclusion of a Collatz cycle.
"""

from fractions import Fraction as F
from math import gcd

from tools import Checker, evidence_parser
from util.charts import LOCKS, basin, catalog, closure, eventual
from util.core import inputs, need, numerator, physical, source, trace, transport
from util.normal import offset_census, verify_normal
from util.returns import (
    BOUNDARY_TARGETS,
    RUN_TARGETS,
    boundary_bits,
    companion,
    no_two_run,
    run_bits,
    run_formula,
    sparse,
    weights,
)

CHECKER = Checker()


def check(label, condition):
    need(CHECKER.check(label, bool(condition)), label)


def normal_forms(rows):
    bit_lengths = [verify_normal(w, rows[name]) for name, w in inputs().items()]
    check(
        'exact normal form and local 43-adic countermodels on seven sources',
        bit_lengths == [404, 657, 1933, 657, 657, 1933, 1926],
    )
    check('complete bounded least-offset census', offset_census() == [175, 269, 295])


def all_letter_components(rows):
    f, g = (F(2), F(0)), (F(2), F(1))
    for a in list(range(81)) + [200, 1000]:
        k, e = a + 4, a + 8
        c = 3**k + 2 ** (a + 1)
        bf = [0] + [1] * a + list(map(int, '1001101'))
        bg = [1] * a + list(map(int, '11011000'))
        need((len(bf), sum(bf), len(bg), sum(bg)) == (e, k, e, k), 'two-chart counts')
        need(
            numerator(bf) == 2 * c + 2**e and numerator(bg) == 2 * c - 3**k,
            'two-chart numerator formulas',
        )
        need(
            transport(f, a) == (g, bf) and transport(g, a) == (f, bg),
            'two-chart literal transitions',
        )
    word = inputs()['coprime_contents_61']
    row = physical(word)
    x = row['anchors'][0]
    values, _ = trace(2 * x, 2 * row['E'])
    check(
        'complete two-chart system preserves the physical period on coprime61',
        values[row['E']] == 2 * x + 1
        and values[-1] == 2 * x
        and len(set(values[:-1])) == 2 * row['E'] == 1322,
    )
    for text in LOCKS:
        h = tuple(map(F, text))
        need(eventual(h) == h, 'retained lock is eventual fixed state')
        for a in (0, 1):
            out, _ = transport(h, a)
            need(
                basin(out[1] - out[0])[0] == 'other_cycle', 'lock small-letter failure'
            )
    check(
        'all eighteen small-letter outputs of nine locks leave the required basin', True
    )
    suffixes, seeds, cycles, failures = catalog()
    fixed = [cycle[0] for cycle in cycles if len(cycle) == 1]
    pairs = [cycle for cycle in cycles if len(cycle) == 2]
    check(
        'fully specified eventual-transition catalog',
        (suffixes, seeds, len(cycles), len(fixed), len(pairs), failures)
        == (65, 7646, 115, 100, 15, 7493),
    )
    for h in fixed:
        need(
            any(
                basin((t := transport(h, a)[0])[1] - t[0])[0] != 'minus_one'
                for a in (0, 1)
            ),
            'fixed seed escaped the stated immediate failure test',
        )
    sizes = [len(closure(cycle[0])) for cycle in pairs]
    check(
        'all fifteen all-letter closures have a reversing two-coloring',
        sizes == [12, 10, 8, 6, 2, 2, 2, 4, 2, 2, 3, 2, 2, 2, 2],
    )
    for name, expected in [
        ('coprime_contents_61', 6100),
        ('square_free_179', 17900),
        ('late_defect', 6100),
    ]:
        row, tested = rows[name], 0
        for lam, mu in fixed:
            for x in row['anchors']:
                y = lam * x + mu
                if y <= 2:
                    continue
                n, d = y.numerator, y.denominator
                first, odds = n, 0
                for _ in range(row['E']):
                    if n & 1:
                        n = (3 * n + d) // 2
                        odds += 1
                    else:
                        n //= 2
                need(
                    n != first or odds != row['K'],
                    'unexpected one-lap fixed-seed return',
                )
                tested += 1
        check(
            f'no one-lap return in the stated 100-seed phase test: {name}',
            tested == expected,
        )


def order_check(a, m, n):
    need(pow(a, n, m) == 1, 'multiplicative order upper bound')
    for p in range(2, n + 1):
        if n % p == 0 and all(p % j for j in range(2, int(p**0.5) + 1)):
            need(pow(a, n // p, m) != 1, 'multiplicative order lower bound')


def modular_run_obstruction():
    def solutions(m, ku, uv, vv):
        r = 3 * pow(2, -1, m) % m
        order_check(r, m, uv)
        order_check(2, m, vv)
        return [
            (u, v)
            for u in range(uv)
            for v in range(vv)
            if (pow(r, ku, m) + (pow(2, v, m) - 1) * pow(r, ku - u, m) - pow(2, v, m))
            % m
            == 0
        ]

    s43 = solutions(43, 216, 21, 14)
    s85 = solutions(85, 216, 16, 8)
    order_check(3, 3655, 336)
    order_check(2, 3655, 56)
    check(
        'complete opposing parity residue proof for content 3655',
        s43 == [(3, 1), (13, 9), (14, 7)]
        and s85 == [(4, 6), (12, 2)]
        and pow(3, 216, 3655) == pow(2, 36, 3655),
    )


def source_returns(rows):
    run_minima, boundary_minima, boundary_bitsizes = [], [], []
    for name, word in inputs().items():
        row = rows[name]
        k, e, c, d = (row[key] for key in ('K', 'E', 'C', 'D'))
        g = gcd(c, d)
        params = RUN_TARGETS[name]
        bits = run_bits(k, e, params)
        need(numerator(bits) == run_formula(k, params), 'run-word formula')
        if len(params) == 4:
            need(no_two_run(k, e, g), 'complete two-run first failure')
        record = companion(row, bits, word)
        run_minima.append(record['minimum'])
        ws = weights(word, k)
        need(c + d == 258 * sum(ws), 'source-boundary weight identity')
        folded = 240 * sum(ws) - d
        choices = [
            (i, j, 8 * (2**j - 1) * w % g)
            for i, w in enumerate(ws)
            for j in range(1, 5)
        ]
        hit = sparse(choices, -folded % g, g)
        need(hit == BOUNDARY_TARGETS[name], 'deterministic sparse construction')
        shifts = dict(hit)
        bits = boundary_bits(word, shifts)
        cb = numerator(bits)
        need(
            cb
            == -d
            + sum((232 + 8 * 2 ** shifts.get(i, 0)) * w for i, w in enumerate(ws)),
            'exact boundary numerator',
        )
        need(
            sum((29 + 2 ** shifts.get(i, 0)) * w for i, w in enumerate(ws)) % g == 0,
            'five-digit full-content relation',
        )
        record = companion(row, bits, word)
        boundary_minima.append(record['minimum'])
        boundary_bitsizes.append(record['coefficient_bits'])
        check(
            f'run and boundary companions close at every actual source block: {name}',
            True,
        )
    check(
        'retained target minimum floors and coefficient sizes',
        run_minima == [0, 20, 316, 20, 20, 316, 244]
        and boundary_minima == [4, 150, 6814, 267, 217, 3841, 3839]
        and boundary_bitsizes == [400, 659, 1941, 662, 659, 1948, 1943],
    )
    check(
        'constant boundary shifts retain the missing factor 43',
        [(232 + 8 * 2**j) % 43 for j in range(5)] == [25, 33, 6, 38, 16],
    )


def centralizer_scope():
    word = [3] * 51 + [2] * 8 + [0, 4]
    row = source(word)
    h = F(301, 81), F(-146, 81)
    out, bits = h, []
    for a in word:
        out, block = transport(out, a)
        bits.extend(block)
    c, d = row['C'], row['D']
    shifted = h[0] + d, h[1] - c
    need(out == h, 'retained U whole-word return')
    need(h[0] * c + h[1] * d == numerator(bits), 'U companion')
    need(
        shifted[0] * c + shifted[1] * d == numerator(bits),
        'whole-word centralizer freedom',
    )
    x, nxt = row['anchors'][:2]
    check(
        'letterwise uniqueness does not imply whole-word chart uniqueness',
        h != shifted
        and h[0] * x + h[1] == shifted[0] * x + shifted[1]
        and h[0] * nxt + h[1] != shifted[0] * nxt + shifted[1],
    )


def controls():
    rows = [
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 5, 19),
        (3, 5, 23),
        (3, 5, 187),
        (3, 59, 133),
        (3, 59, 217),
        (3, 47, 65),
        (3, 1, 1),
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
    ]
    for m, c, start in rows:
        seen, n = set(), start
        while n not in seen and len(seen) < 100000:
            seen.add(n)
            n = (m * n + c) // 2 if n % 2 else n // 2
        need(n == start, 'native control cycle')
    values, _ = trace(F(27), 70)
    check(
        'fourteen native controls and the ordinary 27 transient survive',
        values[-1] == 1 and len(set(values)) == 71,
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    rows = {name: source(w) for name, w in inputs().items()}
    normal_forms(rows)
    all_letter_components(rows)
    modular_run_obstruction()
    source_returns(rows)
    centralizer_scope()
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
