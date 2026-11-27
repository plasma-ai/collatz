"""Exact finite checks for growing extensions and unrestricted return words.

Full and --quick run identical coverage, normally within two minutes and 4 GiB.
Uses Python integers/Fractions and the neighboring changing-head matching-cut
enumerator. No private paths, external data, convergence oracle or cached output.
The infinite statements rely on their written proofs; no H1 supplier is tested.
"""

import json
import sys
from fractions import Fraction as F
from itertools import product

from tools import evidence_parser
from util.common import CHECKER, entry_check, first_zero_cell, need, trace
from util.conductors import (
    congruence_family,
    controls,
    full_witness_and_cap,
    mixed_state,
)
from util.direct import control_complete, direct_head
from util.extensions import controls as extension_controls
from util.extensions import extension, fixed_source_tests, transport
from util.returns import (
    all_bank_test,
    first_drop,
    least_realizer,
    reduce_tree,
    reduce_two,
    source_word,
)


def extension_checks():
    count = 0
    for length in range(3, 12):
        for middle in product('01', repeat=length-2):
            p = '1'+''.join(middle)+'0'
            if '00' not in p and p.count('1') >= 2:
                transport(p)
                count += 1
    need(count == 142, 'all declared small transport prefixes')
    records = []
    for burst in (False, True):
        for count in range(1, 6):
            p = ''.join('1'*(j+(4 if burst else 3))+'0'+('10' if burst else '')
                        for j in range(count))
            result = extension(p, F=7)
            for e, f in ((3, 4), (4, 7), (9, 5)):
                j, b, _ = transport(p, e, f)
                need((j, b) == (result['j'], result['b']), 'tail-independent transport')
            records.append(result)
    print('GROWING_EXTENSIONS', json.dumps(records), flush=True)
    first_zero_cell()
    fixed_source_tests()
    extension_controls()


def return_checks():
    need(reduce_two(319) == (111, '11110110', F(256, 729)),
         'short mixed escape from the 159 bank')
    need(reduce_two(91)[0] == 91, 'two-block alphabet stalls')
    need(reduce_two(91, third=True) == (27, '11011111010', F(2048, 6561)),
         'excursion block repairs the two-block failure')
    need(reduce_two(167)[0] == 111, 'smallest immediate return is a dead branch')
    options, _ = first_drop(167, 8, paid=False, all_returns=True)
    need(any(z == 155 for z, _, _ in options), 'essential alternative first return')
    u, word, cost = reduce_tree(167, 8)
    need(u == 27 and trace(u, word)[-1] == 167, 'all branches repair greedy failure')
    u, word, cost = reduce_tree(319, 8)
    need(u == 27 and trace(u, word)[-1] == 319, 'unbounded total mixed stem')
    mixed_state()
    congruence_family()
    full_witness_and_cap()
    control_complete()
    controls()


def finite_original_checks():
    records = []
    expected = {(False, 1): 7, (False, 2): 27, (False, 3): 13039,
                (False, 4): 1952871, (True, 1): 7, (True, 2): 1351,
                (True, 3): 910663, (True, 4): 359523655}
    for burst in (False, True):
        for count in range(1, 5):
            w = ''.join('1'*(j+3)+'0'+('10' if burst else '') for j in range(count))
            n = least_realizer(w)
            result = all_bank_test(n, w, cap=8, reducer=lambda x: reduce_tree(x, 8))
            need(result['best'][0] == expected[burst, count], 'declared all-cut finite test')
            result.update(schedule='burst' if burst else 'ramp', windows=count)
            records.append(result)
            if count < 2:
                continue
            q = w.count('1')+24
            direct = direct_head(trace(n, w)[-1], n, q)
            if (burst, count) in ((False, 2), (False, 3)):
                need(direct['status'] == 'hit', 'direct finite positive control')
                full_price = F(direct['price'])*F(3**w.count('1'), 2**len(w))
                expected_hit = (91, 9, F(8, 9)) if count == 2 else (13039, 13, F(2, 3))
                need((direct['u'], direct['incoming_odds'], full_price) == expected_hit,
                     'complete original price of direct positive control')
                direct['full_price'] = str(full_price)
            else:
                need(direct['status'] == 'none_through_Q', 'full declared odd budget exhausted')
                expected_states = {(False, 4): 9477, (True, 2): 5514,
                                   (True, 3): 14515, (True, 4): 38081}
                need(direct['states'] == expected_states[burst, count],
                     'retained complete inverse state count')
            print('DIRECT_FINITE', json.dumps(dict(n=n, Q=q, **direct)), flush=True)
    print('ALL_CUT_FINITE', json.dumps(records), flush=True)
    w, _ = source_word(159, 12)
    result = all_bank_test(159, w, cap=8, reducer=lambda x: reduce_tree(x, 8))
    need(result['best'][0] == 27, 'actual 159 original recovered by mixed all-cut search')


def main():
    evidence_parser(__doc__).parse_args()
    entry_check()
    extension_checks()
    return_checks()
    finite_original_checks()
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
