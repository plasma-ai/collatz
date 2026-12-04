"""Reconstruct full-source quotient, divisor and projection evidence.

Run from the repository root:
  uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/evidence/main.py

Inputs are the literal words, integer matrices and exact finite ranges in
this entry point and util/. The complete default checks: 16956 formal words;
81752 doubled-signature necklaces; two sign-twist panels; all 99 necklaces
against three source-local valuation systems; every source projection and
canonical seed cost; and complete finite-height graphs at seven declared
native caps. Dependencies: standard library, python-flint, sympy, tools.Checker.
All arithmetic is integral or rational; FLINT runs on one thread. Expected
runtime is below two minutes. There is no reduced mode, cache, generated output,
private input or network dependency. Failures remain active under python -O.
Scope: author evidence for the filed finite statements and algebraic controls,
not independent review, a universal unit selector or a proof of L526.
"""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from math import gcd

from flint import fmpq
from util import core, formal, height, projection, quotient

from tools import Checker, evidence_parser


def formal_check():
    cases = ((3, 2, 2), (5, 3, 2), (7, 4, 2), (8, 5, 2),
             (5, 3, 3), (4, 3, 3), (3, 2, 4))
    core.need(formal.power_mode(cases) == 0, 'formal cofactor equivalence')
    from math import comb
    core.need(sum(comb(p*r, k*r) for p, k, r in cases) == 16956,
              'complete formal range')
    data = core.power_carrier()
    core.need(tuple(data[x] for x in ('necklaces', 'carried', 'squares',
                                    'H_paid', 'H_paid_non_square'))
              == (81752, 36, 1, 1, 0), 'complete doubled carrier range')
    core.need(data['carried_examples'][0] == {
        'word': '000000001111110111111101', 'H_residue': 5058,
        'square': False}, 'unpaid new-factor witness')


def algebra_controls():
    core.foundations()
    # Actual torsion evaluation, and the full carrier at a native source.
    p, k, D = 13, 8, 1631
    a, b, one = core.sp.gcdex(k, p)
    core.need(one == 1, 'coprime exponent coordinates')
    tau = pow(2, int(a), D)*pow(3, int(b), D) % D
    core.need(tau == 122, 'actual whole-modulus evaluation')
    R = core.fmpz_poly([1]*k)
    for w in core.necklaces(p, k):
        sw = core.poly(w)
        core.need(not sw % R, ('universal factor', w))
        core.need((tau-1)*int(R(tau)) % D == 1,
                  'universal factor is a full-modulus unit')
    phi6 = core.fmpz_poly([1, -1, 1])
    w = '0000111111101'
    core.need(core.native(w, 3, 233) and not core.poly(w) % phi6,
              'native cyclotomic carrier')
    core.need(gcd(int(phi6(tau)), D) == 7, 'cyclotomic factor carries 7')
    core.need(not core.poly('11000') % phi6,
              'cyclotomic index exceeds polynomial degree')


def twist_check():
    rows = core.twist()
    core.need([(r['p'], r['norm_pairs'], r['sign_twisted_pairs']) for r in rows]
              == [(13, 8, 10), (15, 23, 16)], 'declared twist panels')
    w, g = '0101011011011', '0101011101011'
    R = core.fmpz_poly([-8192]+[0]*7+[1])
    eps = core.fmpq_poly([fmpq(-1), fmpq(-1, 2), fmpq(-1, 8),
                          fmpq(-1, 32), fmpq(-1, 64), fmpq(-1, 256)])
    inv = core.fmpq_poly([fmpq(-2), fmpq(1, 2), fmpq(-1, 8),
                          fmpq(1, 16), fmpq(-1, 32), fmpq(3, 256),
                          fmpq(-1, 256), fmpq(1, 1024)])
    twisted = core.fmpz_poly([(-1)**i*c for i, c in enumerate(core.F(w))])
    core.need((eps*inv) % core.fmpq_poly(R) == 1, 'twist S-unit inverse')
    core.need((eps*core.fmpq_poly(twisted)-core.fmpq_poly(core.F(g)))
              % core.fmpq_poly(R) == 0, 'exact twisted identity')
    core.need(core.native(w, 3, 233) and not core.native(g, 3, 233),
              'native twisted integrality fails')
    core.need(int(core.F(w)(3)) == 44926 and int(core.F(w)(-3)) == -5486
              and int(core.F(g)(3)) == 41470, 'evaluation prime counterexample')
    core.need(max(core.phases(g, 3, 233)) == Fraction(45646, 7),
              'twisted rational full maximum')


def isolated_check():
    row = core.witness()
    core.need(row['B3'] == 3083 and row['full_D'] == 1631,
              'full source evaluation certificate')
    core.need(row['S_unit_norm_candidates']
              == ['0010111011011', '0011011001111'], 'all norm candidates')
    core.need(core.strip23(core.F(row['source']).resultant(
        core.fmpz_poly([-8192]+[0]*7+[1]))) == 7*7*31, 'source reduced norm')
    core.need(row['splice']['h'] == 3363 and row['splice']['J'] == 5485053
              and row['splice']['lower'] == '155155/81', 'complete arc witness')
    core.need([r['e'] for r in row['seed_costs']] == [676, 2515],
              'native and unit canonical costs')
    core.controls()


def carrier_and_siblings():
    cases = (
        (3, 1, 1, 0, 0), (3, -1, 5, 0, 0), (3, -1, 17, 0, 0),
        (5, 1, 13, 1, 1), (5, 1, 17, 1, 0),
        (3, 5, 19, 1, 1), (3, 5, 23, 1, 0),
        (3, 13, 211, 6, 6), (3, 13, 319, 6, 0),
        (3, 233, 1489, 0, 0), (3, 233, 1907, 11, 0),
        (3, 235, 893, 1, 1), (3, 359, 113, 2, 2), (3, 281, 37, 4, 4),
    )
    results = {}
    for m, d, start, expected, smaller in cases:
        w = core.cycle_word(start, m, d)
        p, k = len(w), w.count('1')
        D = 2**p-m**k
        N = abs(D)//gcd(abs(D), abs(d))
        a, b, one = core.sp.gcdex(k, p)
        core.need(one == 1, ('carrier coprime type', w))
        tau = pow(2, int(a), N)*pow(m, int(b), N) % N
        sw = core.poly(w)
        core.need(int(sw(tau)) % N == 0, 'literal full native source modulus')
        oldmax = max(core.phases(w, m, d))
        found = []
        for g in core.necklaces(p, k):
            if g == w:
                continue
            sg = core.poly(g)
            h = sw.gcd(sg)
            c, rem = divmod(sw, h)
            core.need(not rem, 'exact carrier cofactor')
            if gcd(int(c(tau)), N) != 1:
                continue
            core.need(core.native(g, m, d), ('native carrier transfer', w, g))
            found.append((g, max(core.phases(g, m, d)), h))
        core.need(len(found) == expected and sum(v[1] < oldmax for v in found) == smaller,
                  ('complete carrier control', m, d, start))
        results[d, start] = found
    best = min(results[359, 113], key=lambda r: r[1])
    core.need(best[:2] == ('000111010011101', 1990), 'noncyclotomic native descent')
    remainder, rem = divmod(best[2], core.fmpz_poly([1]*8))
    t = core.sp.Symbol('t')
    expr = sum(int(c)*t**i for i, c in enumerate(remainder))
    core.need(not rem and remainder.degree() == 11
              and not core.sp.Poly(expr, t).is_cyclotomic,
              'noncyclotomic carrier after the universal factor')
    best = min(results[281, 37], key=lambda r: r[1])
    core.need(best[:2] == ('00010100101', 328)
              and not best[2] % core.fmpz_poly([1, -1, 1]),
              'native cyclotomic descent')
    for d, w, g, h, e_native, e_unit, native_peak, unit_peak in (
        (359, '111011110100000', '000111010011101', '2082', 4018, 3493,
         (27, -103133520, 52488, 3), (27, -287280, 52488, 3)),
        (281, '10010110000', '00010100101', '255', 64, 15,
         (3, -219180, 162, 1), (3, -780, 162, 1)),
    ):
        paid = projection.splice_cost(w, d, list(map(int, core.phases(g, 3, d))))
        core.need(paid['h'] == h and paid['seed_native']['e'] == e_native
                  and paid['seed_unit']['e'] == e_unit
                  and paid['native_seed_shift']['sign'] == -1,
                  'carrier descent full proper arc and canonical cost')
        for key, expected in (('seed_native', native_peak), ('seed_unit', unit_peak)):
            peak = paid[key]['peak']
            core.need(tuple(peak[k] for k in ('a', 'b', 'denominator', 'prefix'))
                      == expected, 'every carrier-seed prefix height')
    R = core.fmpz_poly([-32768]+[0]*7+[1])
    for w, g, old, new in (
        ('001010101011101', '001100110101011', 157798, 113716),
        ('001011010010111', '001101010101101', 144028, 107398),
    ):
        core.need(core.ratio_allowed(core.F(w), core.F(g), R)[0]
                  and core.ratio_allowed(core.F(g), core.F(w), R)[0],
                  'untwisted S-unit associate in both directions')
        core.need(bool(core.poly(g) % core.poly(w))
                  and bool(core.poly(w) % core.poly(g)), 'not formal descendants')
        core.need(max(core.phases(w)) == Fraction(old, 26207)
                  and max(core.phases(g)) == Fraction(new, 26207),
                  'complete rational S-unit phase maxima')
    w, g = '000110011110011', '000011011011011'
    core.need(not core.poly(g) % core.poly(w)
              and max(core.phases(w)) == Fraction(199540, 26207)
              and max(core.phases(g)) == Fraction(197200, 26207),
              'formal descendant can have a smaller rational maximum')


def quotient_check():
    rows = quotient.jets()
    sources = rows[:3]
    core.need([r['source'] for r in sources] == [
        '0011001101111', '0101011011011',
        '0000101111111'], 'declared source jet inputs')
    core.need([[j['source_order'] for j in r['jets']] for r in sources]
              == [[1, 0], [1, 0], [3, 0]], 'source local orders')
    core.need([len(r['accepted']) for r in sources] == [15, 15, 1],
              'complete pair certificate counts')
    core.need(sources[2]['jets'][0]['root'] == 318
              and sources[2]['jets'][0]['lifted_root'] == 2033,
              'source-determined finite Hensel depth')
    terminals = rows[-2]['terminals']
    core.need(all(r['H3'] == r['D'] == r['gcd'] for r in terminals),
              'terminal repetitions are singular')
    cert = rows[-1]['regular_certificate']
    core.need(cert['B3'] == 206271628 and cert['D'] == 1631,
              'positive source quotient certificate')
    core.need(cert['B'] == [28463104, 9328640, 3030016, 970240,
                            313472, 99520, 32552, 10540], 'source coefficients')
    core.need(cert['C'] == [3299840, 1080064, 350080, 114208,
                            37448, 12172, 3902, 1223], 'generated target coefficients')


def projection_check():
    out = projection.run()
    hits = out['unit_shape_projection']
    actual = [(r['source_value'], r['seed'], r['prefix_length'],
               r['splice']['M'], r['splice']['target_max'],
               r['splice']['p'], r['splice']['k'],
               r['splice']['seed_native']['e'], r['splice']['seed_unit']['e'])
              for r in hits]
    core.need(actual == [
        (893, 445, 0, 3572, 2060, 7, 4, 33, 57),
        (2449, 1223, 0, 10540, 9784, 13, 8, 1150, 2989),
        (1489, 743, 17, 23824, 16624, 26, 16, 21320004, 18627459)],
        'all first accepted source projections and whole costs')
    core.need(all(r['splice']['native_seed_shift']['sign'] == -1 for r in hits),
              'native seed shifts retain their negative signs')
    long = out['long_cycle_splice']
    core.need((long['p'], long['k'], long['minimum'], long['target_max'])
              == (107, 48, 5, 1792), 'variable-period native repair')
    core.need(long['seed_native']['e'] == 23271428043203219932360
              and long['seed_unit']['e'] == 43362051827545999052521,
              'huge canonical costs computed symbolically')
    core.need(long['seed_native']['peak'] == {
        'a': 3, 'b': -2433889132656122567809287708208392,
        'denominator': 159532886153745019726722, 'prefix': 1},
        'all native long-seed prefix heights')
    core.need(long['seed_unit']['peak'] == {
        'a': 3, 'b': -10445876105820268531370333511624,
        'denominator': 159532886153745019726722, 'prefix': 1},
        'all unit long-seed prefix heights')
    core.need(len(out['continuation']['rows']) == 28
              and not any(r['outcome'] == 'cycle' for r in out['continuation']['rows']),
              'centred construction continuation test')
    ordinary = out['ordinary_prefix']
    core.need(ordinary['source_max'] == 368
              and ordinary['halved']['exit'] == 395
              and ordinary['halved']['steps'] == 22
              and ordinary['odd_half']['exit'] == 395
              and ordinary['odd_half']['steps'] == 14,
              'ordinary unit height counterexample')


def height_check():
    rows = height.run()
    core.need(rows[0]['vertices'] == 6417 and rows[0]['edges_inside'] == 5308,
              'complete native height graph')
    core.need([(c['minimum'], c['maximum']) for c in rows[1]['cycles']]
              == [(233, 466)], 'all periods below 1792')
    core.need(len(rows[2]['cycles']) == 12, 'complete offset-235 height graph')
    core.need([[(c['minimum'], c['maximum']) for c in r['cycles']] for r in rows[3:]]
              == [[(1, 1)], [(1, 1), (5, 10)], [(1, 8), (17, 108)], [(1, 8)]],
              'all four original native height controls')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    checks = (
        ('formal cofactor theorem and complete doubled-carrier first test', formal_check),
        ('torsion coordinates, cyclotomic scope and original all-r controls', algebra_controls),
        ('twisted S-unit relation fails at the original native prime', twist_check),
        ('isolated-source descent, full proper arc and ordinary costs', isolated_check),
        ('native carrier controls and genuine untwisted sibling descents', carrier_and_siblings),
        ('all source jets versus integral HNF and actual phase quotients', quotient_check),
        ('source-generated projections, full native costs and unit height failure', projection_check),
        ('complete all-period native obstruction and original map controls', height_check),
    )
    for label, check in checks:
        try:
            with redirect_stdout(StringIO()):
                check()
        except Exception as exc:
            checker.check(f'{label}: {exc}', False)
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
