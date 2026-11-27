"""Exact author evidence for packet interfaces, L5858--L5866.

From the repository root:
uv run --no-sync python wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/evidence/main.py

Default: all claim-check domains listed in finite_domains.md, normally a few minutes.
Exact Python integers and Fractions; no external services or unproved orbit
oracle. The only retained external input is the sibling variable_runs owner's
assets/joint_stress.json. Every other fixture is explicit in these procedures.
Outputs are disposable. Infinite statements also require their written proofs.
Separate arithmetic routes are author checks, not independent verification.
"""

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import runpy
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(HERE / 'util'))


def run(name, *arguments):
    old = sys.argv
    try:
        sys.argv = [str(HERE / 'util' / (name + '.py')), *map(str, arguments)]
        with redirect_stdout(StringIO()):
            runpy.run_path(sys.argv[0], run_name='__main__')
    finally:
        sys.argv = old


def read(name):
    return json.loads((OUT / (name + '.json')).read_text())


def decoder(check):
    run('symbolic_decoder')
    row = read('symbolic_decoder')
    check.check(
        'all symbolic outputs agree with the complete finite decoder',
        row['complete_fixed_count_comparisons'] == 1161,
    )
    run('decoder_independent')
    row = read('decoder_independent')
    check.check(
        'direct enumeration covers forty full queries and all words through cost18',
        row['direct_word_nodes'] == 349525
        and row['binary_cost'] == 18
        and row['complete_query_comparisons'] == 40,
    )
    check.check(
        'all fixed-seed literal certificates retain their original and exact guard',
        row['random_suffixes'] == 120 and len(row['literal_certificates']) == 185,
    )


def companion(check):
    run('smooth_obstruction')
    row = read('smooth_obstruction')
    expected = {0, 1, 3, 5, 6, 9, 13, 15, 21, 24, 29, 33, 45, 51}
    check.check(
        'all possible smaller smooth owners completed with nonzero invariant mismatch',
        {r['n'] for r in row['owners']} == expected
        and len(row['owners']) == len(expected)
        and all(r['necessary_gap'] != 0 for r in row['owners'])
        and row['same_center_candidates'] == [],
    )
    original = row['original']
    check.check(
        'literal completed path of61 fixes the invariant',
        original['word'] == 'ououpoouopuopooupop'
        and (original['a'], original['b'], original['I']) == (14, 29, 1),
    )


def suppliers(check):
    run('deep_guard_supplier')
    rows = read('deep_guard_supplier')
    check.check(
        'all ten unbounded-depth family fixtures replay their guards',
        [r['E'] for r in rows] == [3, 5, 9, 13, 20, 23, 27, 32, 48, 64]
        and all(len(r['word']) <= 7 * r['E'] and r['F'] <= 6 * r['E'] for r in rows),
    )
    r = next(r for r in rows if r['E'] == 32)
    check.check(
        'the depth32 certificate is the stated new original, not the fixed stress original',
        r['F'] == 71
        and r['e'] == 112
        and r['c'] == -4451282779052623612273104946505611
        and r['head_h'] == 3690067633884387947053027821439631361
        and r['h_period'] == 4556855532645474488439370157781172224,
    )
    run('delayed_deep_guard')
    delayed = read('delayed_deep_guard')
    check.check(
        'all fifty delayed-stem certificates compare with their earlier original',
        [r['E'] for r in delayed] == [5, 8, 16, 32, 64]
        and all(len(r['tests']) == 10 for r in delayed)
        and all({t['r'] for t in r['tests']} == {1, 2, 7, 32, 64} for r in delayed),
    )


def coupled(check):
    run('coupled_runs')
    rows = read('coupled_runs')['summary']
    check.check(
        'complete two-run finite grid has exactly the stated paying pairs',
        len(rows) == 7
        and all(r['total'] == 2304 for r in rows)
        and {r['B']: r['paid'] for r in rows}
        == dict(p=0, u=0, up=0, uu=0, uop=0, upu=0, uoppu=189),
    )
    run('coupled_suffix')
    row = read('coupled_suffix')
    check.check(
        'the separate fixed-run suffix enumeration exhausts its stated domain',
        row['checked'] == 43690
        and row['complete_suffix_enumeration']
        and row['paying_suffixes_seen'] == 0,
    )
    expected = dict(
        p=(25, 11), u=(13, 3), up=(34, 21), uu=(25, 10), uop=(33, 20), uoppu=(61, 52)
    )
    run('two_scale_bound', *expected)
    for suffix, bounds in expected.items():
        row = read('two_scale_bound_' + suffix)
        check.check(
            'completed exceptional-strip recursion at ' + suffix,
            (row.get('K'), row.get('L')) == bounds
            and row['zero_zero'] == 0
            and len(row['outside_strip_regression']) == 9,
        )


def packet(check):
    run('packet_budget')
    row = read('packet_budget')
    check.check(
        'all144 packet-budget queries exhaust without capture',
        len(row['packet_queries']) == 144
        and all(r['answer']['status'] == 'exhausted' for r in row['packet_queries']),
    )
    check.check(
        'all192 one-extra queries completed, with65 direct-V captures',
        len(row['one_extra_queries']) == 192
        and len(row['one_extra_division']) == 65
        and all(
            r['answer']['word'] == 'UV' * r['t'] + 'V'
            for r in row['one_extra_division']
        ),
    )
    run('transfer_checks')
    row = read('transfer_checks')
    check.check(
        'exact square comparisons cover ordinary sources and65 exceptional levels',
        row['potential_sources'] == 100064 and row['potential_edges'] == 166773,
    )
    check.check(
        'all finite native classifications and72 trit-lift queries completed',
        row['transfer_count'] == 2834
        and len(row['packet_queries']) == 72
        and all(r['answer']['status'] == 'exhausted' for r in row['packet_queries']),
    )
    check.check(
        'completed small positive orbits give the full reference union',
        row['small_union'] == [0, 1, 2, 3, 4, 5, 6, 7, 8, 11, 17, 26],
    )


def guards(check):
    expected = {
        1: (1, 1),
        2: (4, 4),
        3: (12, 12),
        4: (37, 38),
        6: (337, 349),
        8: (3084, 3234),
    }
    run('transfer_suppliers', *expected)
    for depth, counts in expected.items():
        row = read('transfer_suppliers_' + str(depth))
        check.check(
            f'complete guarded slope-class comparison at extra depth{depth}',
            (row['direct_classes'], row['joint_classes']) == counts
            and row['modulus'] == 3**depth,
        )
    # Each parametric production is also checked directly on three packet lengths.
    from packet_budget import step

    for residue, modulus, word, numerator, constant in (
        (70, 81, 'PVVUVVV', 64, -25),
        (22, 729, 'PVVUUVVVV', 512, -329),
    ):
        for t in (1, 2, 17):
            binary = 8**t
            n = residue + modulus * ((-3 - residue) * pow(modulus, -1, binary) % binary)
            x = n
            for _ in range(2 * t):
                x = step(x)
            meeting = x
            inverse = 'UV' * (t - 1) + word
            for letter in inverse:
                if letter == 'P':
                    x = 4 * x + 2
                elif letter == 'U':
                    if x % 3:
                        raise ValueError('U guard in displayed supplier')
                    x = 4 * x // 3
                else:
                    if x % 3 != 2:
                        raise ValueError('V guard in displayed supplier')
                    x = (2 * x - 1) // 3
            end = x
            for _ in inverse:
                x = step(x)
            check.check(
                f'literal displayed supplier residue{residue}, packet{t}',
                modulus * end == numerator * n + constant
                and 0 <= end < n
                and x == meeting,
            )


def anchors(check):
    expected = {
        7: (26, 1, 0),
        13: (1538, 6, 0),
        22: (1538, 6, 3),
        61: (1538, 4, 0),
        70: (1538, 4, 20),
        163: (2186, 3, 0),
        207: (2186, 3, 1),
        450: (41750, 6, 1),
        693: (41750, 5, 1),
        936: (212822, 7, 1),
    }
    run('anchor_union', *expected)
    for anchor, values in expected.items():
        row = read('anchor_union_' + str(anchor))
        check.check(
            f'all-tail query and all input trajectories complete at anchor{anchor}',
            row['status'] == 'complete'
            and (row['max_union'], row['amax'], len(row['codes'])) == values
            and len(row['positive_paths']) == anchor + 2
            and all(path[-1] == 0 for path in row['positive_paths']),
        )
    run('certificate_replays')
    row = read('certificate_replays')
    check.check(
        'all81 anchor certificates and four delayed originals replay literally',
        len(row['anchor_certificate_replays']) == 81
        and len(row['delayed_original_preserved']) == 4,
    )
    check.check(
        'failed quotient terminal leaves require actual forward exits',
        [r['first_descent_clock'] for r in row['terminal_leaf_failures']] == [5, 9],
    )


def stress(check):
    run('joint_symbolic', 128)
    rows = read('joint_symbolic_128')['cases']
    check.check(
        'thirty retained inputs give precisely three paid rows on two originals',
        len(rows) == 30
        and len({r['h'] for r in rows}) == 14
        and sum(r['certificate'] is not None for r in rows) == 3
        and len({r['h'] for r in rows if r['certificate'] is not None}) == 2,
    )
    run('joint_symbolic', 512, 32)
    row = read('joint_symbolic_512_32')['cases'][0]
    check.check(
        'fixed stress original has no shared-companion supplier through cost511',
        row['h'] == 696308463521251329
        and row['checked_binary_cost'] == 511
        and row['count_queries'] == 175235
        and row['max_cutoff'] == 754
        and row['certificate'] is None,
    )
    run('transfer_stress', 40, 44, 48)
    for depth, visits in ((40, 531103), (44, 1195538), (48, 4035834)):
        row = read(f'transfer_stress_{depth}_10')
        check.check(
            f'all258 transfer queries at depth{depth} exhaust at the fixed original',
            row['h'] == 696308463521251329
            and len(row['queries']) == 258
            and all(
                r['answer']['status'] == 'exhausted_slope_tail' for r in row['queries']
            )
            and sum(r['answer']['visits'] for r in row['queries']) == visits,
        )


def controls(check):
    run('family_replay')
    row = read('family_replay')
    check.check(
        'elevated-join family replay includes five unbounded-parameter representatives',
        [r['r'] for r in row['power_family']] == [4, 16, 64, 256, 1024],
    )
    check.check(
        'native controls retain their distinct completed basins',
        row['controls'] == {'(3, -1)': [5, 17], '(5, 1)': [13, 17]},
    )
    run('extra_checks')
    row = read('extra_checks')
    check.check(
        'positive rational cycle and unchanged-original loops remain rejected',
        row['rational_positive_cycle']
        == ['135/13', '209/13', '320/13', '240/13', '180/13', '135/13']
        and row['unchanged_original_loops'] == [[3, 4, 3], [3, 5, 3]],
    )


def main():
    sections = dict(
        decoder=decoder,
        companion=companion,
        suppliers=suppliers,
        coupled=coupled,
        packet=packet,
        guards=guards,
        anchors=anchors,
        stress=stress,
        controls=controls,
    )
    parser = evidence_parser(__doc__)
    parser.add_argument('--section', choices=['all', *sections], default='all')
    args = parser.parse_args()
    check = Checker()
    selected = (
        sections if args.section == 'all' else {args.section: sections[args.section]}
    )
    for name, function in selected.items():
        print('Checking ' + name, flush=True)
        try:
            function(check)
        except Exception as error:
            check.check(name + ' completed every obligation', False, repr(error))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
