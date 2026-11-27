"""Check joint defects, residue counts, cyclic phases and exact counterexamples.

The default checks every declared finite cell and witness. --quick omits
the 14736 word/forcing characterization tests and the source collection audit.
Neither mode asserts the open unit reversal exclusion.
"""

import json
from fractions import Fraction as Q
from math import ceil, gcd
from pathlib import Path

from tools import evidence_parser
from util.arithmetic import (
    CHECKER, check_filters, complete_cell, compositions, cyclic_data,
    require, residue, rho, small_word_cyclic_test, terminal_count, trace,
)
from util.finite_controls import check_collection


def literal_orbit(start, length, forcing=1, multiplier=3):
    """Independent forward valuation calculation, without a prescribed word."""
    values, word = [start], []
    for _ in range(length):
        value = multiplier * values[-1] + forcing
        require(value > 0, 'positive forward numerator')
        exponent = (value & -value).bit_length() - 1
        word.append(exponent)
        values.append(value >> exponent)
    return values, tuple(word)


def fixture(row):
    e, f = tuple(row['e']), tuple(row['f'])
    x, y, d = row['x'], row['y'], row['d']
    result = check_filters(e, f, x, y, d)
    xp, actual_e = literal_orbit(x, len(e), d)
    yp, actual_f = literal_orbit(y, len(f), d)
    require((actual_e, actual_f) == (e, f), 'independent exact valuations')
    require(xp == result['trace']['x_path'] and yp == result['trace']['y_path'],
            'independent positive ordinary paths')
    return result


def check_witnesses(inputs):
    unit = fixture(inputs['unit_pair'])
    z = unit['trace']
    require(z['S'] == [127, 193, 73, 111, 84, 127], 'inhabited unit sums')
    require(z['epsilon'] == [0, 66, -54, -16, -43, 0], 'epsilon changes sign')
    require(z['delta'][0] == 22 and not z['reverses'], 'unit pair is not closed')
    changed = fixture(inputs['nonclosed_187'])
    z = changed['trace']
    require(z['U'] == [12, 18, 27, -60], 'forcing-187 reversal')
    require(z['delta'] == [24, 582, -324, 60], 'changed delta signs')
    counted = terminal_count(tuple(z['e']), tuple(z['f']), 187)
    require([(v['r'], v['L'], v['n']) for v in counted['steps']]
            == [(5, 6, 5), (5, 18, 2), (41, 54, 1)], 'retained ternary counts')
    require(counted['reversal'] == (Q(14399, 16), Q(935)), 'strict endpoint interval')

    noadd = fixture(inputs['noaddition_reversal'])
    z = noadd['trace']
    require((z['S'][0], z['S'][-1], z['U'][0], z['U'][-1], z['delta'][0])
            == (6405, 6405, -55, 47, 2), 'no-addition counterexample')
    require(noadd['canonical_x'] and noadd['canonical_y']
            and noadd['noadd_e'] and noadd['noadd_f'], 'canonical halves have no additions')
    require(noadd['unit_ordinary_S'] and not z['closes'], 'ordinary unit S, no full source')
    e, f = tuple(z['e']), tuple(z['f'])
    unit_count, changed_count = terminal_count(e, f), terminal_count(e, f, 7)
    require((unit_count['S'], unit_count['count'], changed_count['count']) == (915, 0, 1),
            'same-word literal forcing phase distinction')
    require(unit_count['steps'][-1]['r'] == 221383367
            and changed_count['steps'][-1]['r'] == 1613, 'terminal residues')
    require(7 * 221383367 == 1613 + 6 * 258280326, 'forcing multiplication wraps')
    cyc = cyclic_data(e + f, 1)
    require(cyc['all_cuts_noadd'] and not cyc['full_source_ordinary'], 'unit cyclic scope')
    require((min(cyc['cyclic_carries']), max(cyc['cyclic_carries'])) == (-2, 4),
            'no-addition does not give a cyclic carry sign')
    require(cyc['weighted_carry'] == 116889669282780
            and cyc['half_phase']['phase'] == -23020812, 'cyclic weighted identity witness')
    require(cyc['formal_source'] == Q(119528310691, 263357891), 'full M remains nonordinary')
    require(not cyclic_data(e + f, 7)['all_cuts_noadd'], 'all-cut repair excludes this witness')

    wedge = fixture(inputs['negative_unit_defect'])
    z = wedge['trace']
    require((z['S'][0], z['S'][-1], z['epsilon'][0], z['U'][0], z['U'][-1])
            == (4671, 4737, -66, 23, -121), 'negative unit wedge counterexample')
    require(wedge['canonical_x'] and wedge['canonical_y'] and not wedge['ordinary_S'],
            'canonical unit witness lacks periodic sum integrality')
    require(wedge['D'] == 1738366812781 and wedge['F'] == 12764248498225875,
            'exact defect quantization obstruction')
    extra = fixture(inputs['delta_sign_unit'])
    z = extra['trace']
    require(z['epsilon'][0] == 0 and min(z['delta']) < 0 < max(z['delta']),
            'ordinary sum-closed unit delta is not sign-invariant')


def check_terminal_cells(inputs):
    for t, a, d, expected_words, expected_reversals, expected_closed in inputs['terminal_cells']:
        words = reversals = closed = 0
        for h in range(a - t + 1):
            q = 1 << h
            for e in compositions(a + h, t):
                for f in compositions(a - h, t):
                    if h == 0 and e < f:
                        continue
                    z = terminal_count(e, f, d)
                    if not z['ordinary_S']:
                        continue
                    words += 1
                    reversals += z['count']
                    closed += sum(p['delta'] == 0 for p in z['pairs'])
                    # Count by initial integers and literal forward itineraries.
                    direct = []
                    for x in range(1, z['S'], 2):
                        if (z['S'] - x) % q:
                            continue
                        y = (z['S'] - x) // q
                        if y % 2 == 0:
                            continue
                        xp, ew = literal_orbit(x, t, d)
                        if ew != e:
                            continue
                        yp, fw = literal_orbit(y, t, d)
                        if fw != f:
                            continue
                        X, Y = xp[-1], yp[-1]
                        require(q * X + Y == z['S'], 'direct complementary sum closure')
                        if (x - q * y) * (q * X - Y) < 0:
                            direct.append((x, y, X, Y))
                    expected = [(p['x'], p['y'], p['X'], p['Y']) for p in z['pairs']]
                    require(sorted(direct) == sorted(expected), 'independent terminal count')
                    A, D, M = 3**t, 2**a - 3**t, 2**a + 3**t
                    require(z['count'] <= ceil(Q(d, 4*A) * (Q(3, 2)**t - 1)),
                            'quantitative last-atom bound')
                    for old, new in zip(z['steps'], z['steps'][1:]):
                        require(new['n'] <= ceil(Q(old['n'], 3)), 'one ternary subprogression')
                    for p in z['pairs']:
                        delta, G = p['delta'], z['G']
                        require(delta % 2 == 0, 'even closing defect')
                        require((M*(2*p['x']-z['S']) + d*G) == -(1 << (a+h+1))*delta,
                                'exact closing-defect identity')
                        require((delta - d*G*pow((1 << (h+1))*A, -1, M)) % M == 0,
                                'correct modular sign')
                        if abs(d*G) <= (1 << (h+2))*A:
                            require(delta == 0 and p['Y'] == p['x'], 'collapsed window closes source')
        require((words, reversals, closed) == (expected_words, expected_reversals, expected_closed),
                'complete oriented terminal-cell coverage')
        print(f'terminal cell {(t, a, d)}: {(words, reversals, closed)}')


def check_full_cells(inputs):
    for t, a, d, full, fixed, noadd, weight in inputs['cells']:
        row = complete_cell(t, a, d)
        require([row[k] for k in ['full_words', 'fixed_words', 'all_cuts_noadd', 'wrap_sum_total']]
                == [full, fixed, noadd, weight], 'complete weighted full-cell coverage')
        D, M = 2**a - 3**t, 2**a + 3**t
        require(gcd(D, M) == 1, 'coprime half conductors')
        for sample in row['samples']:
            x = sample['formal_source']
            require(x.denominator == 1 and gcd(x.numerator, d) == 1, 'forcing-coprime source')
            require(d == gcd(d, D)*gcd(d, M), 'forcing conductor reduction')
            require(all(k == 0 for k in sample['cyclic_carries']), 'canonical changed source carries vanish')
            for v in compositions(a, t):
                num = rho(v)
                dD, dM = gcd(d, D), gcd(d, M)
                require((d*num % D == 0) == (dD*num % D == 0), 'same-word half target equivalence')
                if d*num % D == 0:
                    require(d*num//D == dM*(dD*num//D), 'target values scale')
        print(f'full weighted cell {(t, a, d)}: {(full, fixed, noadd, weight)}')


def check_variable_and_native(inputs):
    row = inputs['variable_sum']
    S, alpha, H = row['values'], row['alpha'], row['height']
    require(len(set(S[:-1])) == 6 and S[0] == S[-1], 'six distinct cyclic sum values')
    require(all(3*S[i]+1+(1 << H[i]) == (1 << alpha[i])*S[i+1] for i in range(6)),
            'variable-forcing equations')
    require(all(alpha[i] + H[(i+1) % 6] - H[i] >= 1 for i in range(6)),
            'legal complementary exponent profile')
    require((S[0] - 2*S[3], 2*S[3] - S[6]) == (7, -7), 'variable half reversal')
    for m, d, word, x in inputs['native_cycles']:
        values, actual = literal_orbit(x, len(word), d, m)
        require(actual == tuple(word) and values[-1] == x
                and len(set(values[:-1])) == len(word), 'native primitive cycle')
        require(len(word) % 2 or sum(word) % 2, 'native primitive totals outside even-even domain')
        # Repeating as two halves tests the recurrence, not a new primitive source.
        trace(tuple(word), tuple(word), x, x, d, m)
        require(not any(s['wrap'] for s in residue(tuple(word), d, m)[3]),
                'native controls also have no prefix addition')
    values, word = literal_orbit(1, 6, 1, 5)
    require(word == (1, 4)*3 and sum(word) > (5**6).bit_length() and values[-1] == 1,
            'minimum-total-only enumeration omits valid return cells')


def main():
    args = evidence_parser(__doc__).parse_args()
    inputs = json.loads((Path(__file__).parent / 'assets' / 'witnesses.json').read_text())
    check_witnesses(inputs)
    check_terminal_cells(inputs)
    check_full_cells(inputs)
    check_variable_and_native(inputs)
    if not args.quick:
        require(small_word_cyclic_test() == 14736, 'all-cut characterization coverage')
        controls = json.loads((Path(__file__).parent / 'assets' / 'controls.json').read_text())
        print(f'retained control collection: {check_collection(controls)}')
    print('Exact witnesses and finite counts only; the unit source-to-target implication remains open.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
