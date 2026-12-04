"""Recompute the finite witnesses for L2680-L2705 and integer transport.

Run from the repository root with uv run --no-sync python <this file>.
Uses exact Python integers and fractions; no external data or cached output.
Allow several minutes for the full finite enumerations, longer on a busy
host. It verifies the sparse
seed counterexample by two complete enumerations, its three-term repair, local
unit counterexamples, ordinary reset witnesses, and complete residue joins on
the retained controls. It also checks bounded joint lattices, ordinary
nonclosing lifts, signed agreement arcs and exact endpoint/middle selection.
The large (23,37) strip has complete grammar counts but only one target replay.
Further legs check the periodic-minimum input gates, exact leastness of the
opposite-conductor controls, and three occupied correction counterexamples,
including every closure obligation of a fixed eighteen-word invariant family.
It proves no unit-source nonemptiness theorem.
"""

import json
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser
from util.boundary import check_boundaries
from util.model import (compositions, folds, legal_heights, numerator, profile,
                        replay, rho, smooths, targets_by_words, ternary_splits,
                        valuation2)
from util.reset_checks import check_resets
from util.residue import solve
from util.selection_checks import check_selection
from util.correction_checks import check_corrections
from util.leastness_checks import check_leastness
from util.sign_block_checks import check_sign_blocks
from util.modular_checks import check_modular
from util.two_loop_checks import check_two_loops
from util.contracting_tail_checks import check_contracting_tails
from util.return_envelope_checks import check_return_envelopes
from util.recomputed_pole_checks import check_recomputed_pole
from util.short_return_checks import check_short_returns
from util.continuation_checks import check_continuation
from util.ordered_reset_checks import check_ordered_resets
from util.cut_checks import check_cuts
from util.signed_bridge_checks import check_signed_bridges
from util.twin_selection_checks import check_twin_selection
from util.phase_displacement_checks import check_phase_displacement
from util.supplier_sample_checks import check_supplier_samples


CHECKER = Checker(quiet=True)


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def sparse_check(data):
    row = data['sources']['sparse62167915']
    word, d = tuple(row['word']), row['forcing']
    p = profile(word)
    need((p['t'], p['a'], p['D'], p['M']) == (10, 16, 6487, 124585), 'sparse source totals')
    need(all(word != word[i:] + word[:i] for i in range(1, len(word))), 'primitive source word')
    need(len(set(p['H'])) > 1 and d == 499 * p['M'], 'changing height and forcing')
    xs = [d * x for x in p['x']]
    need(all(x.denominator == 1 and x % 2 == 1 for x in xs), 'ordinary odd source')
    need(len(set(xs)) == 20, 'twenty distinct source values')
    need(min(xs) == 600776357 and min(p['x']) > 9, 'exact source minimum')
    need(gcd(d, *(int(x) for x in xs)) == 1, 'no common scale')
    for i, exponent in enumerate(word):
        need(3 * xs[i] + d == 2**exponent * xs[(i + 1) % len(xs)], 'every source transition')
    need(p['S'][0] == F(39327, 499) and p['U'][0] == F(-187061, 124585), 'both unit integrality premises absent')
    need(p['D'] // gcd(p['D'], d) == 13, 'nontrivial target modulus')

    targets = targets_by_words(word, d)
    by_heights = {}
    for q in legal_heights(p['alpha'], p['H'][:p['t']]):
        N = numerator(p['c'], q)
        if d * N % p['D'] == 0:
            by_heights[d * N // p['D']] = q
    need({R: item['q'] for R, item in targets.items()} == by_heights, 'two complete target enumerations agree')
    need(len(targets) == 27, 'exactly 27 targets')
    for q in ([0] * p['t'], p['H'][:p['t']]):
        need(d * numerator(p['c'], q) % p['D'] != 0, 'endpoint height word fails')

    for cut in range(p['t']):
        S, U = int(d * p['S'][cut]), int(d * p['U'][cut])
        P, Q = (S + U) // 2, (S - U) // 2
        starts = {item['path'][cut] for item in targets.values()}
        needed = {V - R for V in (P, Q) for R in starts}
        need(not (starts & folds(F(S), F(U), p['H'][cut])), 'no translated fold at this cut')
        need(not (starts & ternary_splits(S)), 'no ternary split at this cut')
        for extra in (0, 1, 4, 16, 64):
            monomials = smooths(S * 2**extra)
            signed = [0, *monomials, *(-m for m in monomials)]
            allowed = set(signed)
            need(not any(carry - first in allowed for carry in needed for first in signed), 'no two-term representation at stated radius')
            if extra == 0:
                pairs = {x + y for i, x in enumerate(signed) for y in signed[i:]}
                need(not (pairs & needed), 'independent complete pair-sum exclusion')

    repair = data['three_term']
    k0 = 2**10 * 3**10 - 2**9 * 3**3 - 2 * 3**15
    need(repair['carry'] == [2**10 * 3**10, -2**9 * 3**3, -2 * 3**15], 'three allowed monomials')
    P0 = int(d * (p['S'][0] + p['U'][0]) / 2)
    R0 = P0 - k0
    need((P0, k0, R0) == (2403105428, 31754538, 2371350890), 'three-term seed')
    path = replay(p, R0, d)
    need(path == tuple(repair['path']) and path[-1] == R0, 'exact third-injection path')
    q = tuple(map(valuation2, path[:-1]))
    v = tuple(p['alpha'][i] + q[(i + 1) % p['t']] - q[i] for i in range(p['t']))
    need(q == tuple(repair['q']) and v == tuple(repair['v']), 'exact heights and literal word')
    N = numerator(p['c'], q)
    need(N == 247442 and p['D'] * R0 == d * N and N % p['D'] == 936, 'forcing-sensitive target conductor')
    Ppath = [int(d * (p['S'][i] + p['U'][i]) / 2) for i in range(p['t'] + 1)]
    carries = [P - R for P, R in zip(Ppath, path, strict=True)]
    need(carries[-1] == 125097977 == carries[0] - d * p['U'][0], 'twisted source and periodic target seam')
    for i, alpha in enumerate(p['alpha']):
        need(2**alpha * carries[i + 1] == 3 * carries[i] + d * (2**p['ell'][i] - 2**q[i]), 'signed carry equation')


def controls_check(data):
    empty = {'den11', 'den24917', 'den1753', 'forcing59', 'forcing2741'}
    for name, row in data['sources'].items():
        word, d = tuple(row['word']), row['forcing']
        for forcing in sorted({1, d}):
            result = solve(word, forcing)
            expected = 'empty' if forcing == 1 or name in empty else 'witness'
            need(result['status'] == expected, name + ': complete residue join')
        if name.startswith('den'):
            p = profile(word)
            need(all(s.denominator == 1 for s in p['S']), name + ': ordinary unit S')
            need(all(u.denominator == d for u in p['U']), name + ': missing full ordinary U')
            S, U = int(p['S'][0]), p['U'][0]
            modulus = 2**p['a']
            residue = U.numerator * pow(U.denominator, -1, modulus) % modulus
            need(not any((n - residue) % modulus == 0 for n in range(-S + 1, S)), name + ': no integer window representative')
            if name == 'den1753':
                need(min(map(abs, p['U'])) > 1, 'all absolute U exceed one')
        # A separate full height enumeration checks all modest strips.
        if name != 'W2337':
            p = profile(word)
            for forcing in sorted({1, d}):
                exists = any(forcing * numerator(p['c'], q) % p['D'] == 0
                             for q in legal_heights(p['alpha'], p['H'][:p['t']]))
                need(exists == (solve(word, forcing)['status'] == 'witness'), name + ': join versus exhaustive heights')
    big = data['sources']['W2337']['word']
    need(solve(big, 1, cap=1)['status'] == 'resource_cap', 'resource cap never reports empty')
    need(solve((2, 2), 1)['status'] == 'witness', 'single-coordinate join control')

    for name, cut, start in [('forcing47', 1, 260), ('forcing2617', 1, 13318), ('forcing5063', 0, 13298)]:
        row = data['sources'][name]
        w, d = tuple(row['word']), row['forcing']
        p = profile(w[cut:] + w[:cut])
        need(start in folds(d * p['S'][0], d * p['U'][0], p['H'][0]), 'specified translated fold')
        path = replay(p, start, d)
        need(path is not None and path[-1] == start, 'single fold followed by full transport')
        original = profile(w)
        opts = [folds(d * original['S'][i], d * original['U'][i], original['H'][i]) for i in range(original['t'])]
        fixed = []
        for R in opts[0]:
            trial = replay(original, R, d)
            if trial and trial[-1] == R and all(trial[i] in opts[i] for i in range(original['t'])):
                fixed.append(R)
        need(not fixed, 'phase-frozen fold failure')
    row = data['sources']['forcing103427']
    p, d = profile(row['word']), row['forcing']
    need(int(d * (p['S'][0] - p['U'][0]) / 2) + 2**4 * 3**5 - 2**10 * 3**5 == 811639, 'two-term repair from Q')
    need(replay(p, 811639, d) == (811639, 317293, 527653, 843193, 1316503, 1013234, 811639), 'two-term repair path')

    for name in ('forcing103427', 'L1077'):
        row = data['sources'][name]
        word, d = tuple(row['word']), row['forcing']
        for cut in range(len(word) // 2):
            p = profile(word[cut:] + word[:cut])
            S, U = int(d * p['S'][0]), int(d * p['U'][0])
            P, Q = (S + U) // 2, (S - U) // 2
            choices = folds(F(S), F(U), p['H'][0])
            for monomial in smooths(S):
                for R in (P + monomial, P - monomial, Q + monomial, Q - monomial):
                    if 0 < R < S and valuation2(R) <= p['H'][0]:
                        choices.add(R)
            if name == 'forcing103427':
                choices |= ternary_splits(S)
            for R in choices:
                path = replay(p, R, d)
                need(not path or path[-1] != R, name + ': smaller seed families miss')

    row = data['sources']['L1077']
    p, d = profile(row['word']), row['forcing']
    ternary_hits = 0
    for cut in range(p['t']):
        w = tuple(row['word'])
        rotated = profile(w[cut:] + w[:cut])
        for R in ternary_splits(int(d * p['S'][cut])):
            path = replay(rotated, R, d)
            ternary_hits += bool(path and path[-1] == R)
    need(ternary_hits == 18, 'L1077 exact ternary repair')


def local_checks():
    for P, Q, H, alpha, Hnext, R, outputs in [
        (105, 96, 5, 2, 4, 98, (79, 80, 74)),
        (89, 72, 3, 2, 3, 88, (67, 56, 68)),
    ]:
        need(P % 2 == 1 and valuation2(Q) == H and Q < R < P, 'unit local source and interior')
        actual = []
        for value in (P, Q, R):
            top = 3 * value + (value & -value)
            need(top % 2**alpha == 0, 'ordinary unit edge')
            image = top // 2**alpha
            need(valuation2(value) <= H and valuation2(image) <= Hnext, 'local strip valuations')
            need(value // (value & -value) > 1 and image // (image & -image) > 1, 'physical values exceed one')
            actual.append(image)
        need(tuple(actual) == outputs, 'exact local counterexample outputs')
        need(not min(actual[:2]) <= actual[2] <= max(actual[:2]), 'interval envelope fails')

    p = profile((1, 1, 2, 1, 4, 1))
    graph = {R: replay(p, R) for R in range(1, 17) if replay(p, R)}
    need(graph == {1: (1, 2, 2, 2), 11: (11, 17, 13, 10), 14: (14, 22, 17, 13)}, 'complete ordinary bracket graph')
    need(all(R != path[-1] for R, path in graph.items()), 'bracket has no fixed point')
    for H in range(1, 11):
        for u in range(1, 2**H, 2):
            if 3 * u + 1 < 2**H:
                need(all(3 * s + (s & -s) <= 2**H for s in range(1, u + 1)), 'crossing upper-envelope arithmetic')

    starts = [(347, [1, 2, 1, 1], [347, 521, 391, 587, 881]),
              (41, [2, 1, 1, 1], [41, 31, 47, 71, 107])]
    for start, word, expected in starts:
        values = [start]
        for exponent in word:
            need(valuation2(3 * values[-1] + 1) == exponent, 'L1078 physical exponent')
            values.append((3 * values[-1] + 1) // 2**exponent)
        need(values == expected, 'L1078 physical endpoints')
    need(347 + 8 * 41 == 9 * 75 and 881 + 8 * 107 == 9 * 193, 'L1078 integral averages')
    need(sorted(rho(v) for v in compositions(4, 5)) == [65, 73, 85, 103], 'complete L1078 numerator set')
    need(2**5 * 193 - 3**4 * 75 == 101, 'L1078 missing required numerator')
    for multiplier, forcing, start, expected in [(3, -1, 1, (1, 1)), (3, -1, 5, (2, 3)),
                                                (3, -1, 17, (7, 11)), (5, 1, 1, (2, 5)),
                                                (5, 1, 13, (3, 7)), (5, 1, 17, (3, 7))]:
        x, seen, word = start, set(), []
        while x not in seen:
            seen.add(x)
            value = multiplier * x + forcing
            exponent = valuation2(value)
            word.append(exponent)
            x = value // 2**exponent
        need(x == start and (len(word), sum(word)) == expected, 'exact sign or multiplier control')
        need(len(word) % 2 != 0 or sum(word) % 2 != 0, 'control lacks primitive even-even antecedent')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sys.set_int_max_str_digits(100000)
    data = json.loads((Path(__file__).resolve().parent / 'assets/controls.json').read_text())
    sparse_check(data)
    controls_check(data)
    local_checks()
    check_resets(need)
    check_boundaries(need)
    check_selection(data['sources'], need)
    check_corrections(need)
    check_leastness(need)
    check_sign_blocks(data['sources'], need)
    check_modular(need)
    check_two_loops(need)
    check_contracting_tails(need)
    check_short_returns(need)
    check_return_envelopes(need)
    check_recomputed_pole(need)
    check_continuation(need)
    check_twin_selection(need)
    check_ordered_resets(need)
    check_cuts(need)
    check_signed_bridges(need)
    check_phase_displacement(need)
    check_supplier_samples(need)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
