"""Exact phase, carry and finite-height evidence for the integer-source route.

Default: all positive native sources below 2^60, plus all no-000 sources
below 2^60 of lifetime at least 23 and the four stated excess-five sources
below 2^40. --quick omits the 2^60 censuses and checks full height through
2^40. Both modes reconstruct the 4374-macro source, twelve compressed
placements, every local CRT pair through precision four, every carry word
through column ten, the signed-Pascal counterexamples, and 224 cells of one
fixed positive periodic-prefix source. Integer and rational arithmetic only.
Also checks retained integer filters, source-root exceptions, quadratic delay,
complementary blocks and exact ranks. Requires tools.Checker/evidence_parser,
SymPy, stdlib and sibling util modules; no LP or lattice solver is used.
No files or network. One thread, comfortably below 4 GiB; full run is expected to take a few minutes. All failure checks survive Python -O. Finite censuses prove
neither a uniform logarithmic clock nor infinite-source exclusion.
"""

from fractions import Fraction as F

from util import (
    boundary_front,
    carries,
    complement_blocks,
    filter_checks,
    filter_repairs,
    paid_filters,
    phases,
    positive_rays,
    resonant_phases,
)

from tools import Checker, evidence_parser

need = carries.need


def phase_pairs():
    rows = phases.local_crt()
    need(
        [(r['full'], r['no000']) for r in rows]
        == [(4, 4), (16, 13), (64, 44), (256, 149)],
        'all local phase pairs',
    )
    for row in rows:
        for witness in row['witnesses']:
            word = witness['word']
            c, modulus = phases.cylinder(word)
            p = phases.offset(word)
            power9 = 9 ** len(word)
            x = p * pow(modulus, -1, power9) % power9
            need(x == (power9 * c + p) // modulus, 'exact growing-phase representative')


def avoiding_sources(full):
    small = phases.census(40, excess=5)
    expected = {
        208527960696: '0100100101110111101',
        234593955783: '100100101110111101',
        133372944327: '100111001110111100',
        2131747776: '0011001101111110',
    }
    need(
        {r['g']: r['word'] for r in small['rows']} == expected,
        'complete excess-five no-000 sources below 2^40',
    )
    if not full:
        return
    census = phases.census(60, minimum_depth=23)
    rows = census['rows']
    need(len(rows) == 2600, 'complete long no-000 source count')
    need(
        sum(r['word'].startswith('0') for r in rows) == 1209,
        'all leading-zero sources retained',
    )
    longest = [r for r in rows if r['length'] == max(x['length'] for x in rows)]
    need(
        [(r['g'], r['word']) for r in longest]
        == [(984228754703373248, '0011110100101010111111100111')],
        'exact maximal no-000 lifetime',
    )
    late = phases.late_phases(census)
    need(all(not r['missing'] for r in late.values()), 'all four late phase levels')
    need(
        [r['after_source_digits_excess5'] for r in late.values()] == [4, 13, 44, 141],
        'scope of the narrower excess-five phase sample',
    )


def signed_carries():
    rows = []
    for g in carries.SOURCES:
        values, word = carries.native(g)
        rows.append(dict(g=g, values=values, word=word, length=len(word)))
    repairs = carries.differences(rows)
    need(
        repairs[16]['g'] == 434769975929407
        and len(repairs[16]['trials']) == 165
        and repairs[16]['maximum_repaired_length'] == 4,
        'five-difference repair witness',
    )
    need(
        [(j, h, length) for j, b, h, length in repairs[0]['trials']]
        == [
            (1, 54346246991176, 1),
            (2, 115485774856249, 0),
            (3, 184267743704456, 1),
            (4, 261647458658689, 0),
            (5, 348699637982201, 0),
        ],
        'exact uncorrected differences',
    )
    traces = [carries.carry_trace(r['g']) for r in rows]
    carries.positive_net_trace(traces)
    for g, prefix in [(9664, '00100'), (5568, '00101')]:
        trace = carries.carry_trace(g)
        need(
            trace['word'].startswith(prefix) and trace['carries'][0][3] == 1,
            'positive high carry without 1010 or 000 in its determining prefix',
        )
    patterns = carries.carry_patterns()
    expected = [
        (0, 0),
        (0, 1),
        (2, 4),
        (9, 13),
        (15, 24),
        (21, 41),
        (47, 89),
        (119, 175),
        (198, 344),
        (433, 727),
    ]
    need(
        [(r['positive'], r['negative']) for r in patterns] == expected,
        'complete finite carry pattern counts',
    )
    need(all(r['positive_no000'] for r in patterns[2:]), 'positive no-000 high carries')
    tile = carries.periodic_tile()
    need(
        (tile['g'], tile['rectangle_cells'], len(tile['word']))
        == (365106739697070680154580416, 224, 33),
        'one fixed positive carry rectangle',
    )


def height_census(full):
    result = carries.full_census(60 if full else 40)
    need(
        result['worst_excess'] == 0 and result['worst_source'] == 7,
        'finite L(g)<=2*h_8(g) test, including all smaller heights',
    )
    if full:
        need(result['maximum_length'] == 29, 'full finite maximum')
        need(
            [count for t, count in result['counts'] if t >= 21]
            == [262087, 65457, 16333, 3987, 924, 211, 51, 12, 4, 1],
            'all late survivors, including zero',
        )
        need(
            {r['g']: r['word'] for r in result['deepest']}
            == {
                1065702573493969856: '00110000101101100001011100101',
                268425907211663480: '01010011000001000100011000011',
                780441697687759423: '11010101100011011010011000001',
            },
            'all deepest positive sources below 2^60',
        )


def controls():
    cycles = [
        (3, -1, [5, 7, 10]),
        (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
        (5, 1, [13, 33, 83, 208, 104, 52, 26]),
        (5, 1, [17, 43, 108, 54, 27, 68, 34]),
    ]
    for a, c, values in cycles:
        for x, y in zip(values, values[1:] + values[:1]):
            need(((a * x + c) // 2 if x % 2 else x // 2) == y, 'literal control cycle')
    for g in (0, 1):
        need((9 * g - g) // 8 == g, 'minus-three fixed native source')
    need(carries.ladder(0) == [0], 'zero first-difference boundary')


def finite_real_band():
    word = ''.join(str(i.bit_count() % 2) for i in range(512))
    source, modulus = phases.cylinder(word)
    source = source or modulus
    values = phases.replay(source, word)
    tails = [F(0)] * 513
    tails[-1] = F(1, 2)
    for n in range(511, -1, -1):
        tails[n] = (int(word[n]) + 8 * tails[n + 1]) / 9
    actual = (source + tails[0]) / 8
    maximum = F(0)
    for n, digit in enumerate(word):
        k = (values[n] + int(digit)) // 8
        error = actual - k
        need(error == (tails[n + 1] - int(digit)) / 9, 'one actual real progression')
        maximum = max(maximum, abs(error))
        actual *= F(9, 8)
    need(maximum < F(62470, 1000000), 'exact 512-digit finite-band bound')


def main():
    args = evidence_parser(__doc__).parse_args()
    full = not args.quick
    checker = Checker()
    clauses = [
        ('literal original-source resonance', resonant_phases.literal_phase),
        ('twelve compressed ordinary divisibility bills', resonant_phases.placements),
        ('joint and growing phase identities', phase_pairs),
        ('complete no-000 sources and late phases', lambda: avoiding_sources(full)),
        ('signed carries and exact failed repairs', signed_carries),
        ('512-digit actual real-band witness', finite_real_band),
        (
            f'all positive sources below 2^{60 if full else 40}',
            lambda: height_census(full),
        ),
        ('retained native controls', controls),
        ('formal bands and fixed-filter countertests', filter_checks.finite_checks),
        ('critical finite-row Pascal comparison', boundary_front.check),
        ('paid filters and exact source-root exceptions', paid_filters.check),
        ('retained nonnegative integer rays', positive_rays.check),
        ('short signed filters and exact quadratic delay', filter_repairs.check),
        ('changing filters, ranks and primitive sparse rays', complement_blocks.check),
    ]
    if full:
        clauses.append(('complete visible-carry census', filter_checks.census_check))
    for name, run in clauses:
        try:
            run()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
