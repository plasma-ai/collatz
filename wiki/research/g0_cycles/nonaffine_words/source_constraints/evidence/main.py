"""Exact source constraints, native failures and conditional nonlinear bridges.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_constraints/evidence/main.py

Full and --quick have identical coverage. Standard-library integers/Fractions
and tools.Checker; typically under two minutes. Reads only the exact words in
assets/ and the retained state-rewrite constructors. Recomputes 91 finite
balanced sources, all 149607 possible minima of forcing-251 cycles of period
below 50, the ordinary floor through 330750, three complete native smaller-
period certificates, the bounded prime-power certificate, thirteen supplied
half sources, every stated finite seed/transfer test, and fourteen literal
nonlinear bridges. Discovery censuses are not replayed or asserted complete.
Infinite conclusions use the linked proofs; the two ordinary exclusions
explicitly consume the held logarithmic estimate. No independent review,
global ordinary selector, or proof of L526 is claimed. Checks survive -O.
"""

import json
import sys
from fractions import Fraction as Q
from math import gcd, isqrt, prod
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[5]))
sys.path.insert(0, str(HERE / 'util'))

import carry_surgery
import centred
import certificates
import flexible_halves
import gap_chain
import local_barrier
import period_budget
import power_bridge
import smooth_gaps
import structured
import two_sided


def need(condition, message):
    if not condition:
        raise ValueError(message)


def asset(name):
    return json.loads((HERE / 'assets' / name).read_text())


def native_cycle(word):
    need(bool(word) and all(type(e) is int and e >= 1 for e in word), 'positive exponent input')
    c, det = carry_surgery.carry(word)
    need(det > 0, 'positive unit cycle determinant')
    q = det // gcd(det, c)
    result = carry_surgery.cycle(word, 3, q)
    need(result is not None, 'complete native admission')
    xs, primitive = result
    need(min(xs) > 0 and all(x % 2 == 1 for x in xs), 'every native phase positive odd')
    need(gcd(xs[0], q) == 1, 'full denominator, including prime powers')
    for i, exponent in enumerate(primitive):
        need(3*xs[i] + q == xs[(i+1) % len(xs)] * 2**exponent, 'literal native edge')
    return xs, primitive, q


def half_source(word, q):
    xs, primitive, actual_q = native_cycle(word)
    K, A = len(word), sum(word)
    need(len(primitive) == K and actual_q == q, 'original primitive native half source')
    need(K % 2 == A % 2 == 0 and min(xs) >= 3*q, 'half counts and size')
    t, R = K//2, A//2
    cut = next(i for i in range(K) if sum((word+word)[i:i+t]) == R)
    rotated = word[cut:] + word[:cut]
    cu, D = carry_surgery.carry(rotated[:t])
    cv, _ = carry_surgery.carry(rotated[t:])
    E = 2**R + 3**t
    need((cu-cv) % E == 0 and D // gcd(D, cu+cv) == q, 'full half-factor cancellation')
    return xs


def half_period_failure():
    witness = asset('half251.json')
    xs = half_source(witness['source'], 251)
    need((len(xs), min(xs), max(xs)) == (50, 1445, 319051), 'forcing-251 source')
    ys, f, q = native_cycle(witness['target'])
    need((q, len(f), sum(f), min(ys), max(ys)) == (251, 40, 74, 91, 15787), 'only smaller target witness')
    record = period_budget.main()
    result = record['exclusion']
    need((result['minimum_bound'], result['odd_starts']) == (299214, 149607), 'complete minimum range')
    need(result['full_replay_return_phases'] == {1: 1, 40: 40}, 'complete literal replay')
    need(len(result['cycles']) == 1, 'unique nonconstant smaller necklace')
    need(carry_surgery.canon(result['cycles'][0]['word']) == carry_surgery.canon(f), 'target necklace identity')
    need(74 > 80-(50-40) and 74-40 > 80-50, 'deletion and excess-clock obstructions')


def flexible_half_controls():
    rows = asset('half_sources.json')
    need(len(rows) == 13 and len({(r['q'], tuple(r['word'])) for r in rows}) == 13, 'thirteen distinct witnesses')
    failures = []
    for r in rows:
        q, word = r['q'], r['word']
        half_source(word, q)
        need(bool(r['shorter']), 'explicit smaller target supplied')
        for f in r['shorter']:
            ys, primitive, target_q = native_cycle(f)
            need(1 < len(primitive) < len(word) and q % target_q == 0, 'positive nonconstant native period drop')
        targets = flexible_halves.cuts(word, q)
        if not targets:
            failures.append(q)
    need(sorted(failures) == [233, 251, 499, 499, 499], 'complete proper-cut failures on the finite witnesses')
    row = next(r for r in rows if r['q'] == 233)
    need(len(row['word']) == 16 and sum(row['word']) == 26, 'forcing-233 source counts')
    xs, _, _ = native_cycle(row['word'])
    need(min(xs) == 727, 'forcing-233 source minimum')
    ys, f, q = native_cycle([1, 2, 1, 2, 1, 2, 2, 2])
    need((q, len(f), sum(f), max(ys)) == (233, 8, 13, 4201), 'noncut repair witness')


def ordinary_local_inputs():
    r = local_barrier.main()
    small = r['ordinary_small_period']
    need((small['K_max'], small['minimum_bound'], small['worst_cell']) == (1023, 330750, [971, 1539]), 'finite prefix of the ordinary exclusion')
    n = r['native125']
    need((n['single_transfers']['tested'], n['arbitrary_transfer']['tested']) == (1825, 3212), 'native transfer domain')
    need(n['two_intervals']['matched_pairs'] == 0 and n['two_intervals']['intervals'] == 1825, 'complete stated two-interval class')
    need(len(n['same_count_cycles']) == 1, 'complete forcing-125 same-count cell')


def balanced_family_inputs():
    r = structured.main()
    need(r['finite_count'] == 91 and r['K0'] == 4096, 'finite/infinite family cutoff')


def spacing_witnesses():
    r = asset('spacing_words.json')
    xs, w, q = native_cycle(r['crt'])
    need(q == 1631 and Q(max(xs)-min(xs), q) == Q(66282, 1631), 'CRT witness diameter')
    a = two_sided.tests(tuple(w))
    need(a['forward_ok'] and a['backward_ok'] and a['odd_spacing_ok'] and not a['combined_ok'], 'strict CRT gain')
    need((a['forward_modulus'], a['backward_modulus'], a['combined_modulus']) == (16, 27, 54), 'separate and combined moduli')
    need(len(r['escapes']) == 3, 'three full-spacing escapes')
    for word, counts in zip(r['escapes'], ((41, 65), (94, 149), (306, 485))):
        xs, w, q = native_cycle(word)
        need((len(w), sum(w)) == counts and gcd(*counts) == 1 and q > 1, 'primitive coprime rational escape')
        need(set(w) <= {1, 2, 3}, 'escape alphabet')
        test = two_sided.tests(tuple(w))
        need(test['full_2_3_gap_ok'] and test['odd_spacing_ok'], 'all exact pairwise spacing inequalities')


def native_period_certificates():
    rows = asset('native_words.json')
    need([r['K'] for r in rows] == [41, 94, 306], 'complete specified witness set')
    for rec, bound, count in zip(rows, (387, 1193, 27114), (28166, 513057, 20411383)):
        word = list(map(int, rec['word']))
        xs, primitive, q = native_cycle(word)
        K, A = len(primitive), sum(primitive)
        need((K, A) == (rec['K'], rec['A']) and q == int(rec['q']), 'native witness counts and complete conductor')
        need(Q(min(xs), q) == Q(rec['minimum']) and Q(max(xs), q) == Q(rec['maximum']), 'exact witness extrema')
        need(gcd(K, A) == 1 and set(word) <= {1, 2, 3}, 'coprime-count witness alphabet')
        B, _ = certificates.bound(K)
        need(B == bound, 'ordinary minimum budget')
        need(certificates.no_short_shared_factor(q, K) == count, 'every possible shorter determinant is coprime')


def prime_power_scope():
    p, order, ell = 44835377399, 22417688699, 19137051330
    factors = {7: 3, 953: 1, 68581: 1}
    need(all(p % d for d in range(2, isqrt(p)+1)), 'trial-division primality')
    need(prod(r**a for r, a in factors.items()) == order, 'exact order factorization')
    need(all(all(r % d for d in range(2, isqrt(r)+1)) for r in factors), 'order factors prime')
    need(pow(2, order, p) == 1 and all(pow(2, order//r, p) != 1 for r in factors), 'exact multiplicative order')
    need(pow(2, ell, p) == 3 and 0 <= ell < order, 'discrete logarithm witness')
    residues = [(k, k*ell % order) for k in range(1, 41)]
    need(min(a//(36*k) for k, a in residues) == 446709, 'bounded-power limit')
    need(p+3 < 2**36 and all(36*446709*k <= a for k, a in residues), 'all shorter clock residues excluded')
    need(min(residues, key=lambda z: Q(z[1], 36*z[0])) == (34, 546772949), 'limiting residue')
    need(residues[1] == (2, 15856413961) and pow(2, residues[1][1], p) == pow(3, 2, p), 'all-clock extension counterexample')
    need(certificates.bound(41)[0] == 387, 'ordinary denominator-one fallback')


def literal_seed_repairs():
    r = centred.main()
    expected = {'prime': (72, 32), 'terminal': (73, 0), 'native5': (11, 0)}
    for name, (total, down) in expected.items():
        rows = r['moves'][name]
        need(len(rows) == total and all('target_period' in a for a in rows), 'every offset seed closes')
        need(sum(a['rank_down'] for a in rows) == down, 'offset rank classification')
    gaps = smooth_gaps.main()
    for name, total, down in (('prime', 105, 69), ('terminal', 105, 1), ('alpha', 45, 0), ('native5', 3, 0)):
        rows = gaps[name]
        need(len(rows) == total and all('period' in a for a in rows), 'every gap seed closes')
        need(sum(a['rank_down'] for a in rows) == down, 'gap rank classification')
    chain, lower = gap_chain.main()
    need(len(chain) == 2 and [len(r['accepted']) for r in chain] == [1, 0], 'complete gap repair and terminal')
    move = chain[0]['accepted'][0]
    need((move['i'], move['j'], move['v2'], move['v3'], move['transient']) == (8, 0, 1, 0, 817), 'literal long-return witness')
    need(move['seed'] == '34788641/2428309' and lower['maximum'] == '110335157/2428309', 'seed and missed lower target')
    surgery = carry_surgery.main()
    chain = surgery['chain']
    need([r['maximum'] for r in chain] == [192151025, 130479893, 115324085, 109352117, 104043701], 'complete transfer chain')
    need([len(r['word']) for r in chain] == [15, 15, 15, 15, 5], 'actual periods, including final primitive reduction')
    need(native_cycle(list(chain[-1]['word']))[2] == 13, 'full prime-186793 cancellation')


def nonlinear_bridges():
    r = power_bridge.main()
    need(len(r) == 14, 'fourteen supplied cycle pairs')
    for name in ('prime', 'gap_terminal', 'native125', 'native251'):
        need(r[name]['positive_nonconstant_rank_down'], 'principal complete-orbit rank guard')
    for name in ('ordinary_fixed', 'minus5_to_fixed', 'negative17_to5', 'negative5_to_fixed', 'negative_fixed', 'forcing5_constant'):
        need(not r[name]['positive_nonconstant_rank_down'], 'positivity/nonconstancy controls')
    need(r['prime']['gamma'] == '1/3' and r['native251']['gamma'] == 'irrational', 'different return densities handled')
    need(r['five13_to17']['positive_nonconstant_rank_down'] and r['five17_to1']['positive_nonconstant_rank_down'], 'multiplier-five cycles remain admitted')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for test in (half_period_failure, flexible_half_controls, ordinary_local_inputs,
                 balanced_family_inputs, spacing_witnesses, native_period_certificates,
                 prime_power_scope, literal_seed_repairs, nonlinear_bridges):
        try:
            test()
        except (ArithmeticError, ValueError, KeyError, StopIteration, TypeError) as error:
            checker.check(test.__name__, False, str(error))
        else:
            checker.check(test.__name__, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
