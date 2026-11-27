"""Reconstruct exact native ancestry level certificates and finite reductions.

Check original cylinders, suffix arithmetic, pump identities, finite first
passage, entropy inequalities, martingale accounts, every exceptional vertex
at five specified denominators, and the complete shared-denominator bridge
test through native length twelve. Reconstruct the refutations of both full
capital envelopes, translated fixed-pole domination, and the compressed
bounded-capital construction. Separate finite fixtures still report six
inconclusive caps; they do not support the refuted general envelope.
No probability tail or all-scale result is inferred from a finite sample.

Only standard-library exact integer/rational arithmetic and the repository
Checker are required. The run is single-threaded and needs less than 4 GiB.
Expected runtime is a few minutes, dominated by the finite level decisions.
--quick has the same coverage. No network, Lean, cached success or private
input is used. Disposable details are written only under ignored output/.
"""

import json
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path

from tools import Checker, evidence_parser
from util import (
    capital,
    common,
    cycle_lattices,
    level_oracle,
    optimizer,
    passage,
    repairs,
    resonance,
    shared_cycles,
)

OUTPUT = Path(__file__).resolve().parent / 'output'


def need(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def arithmetic():
    coordinates = common.sound_coordinates()
    suffixes = common.suffix_injection()
    trimming = common.trim_test()
    need(trimming['trimmed_histories'] == 21664, 'complete trimming domain')
    two_sided = common.two_sided()
    need(two_sided['words'] == 196, 'complete two-sided transport domain')
    relaxed = common.carry_envelope()
    expected = [
        (0, 0, 4, 0, '111', -1, 2),
        (-1, 2, 2, 0, '111', -2, -4),
        (-2, -4, -2, 1, '000', 0, -1),
    ]
    actual = [
        (x['s'], x['cmin'], x['used_c'], x['bit'], x['word'], x['ss'], x['cc'])
        for x in relaxed['path']
    ]
    need(actual == expected, 'exact spurious interval-carry path')
    return dict(
        coordinates=coordinates,
        suffixes=suffixes,
        trimming=trimming,
        two_sided=two_sided,
        false_relaxation=relaxed,
        controls=common.controls(),
    )


def pumps():
    need(
        optimizer.predecessor(passage.S, passage.V) == (1, 4),
        'base native affine identity',
    )
    rows = []
    for k in range(1, 9):
        code = '0' * (3 * k) + passage.S
        word = '1' * (6 * k) + passage.V
        a, c = optimizer.predecessor(code, word)
        need((a, c) == (F(1, 8**k), F(5, 8**k) - 1), 'improved pump identity')
        need((1 - c) / a == 2 * 8**k - 5, 'native source floor')
        need(word.count('1') == 2 * len(code), 'exact full-cylinder odd budget')
        need(not word.endswith(common.native(code[-1])), 'suffix-reduced pump')
        row = dict(
            k=k,
            input=code,
            output=word,
            normalized_floor=8**k,
            replay=optimizer.replay(code, word),
            passage=passage.first_passage(code, word, 8**k - 1),
        )
        if k <= 3:
            result = optimizer.optimum(code)
            need(not result['capped'], 'complete pump optimizer')
            need(F(result['g_floor']) == 8**k, 'finite exact pump optimum')
            row['complete_optimum'] = result
        need(F(8**k, 2 ** len(code)) == F(1, 2**16), 'constant first-moment bill')
        for old in rows:
            need(
                not code.startswith(old['input']) and not old['input'].startswith(code),
                'disjoint pump cylinders',
            )
        rows.append(row)
    return rows


def inheritance():
    code = '000' + passage.S
    word = '1' * 6 + passage.V
    extension = ''.join(str(i.bit_count() % 2) for i in range(30))
    stripped = optimizer.strip(code + extension, word + common.native(extension))
    need(stripped == (code, word, 30), 'all thirty common suffixes removed')
    need(
        optimizer.predecessor(code + extension, word + common.native(extension))
        == optimizer.predecessor(code, word),
        'unchanged original predecessor',
    )
    nonrecord = level_oracle.nonrecord()
    need(
        nonrecord['g_floor'] == '8749601229595475968/1350851717672992089',
        'exact suffix-reduced non-record floor',
    )
    return dict(stripped=30, replay=optimizer.replay(code, word), nonrecord=nonrecord)


def finite_clock():
    updates = passage.sample_first_passage()
    need(updates == 217327, 'complete dyadic update domain')
    rows = []
    for k in (1, 2, 3):
        code = '0' * (3 * k) + passage.S
        for level in (3, 8**k - 1, 8**k):
            row = level_oracle.oracle(code, level)
            need(not row['capped'], 'complete level decision')
            need(
                (row['witness'] is not None) == (level < 8**k),
                'level versus exact optimum',
            )
            rows.append(row)
    tm = ''.join(str(i.bit_count() % 2) for i in range(17))
    row = level_oracle.oracle('000' + passage.S + tm, 3, reduced=True)
    need(
        not row['capped'] and row['witness'] is None,
        'complete finite suffix-reduced continuation decision',
    )
    rows.append(row)
    return dict(dyadic_updates=updates, decisions=rows)


def entropy_and_accounts():
    pairs = 0
    for j in range(1, 161):
        count = 0
        for e in range(j // 10 + 1):
            n = comb(j + e, e)
            need(n * 10**j <= 11 ** (j + e), 'binomial weighted bound')
            need(n**10 * 10 ** (10 * j) <= 11 ** (11 * j), 'integer entropy bound')
            count += n
            pairs += 1
        need(
            count**10 * 10 ** (10 * j) <= (j + 1) ** 10 * 11 ** (11 * j),
            'full word-count bound',
        )
    need(pairs == 1376 and 11**11 < 32 * 10**10, 'strict fair-code entropy margin')
    partial = sum((F(1, 2**16) * F(1, 4) ** k for k in range(1, 41)), F(0))
    infinite = F(1, 3 * 2**16)
    need(infinite - partial == F(1, 3 * 2**16 * 4**40), 'fractional pump series')
    prefixes = ['', '01011', '000' + passage.S, '0101101001011001']
    rows = []
    for prefix in prefixes:
        offset = sum(
            (F(int(b) * 8**i, 9 ** (i + 1)) for i, b in enumerate(prefix)), F(0)
        )
        need(0 <= offset < 1, 'signed original-source pullback offset')
        for k in (1, 2, 5, 10):
            before_one = prefix + '0' * (3 * k + 3)
            bill = F(8, 9) ** len(prefix) * 8**k - offset
            wealth = capital.account(before_one, len(prefix))
            need(
                wealth == 8 * F(8, 9) ** len(prefix) * 8**k and bill <= wealth / 8,
                'translated pump charged to original-source account',
            )
            rows.append(dict(prefix=prefix, k=k, bill=str(bill), account=str(wealth)))
    for prefix in prefixes + ['0' * n for n in range(12)]:
        n = len(prefix)
        run = len(prefix) - len(prefix.rstrip('0'))
        total = (
            sum((capital.account(prefix, u) for u in range(n)), F(0)) + 9 * F(8, 9) ** n
        )
        need(
            total == F(9, 5) * F(8, 9) ** n * (4 + F(9, 4) ** run),
            'closed total-capital formula',
        )
        for u in range(6):
            need(
                (capital.account(prefix + '0', u) + capital.account(prefix + '1', u))
                / 2
                == capital.account(prefix, u),
                'individual fair account identity',
            )
    return dict(
        pairs=pairs,
        entropy_margin=[11**11, 32 * 10**10],
        prefix_pump_q_one_third_sum=str(infinite),
        accounts=rows,
    )


def fixed_denominators():
    control = cycle_lattices.classify(1)
    need(not control['incomplete'], 'denominator-one control completes')
    need(
        any(x['faster_than_input'] for x in control['cycles']),
        'fast negative control retained',
    )
    expected = {
        17: (44, 132, {(4, 6)}),
        217: (495, 1278, {(6, 9), (36, 54)}),
        145: (308, 797, {(8, 12), (32, 48)}),
        26281: (70338, 184063, {(10 * m, 15 * m) for m in range(1, 6)}),
        269297: (569731, 1491857, {(12 * m, 18 * m) for m in range(1, 6)}),
    }
    cache = {}
    rows = []
    for period in ('01', '001', '011', '0011', '01011', '001011'):
        need(
            '000' not in period * 2 and '111' not in period * 2,
            'cyclic avoiding period',
        )
        n, h, offset = common.affine(common.native(period))
        pole = -F(offset, 3**h - 2**n)
        d = pole.denominator
        if d not in cache:
            result = cycle_lattices.classify(d)
            need(not result['incomplete'], 'every exceptional orbit classified')
            need(
                not any(x['faster_than_input'] for x in result['cycles']),
                'no faster cycle',
            )
            a, b, clocks = expected[d]
            need(
                (result['exceptional_vertices'], result['classified_vertices'])
                == (a, b),
                'complete exceptional and visited domains',
            )
            need(
                {(x['odds'], x['length']) for x in result['cycles']} == clocks,
                'exact cycle-clock set',
            )
            cache[d] = result
        rows.append(dict(period=period, pole=str(pole), D=d))
    need(
        Counter((c['odds'], c['length']) for c in cache[217]['cycles'])
        == Counter({(6, 9): 8, (36, 54): 1}),
        'denominator-217 multiplicities',
    )
    need(
        len(cache[17]['cycles']) == 2 and len(cache[145]['cycles']) == 2,
        'small-denominator cycle multiplicities',
    )
    return dict(periods=rows, classifications=cache, fast_control=control)


def shared_denominators():
    seeds = {}
    total = 0
    for n in range(1, 13):
        for word in map(''.join, product('01', repeat=n)):
            _, h, offset = common.affine(word)
            if 3 * h <= 2 * n or not shared_cycles.primitive(word):
                continue
            if word != min(word[i:] + word[:i] for i in range(n)):
                continue
            pole = -F(offset, 3**h - 2**n)
            d = pole.denominator
            need(d % 2 and d % 3, 'exact odd reduced lattice')
            y = pole
            for bit in word:
                need(
                    y.denominator % 2 and y.numerator % 2 == int(bit),
                    'literal rational parity',
                )
                y = (3 * y + 1) / 2 if bit == '1' else y / 2
            need(y == pole and pole < 0, 'literal negative native cycle')
            total += 1
            seeds.setdefault(d, []).append(dict(word=word, pole=str(pole)))
    need(total == 79 and len(seeds) == 21, 'complete primitive-cycle domain')
    rows = []
    for d, native_seeds in sorted(seeds.items()):
        cycles = shared_cycles.e9_cycles(d)
        need(
            not any(c['avoiding'] for c in cycles),
            'no avoiding denominator bridge in range',
        )
        need(not cycles or d == 1, 'only denominator-one intersection')
        if d == 1:
            need(
                {c['code'] for c in cycles} == {'0', '1'},
                'both constant input controls retained',
            )
        rows.append(dict(D=d, native_seeds=native_seeds, input_cycles=cycles))
    return dict(max_native_length=12, native_cycles=total, rows=rows)


def capital_fixtures():
    tm = ''.join(str(i.bit_count() % 2) for i in range(32))
    fixtures = [
        ('thue_morse', tm),
        ('no_000_many_ones', ('00101111' * 5)[:32]),
        ('alternating', '01' * 16),
        ('zeros', '0' * 32),
        ('ones', '1' * 32),
        ('pump_then_pump', '000' + passage.S + '000000' + passage.S),
        ('pump_then_tm', '000' + passage.S + tm[:17]),
    ]
    for seed in range(12):
        state, bits = seed + 1, ''
        for _ in range(30):
            state = (1664525 * state + 1013904223) % 2**32
            bits += str(state >> 31)
        fixtures.append((f'lcg_{seed}', bits))
    rows = []
    for label, code in fixtures:
        largest, level = capital.envelope(code)
        row = dict(
            label=label,
            largest_capital=str(largest),
            **level_oracle.oracle(code, level, cap=2000000),
        )
        need(
            row['witness'] is None, 'finite capital fixture has a native counterexample'
        )
        if row['capped']:
            print(f'  [inconclusive] capital fixture {label}: node cap reached')
        rows.append(row)
    completed = [r['label'] for r in rows if not r['capped']]
    need(
        set(completed) == {'zeros', *(f'lcg_{i}' for i in range(12))},
        'thirteen completed finite fixtures; remaining six are inconclusive',
    )
    return dict(
        standing='finite fixtures only; full capital envelope refuted by resonant witnesses',
        completed=13,
        inconclusive=6,
        final_prefix_tests=rows,
    )


def main():
    evidence_parser(__doc__).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    checker = Checker()
    results = {}
    checks = [
        ('source coordinates, suffix arithmetic, trimming and controls', arithmetic),
        ('improved pumps and three exact finite optima', pumps),
        ('inheritance and suffix-reduced non-record witness', inheritance),
        ('complete finite first-passage decisions', finite_clock),
        ('entropy inequalities and original-source accounts', entropy_and_accounts),
        ('complete exceptional-vertex classifications', fixed_denominators),
        (
            'complete shared-denominator bridge through length twelve',
            shared_denominators,
        ),
        (
            'finite capital fixtures with six explicit inconclusive caps',
            capital_fixtures,
        ),
        ('commuting splice refutes the original capital envelope', resonance.splice),
        (
            'full translated fixed-pole domination counterexample',
            resonance.fixed_pole_domination,
        ),
        (
            'literal resonant counterexample to the enlarged capital envelope',
            resonance.literal_resonance,
        ),
        (
            'twelve exact compressed bounded-capital placements',
            resonance.balanced_placements,
        ),
        (
            'invariant half-lines, source-location separation and pump activation',
            repairs.interface_failures,
        ),
        (
            'finite period-clock filter and four complete denominator classifications',
            repairs.cycle_relations,
        ),
    ]
    for name, check in checks:
        try:
            results[name] = check()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)
    (OUTPUT / 'details.json').write_text(json.dumps(results, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
