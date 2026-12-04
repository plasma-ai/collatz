"""Exact evidence for joint source corrections and L12778--L12781.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/evidence/main.py

Default: all checks. --section selects a documented subset. Arithmetic is
integer/Fraction with the standard library and tools.Checker. The finite
modulus check covers 1<=k<=240, the tail base k=241, and all 68 exceptional
words. Other finite domains and witnesses are specified in the evidence index.
Expected runtime: about a minute. No external inputs or cached output.
Finite tests do not replace the general proofs or certify the imported L328
power-separation premise. Every failure remains active under python -O.
"""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
# Reuse the mathematical owner's helpers by their location in this tree.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'evidence'))
from util.corrections import word_arithmetic as wa
from util.corrections import word_geometry as geom
from util.corrections import exchange_checks as exchange
from util.corrections import block_circuits as blocks
from util.corrections import commutator_family as circuits
from util.corrections import complement_tests as complement
from util.corrections import neutral_blocks as neutral
from util.corrections import quotient_walk, stability, tail_repair
from util import core, mixed_certificates, cofactor_tests
from tools import Checker, evidence_parser
from fractions import Fraction as F
from math import comb, gcd
from contextlib import redirect_stdout
from io import StringIO


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def modulus_checks():
    result = neutral.modulus_above_height()
    need(result['tail'] == 241, 'tail threshold')
    need(result['badtypes'] == [(2, 1), (5, 3), (8, 5)], 'complete exceptional types')
    need(sum(comb(p, k) for p, k in result['badtypes']) == 68, '68 exceptional words')
    need({r['word'] for r in result['unit']} == {'10', '01'}, 'only terminal unit zeros')
    need([(r['D'], r['Bmax']) for r in result['exceptions']] == [(1, 2), (5, 76), (13, 1688)], 'exceptional bounds')


def balance_checks():
    result = geom.balance_tests()
    need((result['necklaces'], result['types']) == (2071, 46), 'complete positive types with k>=2, p<=14')
    rows = [stability.table(p, k) for p, k in ((5, 3), (8, 5), (10, 6), (13, 8))]
    need([r['necklaces'] for r in rows] == [2, 7, 22, 99], 'complete four-type distance graphs')
    sharp = next(r for r in rows[-1]['nontrivial_fiber_rows'] if r['word'] == '0101011011011')
    need((sharp['gcd'], sharp['distance'], sharp['actual_max_odd_slack']) == (7, 1, 2592), 'sharp partial-divisor witness')
    need(F(sharp['max']) == F(44926, 1631), 'full rational height')
    b = wa.w_('01011') * 2
    a, s, q = wa.data(b)
    need((s, q-a, gcd(s, q-a)) == (3422, 295, 59), 'balanced powers require cofactor cancellation')


def exchange_checks():
    need(exchange.sparse_checks() == 48822, 'complete guarded zero-to-candidate tests')
    src = tuple(wa.w_('01011') * 2)
    out = geom.adjacent(geom.adjacent(src, 4), 9)
    need(wa.s_(out) == '1101011010', 'difference-only counterexample word')
    need((wa.data(src)[1], wa.data(out)[1]) == (3422, 1357), 'difference-only counterexample numerators')
    need((wa.data(out)[1]-wa.data(src)[1]) % 295 == 0 and wa.data(src)[1] % 295 != 0, 'full-zero premise is essential')
    exchange.five_exception()
    exchange.native_swap_controls()
    w = wa.w_('0000111111101') * 2
    total = 0
    expected = [(4572288, 4704), (193708032, 3941)]
    for triple, values in zip(((2, 15, 20), (14, 18, 25)), expected):
        inc, wronskian = geom.exchange_increment(w, triple)
        need((inc, wronskian) == values, 'factor increment')
        a, b, c = triple
        v = w[:a] + w[b:c] + w[a:b] + w[c:]
        need(wa.data(v)[1]-wa.data(w)[1] == inc, 'direct composition increment')
        if total == 0:
            need(max(wa.phases(v, 233)) == F(287816762, 14753) > 19450, 'intermediate cap counterexample')
        total += inc
        w = v
    need(total == 198280320 == 1920*103271 and wa.s_(w) == '00001110011111001111011011', 'native factor endpoint')
    result = exchange.example_certificate()
    need(result['cost']['seed_native']['e'] == 21320004, 'native canonical cost')
    need(result['cost']['seed_unit']['e'] == 18627459, 'ordinary unit canonical cost')


def complement_checks():
    rows = blocks.two_factor_tests()
    need(sum(r['tests'] for r in rows) == 1430, 'complete two-piece comparisons')
    meta = blocks.metabelian_circuit()['reduced']
    need(meta == 'bbccaaabbccbaac', 'positive circuit construction')
    need(not any((meta+meta)[i:i+3] in ('abc', 'bca', 'cab') for i in range(len(meta))), 'no complete source meta-factor')
    parts = [wa.w_(s) for s in ('110', '101', '01')]
    R, H = blocks.circuit_coeff(parts, meta)
    need(R == [5937804544, 17927211225, -4463245128] and H == 19401770641, 'actual source quotient vector')
    value = sum(r*x for r, x in zip(R, [431, 493, 566]))
    need(value == 8871112149941 and value % H == 4502967004, 'whole cofactor failure')
    family = circuits.circuit_family()
    need(len(family) == 14, 'all reduced conjugators of length one or two')
    tests = circuits.family_tests(family)
    all_rows = [c for r in tests for c in r['circuits']]
    need(sum(r['tests'] for r in all_rows) == 14784, 'complete circular three-cut substitutions')
    need(all(r['capped'] == 0 and r['integral'] == 0 for r in all_rows), 'native family scope')
    comparisons = complement.main()
    need(sum(r['comparison_checks'] for r in comparisons) == 7602, 'all literal replacement comparisons and map controls')


def witness_checks():
    j, k = [0, 1], [1, 1]
    fixtures = [
        ('11010101', 13, [(1, j), (5, k), (5, j), (8, j)],
         6487, -350298, [485, 734, 367, 557, 842, 421, 638, 319] * 2),
        ('11100', 235, [(2, j), (2, j), (3, j), (4, k), (4, j)],
         13085, -2459980, [1081, 1739, 2726, 1363, 2162] * 3),
        ('11100', 235, [(4, j)],
         47, 21056, [445, 785, 1295, 2060, 1030, 515, 890]),
    ]
    for source, offset, slots, divisor, numerator, expected in fixtures:
        w = wa.w_(source)
        output, dp, n, ys = wa.cert(w, offset, 1, slots)
        need((dp, n, ys) == (divisor, numerator, expected), 'complete native insertion certificate')
        need(wa.native(output, offset) and max(ys) < max(wa.phases(w, offset)), 'literal native parity and complete cap')
        need(not wa.native(output, 1), 'native success is not unit transfer')
    need(wa.phases(wa.w_('11100'), 235) == [893, 1457, 2303, 3572, 1786], 'complete offset-235 source')
    r, hits = 1, []
    while 4**r * 32 - 3**r * 27 <= 5 * (893 - 235):
        dr = 4**r * 32 - 3**r * 27
        if (5 * (893 - 235)) % dr == 0:
            hits.append(r)
            need(wa.native(wa.w_('11100' + '10' * r), 235), 'full admissible divisor closes natively')
        r += 1
    need(r == 4 and hits == [1], 'complete admissible range is 1..3 and only r=1 succeeds')
    # These retained owners also charge the complete original canonical costs.
    mixed_certificates.main()
    cofactor_tests.main()
    core.foundations()
    rows = quotient_walk.run()
    need(len(rows) == 9, 'complete half-quotient source/control set')
    result = neutral.main()
    rows = result['neutral_J']
    need([r['order'] for r in rows] == [6, 4, 232], 'full old-divisor orders')
    need([(r['tested'], r['capped'], r['integral']) for r in rows] == [(28, 28, 0), (10, 10, 0), (0, 0, 0)], 'native two-cut coverage')
    for row, h, value, remainder, maximum in (
        (rows[0], 320448241, 11775157370, 239020694, F(16494031994, 320448241)),
        (rows[1], 384001, 58202873, 218722, F(345872342, 384001)),
    ):
        b = row['best']
        need((b['H'], F(b['quotient']), F(b['remainder']), F(b['maximum'])) == (h, value, remainder, maximum), 'joint edited quotient certificate')
    costs = [rows[0]['best']['ordinary_prefix_native'], rows[0]['best']['ordinary_prefix_unit'], rows[1]['best']['ordinary_prefix_native'], rows[1]['best']['ordinary_prefix_unit']]
    need([(c['seed'], c['endpoint'], c['maximum']) for c in costs] == [(2518331418, 75720689, 2518331418), (3827920898, 115097114, 3827920898), (1908473, 161348, 4294358), (329387, 27824, 741122)], 'ordinary parity-class prefix costs')
    seeds = result['native_J_seeds']
    need([r['seed'] for r in seeds] == list(range(214, 3572, 256)), 'all fourteen capped neutral starts')
    recurrent = [r['seed'] for r in seeds if r['outcome']['kind'] == 'cycle' and r['outcome']['tail'] == 0]
    need(recurrent == [470], 'only terminal start is recurrent')
    tail = tail_repair.main()
    need(tail['embedding'] is not None, 'native tail must have an actual source embedding')
    e = tail['embedding']
    need(e['word'] == '01010110101011010101101010110101011', 'tail output word')
    need(e['D_prime'] == 30872953967 and int(e['N']) == -537*e['D_prime'], 'whole tail divisor')
    need(tail['cost']['seed_native']['e'] == 55 and tail['cost']['seed_unit']['e'] == 25, 'tail canonical native and unit costs')
    for h in range(3, 21):
        d = 2**(2*h-1)-3**h
        need(2**(2*h+1)-3**(h+1) == 4*d+3**h, 'tail denominator recurrence')


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--section', choices=['all', 'modulus', 'balance', 'exchanges', 'complement', 'witnesses'], default='all')
    args = parser.parse_args()
    checker = Checker()
    legs = [('modulus', modulus_checks), ('balance', balance_checks), ('exchanges', exchange_checks), ('complement', complement_checks), ('witnesses', witness_checks)]
    for label, run in legs:
        if args.section not in ('all', label):
            continue
        try:
            with redirect_stdout(StringIO()):
                run()
        except Exception as exc:
            checker.check(f'{label}: {exc}', False)
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
