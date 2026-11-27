"""Exact finite evidence for L4300--L4307 and their scope analysis.

Run from the repository root with uv run --no-sync python <this path>.
The default checks all declared inputs; no reduced mode is provided.
Expected runtime: several minutes, one CPU thread, less than 3 GiB.
Integer/Fraction checks establish the stated finite equalities and witnesses.
The infinite results use the separate written arguments, not extrapolation.
"""

from itertools import product
from math import gcd, log2
from pathlib import Path
import json
import sys

from tools import evidence_parser
from util import content, extensions, fixtures, formal, neutral_tail, occurrence
from util import scope_checks, seed_lattice, synthesis
from util.checks import checker, require

EVIDENCE = Path(__file__).resolve().parent


def load(name):
    return json.loads((EVIDENCE / 'assets' / name).read_text())


def retained_prefixes():
    result = {}
    for selector, rows in load('crosslevel_slow.json').items():
        stages = fixtures.growing.make_slow(34**2 + 40, selector)
        result[selector] = fixtures.growing.certificates(
            stages, [(row['start'], row['end']) for row in rows], 'cross_level')
    params = fixtures.contact.prefix_test(4)['parameters']
    stages = [fixtures.growing.local_stage([j+8, j+9, j+10, j+8+c], e)
              for j, (c, e) in enumerate(params)]
    rows = load('crosslevel_distinct.json')['distinct_tail']
    result['distinct_tail'] = fixtures.growing.certificates(
        stages, [(row['start'], row['end']) for row in rows], 'cross_level')
    require([len(result[k]) for k in ('de_bruijn', 'thue_morse', 'distinct_tail')]
            == [39, 39, 72], 'all 150 full original-prefix certificates')
    return result


def nonliteral_witness():
    row = load('nonliteral_witness.json')
    tape, seed = row['tape'], row['seed_z']
    require(tape == '1'*9 + '1'*16 + '00010110100010000' + '0',
            'specified nonliteral witness word')
    z = seed
    values = [z]
    for bit in tape:
        require((z % 2 == 0) == (bit == '1'), 'positive witness branch')
        z = 3*z//2 if bit == '1' else (z+1)//2
        require(z >= 2, 'positive witness state')
        values.append(z)
    t, s = row['t'], row['s']
    ap, bp, ep, *_ = content.word_data(tape[:t])
    a, b, e, a_local, g, *_ = content.word_data(tape[t:s])
    raw_a, raw_b = a_local*ap, a_local*ep + bp*e
    full_g = gcd(raw_a, raw_b)
    require(full_g == g*3**9 and g == 1, 'nonliteral complete content')
    A, B = raw_a//full_g, raw_b//full_g
    require([A, B] == [row['A'], row['B']], 'nonliteral primitive pair')
    require(A+B == row['height'] and gcd(A, B) == 1, 'primitive height')
    value = A*seed+B
    require(value*full_g == (1 << s)*(values[s]-values[t]), 'same-seed identity')
    require(value > 0 and (value & -value).bit_length()-1 == row['precision'] == 42,
            'exact nonzero mismatch precision')
    require(values[t] == row['start_value'] and values[s] == row['end_value'],
            'retained endpoint values')
    require(seed == row['seed_x']+1, 'shifted positive seed')
    return row


def lattice_checks():
    count = 0
    for M in range(1, 7):
        n = 1 << M
        for r in range(n):
            h, _, _ = seed_lattice.cone_minimum(r, n)
            brute = min(a+b for a in range(n+1) for b in range(n+1-a)
                        if a+b and (a*r+b) % n == 0)
            require(h == brute, 'independent brute-force cone minimum')
            count += 1
    require(count == 126, 'exhaustive cone count')
    modules = []
    for base, sign, seed in ((3, 1, 28), (3, -1, 4), (5, 1, 4)):
        tape = seed_lattice.literal_tape(seed, 160, base, sign)
        for M in (12, 24, 48, 96, 160):
            row = seed_lattice.adjacent_module(tape[:M], base, sign)
            require(row['residue'] == seed % (1 << M), 'same integer seed residue')
            row.update(base=base, sign=sign, seed=seed)
            modules.append(row)
    rational_rows = []
    for p, q in ((28, 1), (17, 5), (1, 7), (-8, 11), (0, 1)):
        for M in (16, 32, 64, 128):
            n = 1 << M
            r = p*pow(q, -1, n) % n
            h, A, B = seed_lattice.cone_minimum(r, n)
            if p > 0:
                require(n <= max(p, q)*h <= n+max(p, q)**2,
                        'positive rational cone bounds')
            else:
                require(h <= q-p, 'nonpositive rational null form')
            if q == 1 and p > 0 and n > p*p:
                require(h == n//p+n%p, 'exact positive integer cone minimum')
            rational_rows.append(dict(p=p, q=q, M=M, height=h, A=A, B=B))
    formal_rows = []
    for M in (32, 64, 128, 256, 512, 1024):
        tape = ''.join('1' if i.bit_count() % 2 else '0' for i in range(M))
        row = seed_lattice.adjacent_module(tape)
        h, A, B = seed_lattice.cone_minimum(row['residue'], 1 << M)
        formal_rows.append(dict(M=M, height=h, A=A, B=B, surplus=M-log2(h)))
    return dict(exhaustive=count, modules=modules, rational=rational_rows,
                formal=formal_rows)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    result = {}
    result['content'] = content.all_content_checks()
    require(result['content']['pairs'] == 44200, 'declared all-prime coverage')
    print('All-prime concatenations and control maps checked.', flush=True)

    direct = 0
    for length in range(1, 8):
        for bits in product('01', repeat=length):
            word = ''.join(bits)
            if '1' in word:
                formal.direct_check(word)
                direct += 1
    require(direct == 247, 'direct symbolic gcd coverage')
    result['formal'] = formal.retained()
    result['crossing_content'] = scope_checks.retained_content()
    for key, count, maximum, inherited in (
            ('de_bruijn', 39, 11, 1), ('thue_morse', 39, 31, 5),
            ('distinct_tail', 72, 43, 1)):
        rows = result['crossing_content'][key]
        require(len(rows) == count, 'retained crossing coverage: '+key)
        require(max(row['new'] for row in rows) == maximum, 'new content: '+key)
        require(max(row['inherited'] for row in rows) == inherited,
                'inherited content: '+key)
        rows = result['formal'][key]
        forms = [row['uv'] for row in rows] if key != 'distinct_tail' else rows
        require(len(forms) == count and all(not row['factors'] for row in forms),
                'complete trivial formal gcd: '+key)
    result['repeated_formal'] = [formal.formal('110'*i+'101'*i) for i in (1, 2, 4, 8, 16)]
    print('Formal gcd and all 150 cross-level numerical contents checked.', flush=True)

    result['full_prefix'] = retained_prefixes()
    print('All 150 complete pullbacks and nonzero first mismatches checked.', flush=True)
    result['signed'] = content.all_signed_checks()
    result['dips'] = content.all_dip_checks()
    require(result['signed']['pairs'] == 3909, 'signed-height coverage')
    require(result['dips']['near_balance_cases'] == 1663, 'dip coverage')
    result['balanced_dips'] = scope_checks.balanced_dips()
    result['split_proxy'] = scope_checks.split_test()
    require(result['split_proxy']['splits'] == 764097, 'split-proxy coverage')
    result['critical'] = scope_checks.critical_mechanical()
    print('Signed heights, near-cycle bounds and exact failure fixtures checked.', flush=True)

    result['nonliteral'] = nonliteral_witness()
    result['synthesis'] = [synthesis.shortest(r) for r in range(1, 11)]
    require([row['length'] for row in result['synthesis']]
            == [2, 6, 9, 10, 12, 15, 16, 17, 17, 19], 'finite residue synthesis')
    result['no_suffix'] = occurrence.no_suffix_contact()
    result['fibonacci'] = occurrence.fibonacci_supply()
    result['high_complexity'] = occurrence.high_complexity()
    result['unit_gap'] = neutral_tail.unit_gap_contact()
    require(result['unit_gap'] == 270, 'unit-gap separation coverage')
    result['neutral_tail'] = [neutral_tail.test(p) for p in
                              ('110', '110110', '1110110', '110'*3, '110'*4)]
    saved = load('neutral_tail_fixtures.json')
    for got, expected in zip(result['neutral_tail'], saved['neutral_tail'], strict=True):
        for key in ('prefix', 't', 'odd_count', 'neutral_zeros', 's',
                    'backward_contact', 'literal_suffix_ones', 'forward_contact'):
            require(got[key] == expected[key], 'retained neutral-tail '+key)
        if 'seed_z' in expected:
            for key in ('filler', 'A', 'B', 'g', 'seed_z', 'z_t', 'z_s', 'height',
                        'precision', 'reconstruction_height', 'reconstruction_A',
                        'reconstruction_B', 'pd_t', 'pd_s'):
                require(got[key] == expected[key], 'exact neutral-tail fixture '+key)
    result['control_contacts'] = neutral_tail.controls()
    require(result['control_contacts'] == saved['controls'], 'retained signed/quinary contacts')
    print('Literal positive witnesses, neutral tails, pd endpoints and controls checked.', flush=True)

    result['lattice'] = lattice_checks()
    print('Two-return modules and exact cone minima checked.', flush=True)
    result['extensions'] = extensions.run(load('three_return_witnesses.json'))
    print('Suffix content, three-return lattices and integer-operation controls checked.',
          flush=True)
    destination = EVIDENCE / 'output'
    destination.mkdir(exist_ok=True)
    (destination / 'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
