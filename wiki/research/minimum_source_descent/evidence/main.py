"""Exact author checks for L12172--L12174 and the descent diagnostics.

From the repository root:
uv run --no-sync python wiki/research/minimum_source_descent/evidence/main.py

Integer/Fraction arithmetic; NumPy int64 only for the explicitly bounded
chain census. No network, Lean, scratch files or cached success are read.
The proof reductions live on the claim pages. This finite check does not
prove E_min9, H1 DOMAIN, or occurrence at an unchanged infinite source.
--quick omits Q=6, the second switching depth, the chain census and
the finite incidence diagnostics. Full mode checks all retained counts.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import random
import time

from tools import Checker, evidence_parser
from util.words import A, B, D1, carries, follow, info, source
from util.inverse import inverse, native_source
from util.normal_form import families, mask
from util import chains, switching, diagnostics, paid_reservoirs


def need(ok, message):
    if not ok:
        raise ValueError(message)


def words(length):
    return ['0' + format(i, f'0{length - 1}b')
            for i in range(2 ** (length - 1))] if length > 1 else ['0']


def groups_for(length):
    groups = defaultdict(dict)
    for word in words(length):
        groups[D1(word)][word.count('1')] = word
    return groups


def potential(k):
    if k == 7:
        return 50
    odd, two = k, 1
    while odd % 2 == 0:
        odd //= 2
        two *= 2
    return 8 * two ** 2 if odd == 3 else k ** 2


def zero_surplus():
    for k in range(2, 100001):
        v = potential(k)
        need(4 <= v <= 2 * k * k, ('potential bounds', k))
        nxt = (3 * k - 1) // 2 if k % 2 else k // 2
        need(potential(nxt) >= 2 * v if k % 2 else
             4 * potential(nxt) >= v, ('native potential step', k))
    need(potential(1) < 2 * potential(1), 'excluded odd fixed point')
    small = 0
    for length in range(1, 7):
        groups = groups_for(length)
        for tail in words(length):
            d = 3 * tail.count('0')
            actual = not inverse('1' * d + tail, 0, 0).get('no_hit')
            predicted = max(groups[D1(tail)]) > tail.count('1')
            need(actual == predicted, ('zero-surplus inverse comparison', tail))
            small += 1
    histogram = Counter()
    groups = groups_for(14)
    for tail in words(14):
        odd = tail.count('1')
        j = max(groups[D1(tail)])
        if j <= odd:
            continue
        saving = j - odd
        witness = groups[D1(tail)][j]
        incoming = '1' * 42 + tail
        head = '1' * (42 - saving) + witness
        n = source(incoming) + 3 * 2 ** len(incoming)
        b = F(n + 1, 2 ** saving) - 1
        need(b.denominator == 1 and 0 < b < n, ('positive dyadic head', tail))
        need(follow(int(b), head) == follow(n, incoming), ('literal head', tail))
        ni, oi, _ = info(incoming)
        nh, oh, _ = info(head)
        need(F(3 ** oi, 2 ** ni) * F(2 ** nh, 3 ** oh) == F(1, 2 ** saving),
             ('complete head price', tail))
        histogram[saving] += 1
    need(small == 63, 'all short tails compared')
    need(histogram == {1: 3765, 2: 328, 3: 328, 4: 3, 5: 3},
         ('length-14 head histogram', histogram))
    return dict(certified=sum(histogram.values()), total=8192,
                saving_histogram=dict(histogram), small_inverse_words=small)


def bounded_surplus(Q):
    ff = {(q, delta): families(q, delta)
          for q in range(1, Q + 1) for delta in range(Q + 1)}
    baseline = mask([f for (q, delta), rows in ff.items() if delta == 0
                     for f in rows], Q)
    groups = groups_for(14)
    histogram = Counter()
    literal = 0
    for tail in words(14):
        odd = tail.count('1')
        group = groups[D1(tail)]
        if max(group) > odd:
            continue
        fam = [dict(f, U=word) for j, word in group.items()
               for q in range(1, Q + 1) for f in ff.get((q, odd - j), [])]
        covered = mask(fam, Q)
        histogram[len(covered)] += 1
        d = 3 * tail.count('0') + 2 * Q
        incoming = '1' * d + tail
        for residue in sorted(covered - baseline):
            f = next(f for f in fam if residue % 3 ** f['q'] == f['residue'])
            k = d + odd + f['q'] - f['U'].count('1') - f['h']
            need(k >= 0, 'nonnegative reservoir length')
            head = f['V'] + '1' * k + f['U']
            n = native_source(incoming, residue, Q)
            b = F(f['p']) * (n + 1) + F(f['b0'])
            need(b.denominator == 1 and 0 < b < n, ('native donor', tail, residue))
            need(follow(int(b), head) == follow(n, incoming),
                 ('surplus literal path', tail, residue))
            ni, oi, _ = info(incoming)
            nh, oh, _ = info(head)
            need(oh == oi + f['q'] and
                 F(3 ** oi, 2 ** ni) * F(2 ** nh, 3 ** oh) == F(f['p']),
                 ('surplus full price', tail, residue))
            literal += 1
    small = []
    for length in range(1, 6):
        groups = groups_for(length)
        cells = 0
        for tail in words(length):
            odd = tail.count('1')
            group = groups[D1(tail)]
            if max(group) > odd:
                continue
            fam = [f for j in group for q in range(1, Q + 1)
                   for f in ff.get((q, odd - j), [])]
            predicted = mask(fam, Q)
            incoming = '1' * (3 * tail.count('0') + 2 * Q) + tail
            for residue in range(3 ** Q):
                actual = not inverse(incoming, residue, Q).get('no_hit')
                need(actual == (residue in predicted),
                     ('normal form versus complete inverse', Q, tail, residue))
                cells += 1
        small.append(cells)
    expected = {4: (37, {38: 3765}, 3765, 1296),
                6: (337, {349: 3437, 350: 328}, 45508, 11664)}[Q]
    need((len(baseline), dict(histogram), literal, sum(small)) == expected,
         ('bounded-surplus totals', Q, len(baseline), histogram, literal, small))
    # Named tail-dependent witness detects an incorrect residue or offset.
    if Q == 6:
        tail, out = '01010011001100', '01001100000001'
        need(D1(tail) == D1(out) and tail.count('1') - out.count('1') == 2,
             'tail-dependent equal deposit')
        fam = families(6, 2)
        need(any(f['V'] == '1111110' and f['residue'] == 637 and
                 f['p'] == '512/729' and f['b0'] == '-793/729' for f in fam),
             'named tail-dependent native family')
    return dict(Q=Q, baseline=len(baseline), coverage_histogram=dict(histogram),
                literal_added_cells=literal, small_inverse_cells=small)


def native_info(word, multiplier, additive):
    carry = odd = 0
    for i, bit in enumerate(word):
        if bit == '1':
            carry = multiplier * carry + additive * 2 ** i
            odd += 1
    return len(word), odd, carry


def explicit_heads():
    cases = [('1101', '1111011100', 4, 60, F(64, 81), F(-11, 27), 1275, 1007),
             ('111111101001100', '111111011011000101101', 4, 0,
              F(64, 81), F(-1), 1820799, 1438655)]
    for incoming, head, q, residue, p, c, n0, b0 in cases:
        need(native_source(incoming, residue, q) == n0, 'least CRT source')
        ni, oi, ci = info(incoming)
        nh, oh, ch = info(head)
        need(F(3 ** oi, 2 ** ni) * F(2 ** nh, 3 ** oh) == p and
             F(2 ** nh * ci - 2 ** ni * ch, 2 ** ni * 3 ** oh) == c,
             'exact affine head identity')
        need(p * n0 + c == b0, 'named least donor')
        for shift in (0, 1, 7):
            n = n0 + shift * 2 ** ni * 3 ** q
            b = p * n + c
            need(b.denominator == 1 and 0 < b < n and
                 follow(int(b), head) == follow(n, incoming), 'native full history')
    word = cases[1][0]
    need(all(3 ** word[:i].count('1') >= 2 ** i for i in range(1, len(word) + 1)),
         'counterexample has no prefix-clock dip')
    need(inverse(word, 0, 0).get('no_hit'), 'counterexample lacks zero-surplus head')
    # Paid ABA/B local head, retaining the complete current B block.
    need(info(A + B + A) == (9, 6, 1229), 'ABA complete carry')
    need(1229 * pow(512, -1, 243) % 243 == 94, 'ABA native residue')
    need(info('111101') == (6, 5, 227), 'short head complete carry')
    for k in range(5, 11):
        blocks = 'A' * (k - 3) + 'ABAB'
        word = ''.join(A if b == 'A' else B for b in blocks)
        n = source(word + '1')
        x = follow(n, word[:3 * k])
        b = F(80 * x + 13, 243)
        tau = F(5 * (x + 3), 4)
        need(b.denominator == tau.denominator == 1 and b > 0 and
             follow(int(b), '111101') == tau, 'paid ABA/B positive certificate')
        need((F(80, 243) * F(9, 8) ** k < 1) == (k <= 9), 'ABA/B anchor cutoff')
    cycles = {(3, 1): [[1, 2]],
              (3, -1): [[1], [5, 7, 10], [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]],
              (5, 1): [[1, 3, 8, 4, 2], [13, 33, 83, 208, 104, 52, 26],
                       [17, 43, 108, 54, 27, 68, 34]]}
    native = []
    for (a, c), cycle_list in cycles.items():
        ni, oi, ci = native_info(cases[0][0], a, c)
        nh, oh, ch = native_info(cases[0][1], a, c)
        p = F(a ** oi, 2 ** ni) * F(2 ** nh, a ** oh)
        offset = F(2 ** nh * ci - 2 ** ni * ch, 2 ** ni * a ** oh)
        admissions = 0
        for cyc in cycle_list:
            for i, x in enumerate(cyc):
                nxt = (a * x + c) // 2 if x % 2 else x // 2
                need(nxt == cyc[(i + 1) % len(cyc)], 'native cycle replay')
                y, bits = x, ''
                for _ in cases[0][0]:
                    bits += str(y % 2)
                    y = (a * y + c) // 2 if y % 2 else y // 2
                if bits == cases[0][0] and (p * x + offset).denominator == 1:
                    admissions += 1
        need(admissions == 0, 'early head absent on listed native cycles')
        native.append((a, c, ci, ch, str(p), str(offset)))
    need(native == [(3, 1, 23, 2363, '64/81', '-11/27'),
                    (3, -1, -23, -2363, '64/81', '11/27'),
                    (5, 1, 43, 26623, '64/625', '-23871/78125')], 'native constants')
    return dict(explicit_families=2, paid_ABA_B_anchors=6, native_constants=native)


def macro_switches(quick):
    table = [(F(1, 4), F(-15, 4), '110', '111001'),
             (F(3, 8), F(-41, 8), '101', '110011'),
             (F(11, 16), F(-57, 16), '101', '011110'),
             (F(9, 16), F(-115, 16), '011', '100111')]
    failed = []
    for p, q, wa, wab in table:
        for incoming, outgoing in [(A, wa), (A + B, wab)]:
            n, o, c = info(incoming)
            need(info(outgoing) == (n, o, p * c + (2 ** n - 3 ** o) * q),
                 'fixed affine macro table')
            for suffix in (A + A, A + B):
                x = source(incoming + suffix)
                y = p * x + q
                need(y.denominator == 1 and 0 < y < x and
                     follow(int(y), outgoing) == p * follow(x, incoming) + q,
                     'fixed affine native guard')
        n, o, c = info(A + B + B)
        forced = p * c + (2 ** n - 3 ** o) * q
        need(forced not in carries(n, o), 'fixed affine ABB obstruction')
        failed.append(int(forced))
    need(failed == [1153, 1621, 1706, 2323], 'named ABB carries')
    rng = random.Random(1)
    literal = 0
    contracting = []
    for p, states in switching.solve(['A', 'AB'], 1):
        if p is None or not 0 < p < 1:
            continue
        contracting.append(p)
        offsets = {macro: states[(macro,)].at(p) for macro in ('A', 'AB')}
        for _ in range(40):
            macros = [rng.choice(['A', 'AB']) for _ in range(12)] + ['A'] * 3
            bits = ''.join(switching.MAC[m] for m in macros)
            n = source(bits) + 2 ** len(bits) * rng.randrange(1, 50)
            x, y = n, p * n + offsets[macros[0]]
            need(y.denominator == 1 and 0 < y < n, 'lookahead initial native donor')
            for i in range(12):
                word = switching.MAC[macros[i]]
                N, O, C = info(word)
                xnext = follow(x, word)
                ynext = p * xnext + offsets[macros[i + 1]]
                need(ynext.denominator == 1, 'lookahead successor native donor')
                v, odds = int(y), 0
                for _ in range(N):
                    odds += v % 2
                    v = (3 * v + 1) // 2 if v % 2 else v // 2
                need(v == ynext and odds == O, 'literal lookahead macro transition')
                x, y = xnext, ynext
                literal += 1
    need(sorted(contracting) == sorted(map(F, ['1/4', '3/8', '27/64', '33/64',
                                             '9/16', '11/16', '99/128'])) and
         literal == 3360, 'contracting lookahead families and native transitions')
    result = {}
    for depth in ([1] if quick else [1, 2]):
        solved = switching.solve(['A', 'AB', 'ABB'], depth)
        need(len(solved) == {1: 27, 2: 33}[depth], 'full symbolic family count')
        need(all(p is not None and not 0 < p < 1 for p, _ in solved),
             'no contracting common-slope family at tested lookahead')
        result[depth] = len(solved)
    return result


def paid_reservoir_tests():
    cases = [('B' + 'A' * 5 + 'BBBBABBB', False, 3, '15/16'),
             ('B' + 'A' * 9 + 'BBBBABBB', False, 5, '5/64'),
             ('BB' + 'A' * 20, True, 15, '1/2')]
    result = []
    for core, gains, d, price in cases:
        cert = paid_reservoirs.scan(core, gains=gains)
        need(cert is not None and cert['D'] == d and cert['price'] == price,
             'paid reservoir control')
        paid_reservoirs.check(core, cert)
        result.append(dict(core=core, initial_A_run=d, price=price,
                           target=cert['label']))
    core = 'BBAABAAAAAAABAABABAABABAABABAA'
    cert = paid_reservoirs.scan(core, tail_ties=True)
    need(cert is not None and cert['label'] == 'G33/64@69' and
         cert['D'] == 17 and cert['price'] == '11/16' and cert['beta'] == '90112',
         'tail-tie gain witness')
    paid_reservoirs.check(core, cert)
    result.append(dict(core=core, initial_A_run=17, price='11/16',
                       target=cert['label'], tail_length=cert['e'], tail_odds=cert['j']))
    return result


def chain_test(quick):
    edge = chains.transitions([(5, 29)], '00001110')[(5, 29)]
    need(edge[1] == '0111110111000', 'permanent formal nonmerging class')
    if quick:
        return dict(permanent_state=[5, 29], census='omitted in quick mode')
    all_words, census = chains.census()
    need(census['nonnegative_exact'] == census['signed_exact'] == 5749 and
         census['fixed_class'] == 1636 and census['total'] == 8192 and not census['added'], 'signed first-exit census')
    initial = {(a, u): None for a in range(1, 11) for u in range(1, 2 ** a, 2)}
    counts = {k: [0, 0, 0] for k in (1, 2, 3, 4, 6, 8, 12)}
    rng, literal = random.Random(441), 0
    for _ in range(120):
        tape = [rng.choice(all_words) for _ in range(12)]
        layers, merged = [initial], False
        for k, tail in enumerate(tape, 1):
            layers.append(chains.transitions(layers[-1], tail))
            merged |= (0, 1) in layers[-1]
            if k in counts:
                counts[k][0] += bool(layers[-1])
                counts[k][1] += bool(layers[-1]) and merged
                counts[k][2] += bool(layers[-1]) and not merged
            if layers[-1] and literal < 8 and any(a < 0 for a, u in layers[-1]):
                final = next(st for st in layers[-1] if st[0] < 0)
                chains.verify(tape[:k], layers, final)
                literal += 1
            if not layers[-1]:
                break
    expected = {1: [73, 56, 17], 2: [62, 57, 5], 3: [58, 57, 1],
                4: [57, 57, 0], 6: [57, 57, 0], 8: [57, 57, 0], 12: [57, 57, 0]}
    need(counts == expected and literal == 4, ('nested chain counts', counts, literal))
    return dict(first_exit=census, nested_120=counts, signed_integer_checks=literal)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    report = {}
    jobs = [('zero_surplus', zero_surplus), ('native_heads', explicit_heads),
            ('bounded_surplus_Q4', lambda: bounded_surplus(4)),
            ('macro_switches', lambda: macro_switches(args.quick)),
            ('scaling_chains', lambda: chain_test(args.quick)),
            ('paid_reservoirs', paid_reservoir_tests)]
    if not args.quick:
        jobs.insert(3, ('bounded_surplus_Q6', lambda: bounded_surplus(6)))
        jobs.append(('finite_incidence_diagnostics', diagnostics.run))
    for name, run in jobs:
        start = time.monotonic()
        try:
            result = run()
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            report[name] = result
            checker.check(name, True)
        print(f'{name}: {time.monotonic() - start:.1f} seconds', flush=True)
    output = Path(__file__).parent / 'output'
    output.mkdir(exist_ok=True)
    (output / ('quick.json' if args.quick else 'full.json')).write_text(
        json.dumps(report, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
