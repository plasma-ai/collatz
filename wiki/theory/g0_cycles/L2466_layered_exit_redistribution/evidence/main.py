"""Complete finite checks for L2466; --quick has the same declared scope.

Rebuild the donor and bit-selector failures, the complete height-two repairs,
the local-run failure and cross-run repair, and every native redistribution.
No cached output or exploratory source search is a premise.
"""
from pathlib import Path
from math import gcd
import json
import sys
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from checking import CHECK, need
import donor_width as donor
import exit_split as bits
import layered_split as layers
import layer_controls as controls


def main():
    evidence_parser(__doc__).parse_args()
    reports = []
    expected = (
        (layers.WORD, 35893, 5005, 32768, 1794963, 60, 59),
        (layers.HIGH_WORD, 39409, 19448, 131072, 12489900, 293, 280),
    )
    for word, g_expected, donor_count, bit_count, coverage, admitted, lower in expected:
        w, ns, delta, groups = bits.setup(word)
        need(len({w[i:] + w[:i] for i in range(len(w))}) == len(w), 'primitive source')
        g = gcd(ns[0], delta)
        need(g == g_expected and 1 < g < delta, 'full proper source gcd')
        if word == layers.WORD:
            need((delta, ns[0]) == (252223018333, 3831574411951), 'exact low witness')
        if word == layers.HIGH_WORD:
            need((delta, ns[0]) == (1738366812781, 294134303872339), 'exact high witness')
            need(169 * delta < min(ns) < 170 * delta, 'high minimum interval')
            need(1291 * delta < max(ns) < 1292 * delta, 'high maximum interval')
            need(max(ns) < len(w)**3 * delta, 'polynomial maximum')
            run_lengths = {1: [], 2: []}
            for i, e in enumerate(w):
                if w[i - 1] == e:
                    continue
                length = 1
                while w[(i + length) % len(w)] == e:
                    length += 1
                run_lengths[e].append(length)
                if e == 1:
                    need(ns[i] + delta >= 2**(length + 1) * delta, 'one-run pin magnitude')
                else:
                    need(ns[i] - delta >= 2**(2 * length + 1) * delta, 'two-run pin magnitude')
            need((max(run_lengths[1]), max(run_lengths[2])) == (5, 3), 'longest runs')
        full = donor.full_join(w, g)
        need((full['covered'], full['admitted']) == (donor_count, 1), 'full-donor failure')
        bit = bits.solve(w)
        need((bit['total_masks'], bit['admitted']) == (bit_count, 2), 'bit-selector failure')
        layered = layers.solve_layers(w)
        need((layered['covered'], layered['admitted'], layered['minimum_decreases']) ==
             (coverage, admitted, lower), 'complete height-two repair')
        reports.append(dict(donor=full, bits=bit, layers=layered))
        print(f'K={len(w)}: donor and bit failures; {admitted} height-two repairs')

    w = donor.source()
    ns = donor.phase_nums(w)
    delta = 2**sum(w) - 3**len(w)
    g = gcd(ns[0], delta)
    need((len(w), sum(w), g) == (58, 92, 2435041), 'long source reconstruction')
    local = donor.local_run(w, g)
    need((local['total'], local['admitted']) == (131072, 1), 'local-run selector fails')
    need(sorted(local['run_lengths']) == [2] * 13 + [4] * 2, 'complete local-run lengths')
    full = donor.full_join(w, g)
    need((full['covered'], full['admitted']) == (1855967520, 766), 'complete large donor join')
    need(full['width_hist'] == {0: 1, 1: 3, 2: 105, 3: 278, 4: 248, 5: 109, 6: 18, 7: 4},
         'exact cumulative-width distribution')
    bit = bits.solve(w)
    need((bit['admitted'], bit['smaller_targets']) == (7154, 3576), 'large bit-selector repair')
    print('K=58: local failure, complete donor join, and complementary bit repairs')

    small = bits.solve((1, 1, 2, 2, 2, 2))
    need(small['proper'] > 0, 'small donor failure has bit repair')
    trap = bits.solve((1,) * 23 + (2, 21))
    need((trap['K'], trap['A'], trap['g'], trap['proper']) == (25, 46, 23, 0),
         'nonbinary formal rank trap remains')
    native_bits = bits.controls()
    native = [controls.full_control(*row) for row in (
        (3, -1, (1, 2), 5), (3, -1, (1, 1, 1, 2, 1, 1, 4), 17),
        (5, 1, (1, 3, 3), 17), (5, 1, (1, 1, 5), 13),
    )]
    need([len(row['admitted']) for row in native] == [1, 1, 3, 1], 'complete native controls')
    need({tuple(row['word']) for row in native[2]['admitted']} ==
         {(1, 3, 3), (1, 1, 5), (1, 5, 1)}, 'exact five-map redistribution words')
    need(any(row['minimum'] == 13 and row['exits'] == 1 for row in native[2]['admitted']),
         'five-map descent preserves the native 13 cycle')

    w, ns, delta, groups = bits.setup(layers.HIGH_WORD)
    prefix = 0
    terms = []
    for i, e in enumerate(w):
        terms.append(3**(len(w) - 1 - i) * 2**prefix)
        prefix += e
    one = sum(t for t, e in zip(terms, w) if e == 1)
    two = sum(t for t, e in zip(terms, w) if e == 2)
    need((2 * one, 2 * two) == (ns[0] - delta, ns[0] + delta), 'affine subset identities')
    labels = tuple(e - 1 for e in w)
    target = tuple(e + labels[(i + 1) % len(w)] - labels[i] for i, e in enumerate(w))
    bad = tuple(e - labels[(i + 1) % len(w)] + labels[i] for i, e in enumerate(w))
    need(target == w[1:] + w[:1] and 0 in bad, 'affine trials give rotation and zero row')

    witness = min((r for r in reports[1]['layers']['matches'] if r['minimum_decreases']),
                  key=lambda r: (r['loss'], r['minimum_numerator'], r['word']))
    target = tuple(witness['word'])
    nt, dt = bits.nums(target)
    need(target == (1, 1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 2, 2, 2, 1, 2, 3,
                    1, 2, 2, 1, 1, 2, 2, 1, 1, 2, 4, 2), 'displayed compact target word')
    need(tuple(witness['group_labels']) == (2, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 2),
         'displayed compact labels')
    need((nt[0], min(nt), gcd(nt[0], dt), sum(e > 1 for e in target)) ==
         (149490625159699, 149490625159699, 39409, 14), 'displayed compact repair')
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'checks.json').write_text(json.dumps(dict(
        failures_and_repairs=reports, local=local, full_donor=full, bits=bit,
        native=native, native_bits=native_bits, small=small, trap=trap,
        compact_repair=witness), indent=2) + '\n')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
