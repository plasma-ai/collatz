"""Exact state-dependent word rewrites and finite supplier controls.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/state_rewrites/evidence/main.py

Full and --quick perform the same checks. Standard library exact integers and
Fractions, plus tools.Checker/evidence_parser; normally less than one minute.
Checks both displayed block dictionaries, all literal phases and complete
conductors for the listed mixed families, actual periods and maximum drops,
the finite four-anchor terminal controls, and every word/pair in the fifteen
supplier cells with 3<=t<=14 and 3^t<2^R<(10/3)^t. Also checks all 705432
words in the beta cell. Infinite family conclusions use the written proofs.
No ordinary-source coverage, independent review or proof of L526 is asserted.
"""

import json
from collections import defaultdict, deque
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser
from util import anchor_descent, chainfree_family, mixed_swap, native_supplier
from util.core import carry, decode, det, native, period, phases, words
from util.press_controls import cycle, recognize


def need(condition, message):
    if not condition:
        raise ValueError(message)


def weighted_blocks_and_families():
    mod = chainfree_family
    need(mod.constants()[4:6] == (Q(6561, 16384), Q(22567, 128304)), 'uniform minimum constants')
    for block, expected in ((mod.P, (7169, 10961, 22567)), (mod.N, (232187, 270203, 956893))):
        u, v, f = (block[k] for k in ('u', 'v', 'f'))
        need(tuple(map(carry, (u, v, f))) == expected, 'retained weighted block carries')
        a, b = 3 ** len(f), 2 ** sum(f)
        need(2 * carry(u) == carry(f) + 3*b - 5*a, 'first weighted block identity')
        need(4 * carry(v) == carry(f) + 5*b - 3*a, 'second weighted block identity')
        state = mod.START
        for e, g, h in zip(u, v, f):
            need(state[0] != state[2], 'no equal slope at a literal phase')
            state = mod.step(state, e, g, h)
        need(state == mod.swap(mod.START), 'state exchange')
    u, v, f = (mod.P[k] for k in ('u', 'v', 'f'))
    need(native(u+v) == native(f) == 1631, 'single-block full conductor')
    need((period(u+v), period(f)) == (16, 8), 'single-block primitive periods')
    need(min(phases(u+v)) == Q(6865, 1631) and min(phases(f)) == Q(14501, 1631), 'single-block minima')
    need(not any(sum((u+v+u+v)[i:i+8]) == 13 for i in range(16)), 'single-block absence of half cuts')
    for r in (3, 5, 7, 11, 31, 101, 251, 503):
        rec = mod.run(mod.balanced(r))
        need(rec['source_period'] == 2*rec['t'] and rec['target_period'] == rec['t'], 'original primitive periods')
        need(int(rec['q']) > 1, 'rational examples are not ordinary sources')
    for r in (8, 16, 32, 64, 128, 256):
        rec = mod.run(mod.coprime_balanced(r))
        need(rec['counts_gcd'] == 1 and rec['t'] % 2 == 1, 'coprime odd counts')
        need(int(rec['q']) > 1, 'coprime examples are not ordinary sources')


def equal_clock_families():
    for block in (mixed_swap.PLUS, mixed_swap.PLUS_MARKED, mixed_swap.MINUS):
        u, v, f = (block[k] for k in ('u', 'v', 'f'))
        plus = 2**sum(f) + 3**len(f)
        need(carry(u) == 4*carry(f) - 3*plus and carry(v) == 4*carry(f) + 3*plus, 'equal-clock identities')
    for r in (3, 5, 7, 11, 31, 101, 251, 503):
        rec = mixed_swap.run(mixed_swap.balanced(r))
        need(rec['source_period'] == 2*rec['t'] and rec['source_fives'] == r, 'primitive marked source')
    u, v, f = mixed_swap.build('+', mixed_swap.PLUS)
    need(native(u+v) == native(f) == 186793, 'prime retained in the different trace source')
    need((period(u+v), period(f)) == (30, 15), 'different prime source actual periods')
    need(all(x.denominator == 1 for x in phases(u+v, 186793)+phases(f, 186793)), 'different prime source all integer phases')


def terminal_anchors():
    prime = (1,)*12 + (2, 3, 7)
    f0 = (1, 1, 1, 1, 1, 3, 2, 1, 2, 1, 2, 1, 2, 1, 4)
    moves, _ = anchor_descent.choices(prime)
    need(len(moves) == 2 and {m[1] for m in moves} == {f0}, 'two prime-source descents')
    need(native(f0) == 13*186793 and max(phases(f0)) == Q(224001521, 13*186793), 'full terminal conductor and maximum')
    for w in (f0, (1, 1, 1, 2, 1, 3, 1, 1, 2, 3), (1, 2, 2)):
        moves, rows = anchor_descent.choices(w)
        need(not moves and sum(row['returns'] for row in rows) == 2, 'all four maps at all phases, no rank decrease')
        need(all(not row['rank_down'] for row in rows if row['returns']), 'closing moves reverse descent')
    for r in (3, 5):
        u, v, _ = chainfree_family.build(chainfree_family.balanced(r))
        moves, rows = anchor_descent.choices(u+v, only_peak=True)
        need(not moves and not any(row['returns'] for row in rows), 'peak anchors fail closure')
    for r in (8, 16, 32):
        _, _, f = chainfree_family.build(chainfree_family.coprime_balanced(r))
        moves, _ = anchor_descent.choices(f, only_peak=True)
        need(not moves, 'peak rule fails maximum descent on coprime target')


def supplier_cells():
    rows = json.loads((Path(__file__).parent / 'assets' / 'supplier_cells.json').read_text())
    domain = [(t, R) for t in range(3, 15) for R in range(t, 2*t)
              if 3**t < 2**R and 2**R * 3**t < 10**t]
    need([(row['t'], row['R']) for row in rows] == domain, 'complete declared cell domain')
    total = 0
    for row in rows:
        actual = native_supplier.cell(row['t'], row['R'])
        stats = actual['stats']
        count = stats.get('E_pairs', 0)
        need(count == row['pairs'] == stats.get('has_same_forcing_target', 0), 'every E-linked pair has a target in this cell')
        need(not actual['bad'] and not actual['below_size_controls'], 'no omitted failure')
        need(sorted(actual['minimal_target_conductors']) == row['antichain'], 'complete divisibility antichain')
        total += count
    need(len(rows) == 15 and total == 36894, 'finite scope')
    beta = native_supplier.beta_control()
    need(beta['counts'] == {'words': 705432, 'mod31': 22560, 'mod1327': 540, 'joint': 0}, 'separate prime cancellation does not supply joint cancellation')
    need(beta['normalized_minimum'] == '47/191', 'size hypothesis missing in beta')


def failure_witnesses():
    rec = json.loads((Path(__file__).parent / 'assets' / 'few_cut.json').read_text())
    u, v = tuple(rec['u']), tuple(rec['v'])
    w = u + v
    t, R = len(u), sum(u)
    xs = phases(w)
    cuts = [i for i in range(2*t) if sum((w+w)[i:i+t]) == R]
    need(cuts == [0, t] and period(w) == 26 and native(w) == 502829, 'only antipodal cuts')
    need(min(xs) == Q(1528787, 502829) > 3, 'large minimum without an extra cut')
    a, b = 3**t, 2**R
    for i in cuts:
        rot = w[i:] + w[:i]
        delta = xs[(i+t) % (2*t)] - xs[i]
        value = carry(rot[:t]) - a*delta
        need(value == (b-a)*xs[(i+t) % (2*t)], 'same-anchor corrected carry')
        need(value.denominator != 1 or decode(int(value), t, R) is None, 'unchanged source anchor cannot have shorter word')
    pieces = ((1, 1, 3, 1, 3, 2, 1), (5, 2, 1, 1, 1, 1, 1), (1, 2, 1, 3, 2, 1, 2))
    w = sum(pieces, ())
    a, b = 3**7, 2**12
    c0, c1, c2 = map(carry, pieces)
    plus = b*b + a*b + a*a
    need((a*(c0-c2)+b*(c1-c2)) % plus == 0, 'three-piece cyclotomic cancellation')
    need(native(w) == 1909 and period(w) == 21, 'three-piece native source')
    need(decode(c0+c1+c2, 7, 12) is None, 'three-piece sum is not a shorter carry')
    need(gcd(b-a, plus) == 1, 'coprime factors')


def named_controls():
    for m, d, seeds in ((3, 1, (1, -1, -5, -17)), (3, -1, (5, 17)), (5, 1, (13, 17)), (3, 5, (23,))):
        for seed in seeds:
            w = cycle(seed, m, d)
            xs = phases(w, d, m)
            need(xs[0] == seed and all(x.denominator == 1 for x in xs), 'literal named integer control')
            need(not recognize(w), 'no primitive control admitted by even-list grammar')
    controls = (
        ((1, 1, 1, 1, 4), (1, 1, 2, 2, 2), 499),
        ((1, 1, 4, 1, 4, 1, 1, 2), (5, 3, 1, 2, 1, 1, 1, 1), 67),
        ((1, 1, 3), (1, 3, 1), 59),
    )
    for u, v, q in controls:
        need(native(u+v) == q and not recognize(u+v), 'changed-forcing control')
        xs = phases(u+v, q)
        need(all(x.denominator == 1 for x in xs), 'all changed-forcing source phases')
        t, R = len(u), sum(u)
        need(sum(v) == R, 'control half counts')
        need(not any(q*carry(f) % (2**R-3**t) == 0 for f in words(t, R)), 'complete empty shorter target cell')
    for block, expected in ((chainfree_family.P, (1974562, 1479286)), (chainfree_family.N, (249017114, 184404126))):
        u, v, f = (block[k] for k in ('u', 'v', 'f'))
        a, b = 5**len(f), 2**sum(f)
        defects = (2*carry(u, 5)-carry(f, 5)-3*b+5*a, 4*carry(v, 5)-carry(f, 5)-5*b+3*a)
        need(defects == expected, 'multiplier-five control defects')


def finite_state_splicing():
    records = json.loads((Path(__file__).parent / 'assets' / 'splice_paths.json').read_text())
    edges = defaultdict(dict)
    swap, step = chainfree_family.swap, chainfree_family.step
    for rec in records:
        u, v, f = (tuple(rec[k]) for k in ('u', 'v', 'f'))
        a, c = Q(rec['a']), Q(rec['c'])
        state = first = (a, c, a, -c)
        for label in zip(u, v, f):
            end = step(state, *label)
            edges[state][end] = label
            edges[swap(state)][swap(end)] = (label[1], label[0], label[2])
            state = end
        need(state == swap(first), 'retained path exchanges states')
    vertices = set(edges) | {end for nexts in edges.values() for end in nexts}
    need(len(records) == 16 and len(vertices) == 198 and sum(map(len, edges.values())) == 236, 'exact retained graph')
    for start in vertices:
        if start[0] == start[2]:
            continue
        visited, queue = {start}, deque([start])
        while queue:
            state = queue.popleft()
            for end in edges.get(state, {}):
                if end[0] != end[2] and end not in visited:
                    visited.add(end)
                    queue.append(end)
        need(swap(start) not in visited, 'no exchanged path avoiding all equal slopes')


def main():
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    for test in (weighted_blocks_and_families, equal_clock_families, terminal_anchors,
                 supplier_cells, failure_witnesses, named_controls, finite_state_splicing):
        try:
            test()
        except (ArithmeticError, ValueError, KeyError, StopIteration) as error:
            checks.check(test.__name__, False, str(error))
        else:
            checks.check(test.__name__, True)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
