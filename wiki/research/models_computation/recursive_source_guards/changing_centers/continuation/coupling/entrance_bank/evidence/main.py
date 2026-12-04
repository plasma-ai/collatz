"""Exact author evidence for the two discounted entrances and scoped tests.

Run from the repository root with uv run --no-sync python <this path>.
Expected runtime: a few minutes on one CPU, memory below 1 GiB. Arithmetic
is integer or Fraction except for diagnostic logarithms, which decide no
obligation. Inputs are the words and representatives in assets/. The default
run checks all inputs: four native paid guards, eight first-exit charts,
the fixed-prefix obstruction's finite states, a complete four-entrance bank
through clock 6165, nine finite positive lifts, bounded suffix witnesses,
and the stated finite entrance scans. No paper, network or scratch file is
required. Symbolic universal conclusions are proved separately in prose;
none of these tests certifies every-original payment or an infinite survivor.
"""
import json
from fractions import Fraction as F
from pathlib import Path

from tools import evidence_parser

from util import adjacent, forcing, halved, offsets
from util.bank import (A0, DA, FIXED, CHECKER, algebra, bank_scan, initial,
                       native, need, priced, rel, source)
from util.lifting import lift

ASSETS = Path(__file__).resolve().parent / 'assets'
N0, DN = 181549864782, 188286357654
SOURCE_PREFIX = '110' * 10 + '0111'
B_PREFIX = '1101101101101101101101101101110110'
H_PREFIX = '1' + B_PREFIX
BLOCKED = '1111' + '110' + '1110' + '1110'


def affine(a, b, word):
    for bit in word:
        need('native rational constant at the entrance',
             b.denominator % 2 == 1 and b.numerator % 2 == int(bit))
        a *= F(3 if bit == '1' else 1, 2)
        b = (3*b+1)/2 if bit == '1' else b/2
    return a, b


def terminal_word(A, c, word):
    mod = 1 << (len(word)+16)
    z, o, C = (pow(3, A, mod)-c) % mod, 0, -c
    for t, bit in enumerate(word):
        need('native terminal letter', z % 2 == int(bit))
        if bit == '1':
            o, C = o+1, 3*C+(1 << t)
        z = native(z)
    return dict(word=word, odd=o, constant=C)


def entrances_and_guards():
    need('integral original for the base exponent',
         (pow(2, N0+6, 3**23)+17) % 3**23 == 0)
    need('progression preserves the required ternary residue',
         pow(2, DN, 3**24) == 1)
    need('original divisible by three',
         (pow(2, N0+36, 3**24)+17*2**30-5*3**23) % 3**24 == 0)
    a, b = F(2**36, 3**23), F(17*2**30, 3**23)-5
    need('original early affine cut', affine(a, b, SOURCE_PREFIX) == (F(4), F(-5)))
    need('halved-head entrance', affine(a/2, (b-5)/2, B_PREFIX) == (F(2), F(-7)))
    need('same-clock head entrance', affine(a/3, b/3-2, H_PREFIX) == (F(2), F(-7)))
    need('same-clock prefix odd count', H_PREFIX.count('1') == 24)
    need('discounted price positive leading coefficient', 3**22 < 2**35)
    need('discounted price boundary',
         (2**36-2*3**22)*2**6+17*2**30-4*3**22 > 0)
    need('uniform ternary interval for the finite price range',
         3**23 < N0-10505 < N0+10505 < 2*3**23)
    for d in range(-7000, 7001):
        for c, cutoff in ((5, -2), (7, -3), (10, -2)):
            need('complete specified-entrance price comparison',
                 priced(A0, d, c) == (d <= cutoff))
    mod = 2**128
    n = (17*2**30*pow(3**23, -1, mod)-5) % mod
    h = (n*pow(3, -1, mod)-2) % mod
    for z, word in ((n, SOURCE_PREFIX), (h, H_PREFIX)):
        for bit in word:
            need('native integral head prefix', z % 2 == int(bit))
            z = native(z)
    for N in range(6, 61, 6):
        for z, word, target in (
                (2**N-5, '110'*(N//3), 3**(2*N//3)-5),
                (2**(N+1)-7, '101'*(N//3)+'1', 3**(2*N//3+1)-10)):
            for bit in word:
                need('native cycle entrance sample', z % 2 == int(bit))
                z = native(z)
            need('cycle entrance endpoint', z == target)
    guards = json.loads((ASSETS/'guards.json').read_text())
    need('complete four-guard input domain', sorted(r['j'] for r in guards) == [68, 85, 150, 155])
    for row in guards:
        j, t, d, c = row['j'], row['source_clock'], row['d'], row['c']
        A = A0+DA*j
        need('source certificate', terminal_word(A, 10, row['source']['word']) == row['source'])
        need('donor certificate', terminal_word(A+d, c, row['donor']['word']) == row['donor'])
        need('equal clocks and affine functions',
             len(row['source']['word']) == len(row['donor']['word']) == t
             and row['source']['constant'] == row['donor']['constant']
             and row['source']['odd'] == d+row['donor']['odd'])
        need('binary guard modulus', int(row['guard_modulus']) == 1 << (t-4))
        if c == 5:
            need('discounted head is affordable', priced(A, d, c))
            _, bits, _ = source(j, t)
            states = set()
            for shape in (1, 5, 7, 10):
                hi = t if shape == 1 else -2 if shape == 10 else -3
                states.update(initial(delta, shape) for delta in range(-t, hi+1))
            for bit in bits:
                states = {rel(*state, bit) for state in states}
                need('sufficient-cutoff bank unpaid through new guard', (0, 0) not in states)
        else:
            need('four specified entrances unpaid through adjacent guard', bank_scan(j, t)['hit'] is None)
    N = N0+DN*68
    residue = (pow(2, N+36, 3**64)+17*2**30-8*3**23) % 3**64
    v = 0
    need('nonzero exact ternary residue', residue != 0)
    while residue % 3 == 0:
        residue //= 3
        v += 1
    need('canonical extra clock is zero at j=68', v == 24)
    print('Both entrances and four exact native paid guards passed.', flush=True)


def compact_and_blocked():
    for j in (0, 1, 37, 61, 68, 85, 150, 155, 187, 199, FIXED):
        A = A0+DA*j
        k = 2+((A-2) & -(A-2)).bit_length()-1
        _, bits, _ = source(j, k+2)
        need('native first odd run and resonance', bits[:k] == [1]*k and bits[k] == 0)
        state = initial(-2, 5)
        for t, bit in enumerate(bits, 1):
            state = rel(*state, bit)
            if 2 <= t <= k:
                need('uniform higher compact state', state == (-4, 0))
            if t == k+1:
                need('actual first forced exit', state == (-4, 40))
    need('uniform next exit chart', rel(-4, 40, 0) == rel(-4, 40, 1) == (-4, 60))
    exits = json.loads((ASSETS/'exits.json').read_text())
    need('all eight exit words', {r['word'] for r in exits} == {'111100'+format(k, '03b') for k in range(8)})
    for row in exits:
        word = list(map(int, row['word']))
        need('exact least positive exit representative', lift(word) == row['j'])
        state = initial(-2, 5)
        for bit in word:
            state = rel(*state, bit)
        need('exit relative state', state == (row['e'], row['g']))
        e, g = state
        need('exit affine carry', row['source_relation_constant'] == 3**max(-e, 0)-3**max(e, 0)-g)
    for d, c, target in ((-2, 5, (-6, 796)), (-1, 10, (-5, 67))):
        state = initial(d, c)
        for bit in BLOCKED:
            state = rel(*state, int(bit))
            need('no earlier formal merger on the fixed prefix', state != (0, 0))
        need('blocked prefix state', state == target)
    need('positive donor test at the last boundary', F(-4+67, 3**5) == F(7, 27) > 0)
    need('least positive blocked-prefix parameter', lift(list(map(int, BLOCKED))) == 1591)
    _, bits, _ = source(1591, 23)
    need('fixed original immediately leaves the grammar', ''.join(map(str, bits[15:])) == '00110011')
    print('The uniform first exit and restricted obstruction certificates passed.', flush=True)


def finite_banks():
    scan = bank_scan(187, 6165)
    need('complete necessary offset interval including dangers', scan['interval'] == (-3141, 3026))
    need('first actual four-entrance payment', scan['hit'][0] == 6165)
    need('all one-step danger clocks', [r[0] for r in scan['danger']] == [24, 140, 153, 569, 662, 6164])
    need('original rank stays unpaid', scan['rank_above_original'])
    window = scan['closed_danger_free_window']
    need('exact closed contracting window',
         (window['start'], window['end'], window['odd'], window['length']) == (663, 6163, 2686, 5500))
    need('strict contraction is exact', 3**2686 < 2**5500)
    expected = {0: 226, 1: None, 37: None, 61: 256, 68: 31, 85: None,
                150: 364, 155: 208, 187: None, 199: None, FIXED: 2941, 1591: 68}
    for j, hit in expected.items():
        row = adjacent.test(j, 7000)
        need(f'adjacent donor finite first-hit certificate j={j}', row['hit'] == hit)
    for j, end, paid in ((FIXED, 121, 121), (0, 226, 61), (37, 129, 129), (68, 54, 54)):
        row = forcing.test(j, end)
        need('bounded suffix test retains all unpaid clocks',
             row['paid'] == paid and row['first_forcing'] is None and row['tested_clocks'] == paid)
    print('Complete finite banks and bounded suffix witnesses passed.', flush=True)


def finite_words_and_heads():
    rows = json.loads((ASSETS/'finite_words.json').read_text())
    need('nine finite words', len(rows) == 9)
    for row in rows:
        word = list(map(int, row['word']))
        need('finite test horizon', len(word) == 1500)
        j = int(row['positive_j'])
        need('positive original independently lifted and frozen', j == lift(word))
        need('actual four-entrance bank unpaid on this fixed prefix', bank_scan(j, 1500)['hit'] is None)
        o = 0
        for t, bit in enumerate(word, 1):
            o += bit
            need('every finite prefix expands', 3**o >= 1 << t)
        need('odd count and both run bounds', o == row['odd'] and
             max(map(len, row['word'].split('0'))) == row['longest_odd'] <= 4 and
             max(map(len, row['word'].split('1'))) == row['longest_even'] <= 4)
    retained = json.loads((ASSETS/'halved_heads.json').read_text())
    need('binary division entrance input domain', [r['s'] for r in retained] == list(range(30)))
    for cycle in halved.CYCLES:
        need('exact integer germ cycle', [halved.native(F(x)) for x in cycle] == cycle[1:]+cycle[:1])
    for row in retained:
        need('finite binary-division entrance trace', halved.germ(row['s']) == row)
    traces = [offsets.scan(c) for c in range(1, 512, 2)]
    need('all fixed-offset traces resolved', all(not r.get('open_germ', False) for r in traces))
    need('exact negative-five terminal pairs in this finite range',
         {(r['d'], r['terminal_c']) for r in traces if 'd' in r} ==
         {(-6, 5), (-6, 7), (-6, 10), (-5, 5), (-5, 7), (-5, 10), (-4, 10), (-1, 10)})
    print('Finite positive lifts and the specified finite entrance scans passed.', flush=True)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    entrances_and_guards()
    compact_and_blocked()
    data = algebra()
    need('literal transport and positive controls exercised', data['native_checks'] == 5376)
    for multiplier, sign in ((3, -1), (5, 1)):
        need('entrance prefix is not native in either control',
             native(7, multiplier, sign) % 2 == native(11, multiplier, sign) % 2 == 0)
    finite_banks()
    finite_words_and_heads()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
