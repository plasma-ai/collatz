"""Exact author evidence for variable-run capture, L5853--L5857.

Run from the repository root with uv run --no-sync python followed by this
file's repository-relative path. Default: every listed section, exact Python
integers and Fractions, usually several minutes, no external services.
The shared finite decoder implements L5843; direct word enumerations provide
separate comparisons. Infinite assertions also require the written reductions.
The programs never infer convergence, complete coverage, or outer termination
from their finite domains. Output is disposable; accepted inputs are in assets.
"""
from contextlib import redirect_stdout
from fractions import Fraction
import gzip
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


def cover_input():
    data = json.loads(gzip.decompress((HERE / 'assets/power_cover.json.gz').read_bytes()))
    (OUT / 'power_exponent_cover_16.json').write_text(json.dumps(data))
    return data


def compiler(check):
    run('compiler_validation')
    row = read('compiler_validation')
    check.check('separate reduced-word comparison and literal zero-head replays',
                row['reduced_words'] == 6483 and row['center_queries'] == 5072
                and row['E3_literal_replays'] == 216)
    suffixes = ['p', 'u', 'uu', 'uop', 'uou', 'uoop', 'uoou', 'uoppu']
    run('eventual_heads', *suffixes)
    run('eventual_validate')
    row = read('eventual_validate')
    check.check('all eight compiled suffixes match complete finite queries',
                row['decoder_queries'] == 2048 and row['direct_word_queries'] == 49
                and row['direct_words'] == 76459)
    for suffix in suffixes[1:-1]:
        row = read('eventual_heads_' + suffix)
        check.check('completed recursion has no paying family or exception at ' + suffix,
                    row['families'] == [] and row['finite_paying_heads'] == [])
    run('monomial_table', *range(-1, -9, -1))
    for d, count in zip(range(-1, -9, -1), [1, 1, 2, 0, 1, 1, 0, 1]):
        check.check(f'complete finishing-family count at deficit {d}',
                    len(read(f'monomial_table_{d}')['families']) == count)
    run('monomial_validate')
    row = read('monomial_validate')
    check.check('unbounded finishing compiler agrees with separate finite constructions',
                row['decoder_queries'] == 1288 and row['direct_word_queries'] == 60
                and row['direct_words'] == 76459)
    run('monomial_finish')
    check.check('all remaining nonnegative-deficit pattern inequalities checked',
                len(read('monomial_finish')['rational_cases']) == 24)


def families(check):
    run('run_interchange')
    run('literal_interchanges')
    row = read('literal_interchanges')
    check.check('all 36 earlier-original replays completed', row['literal_replays'] == 36)
    counterexample = row['failed_complementary_rank']
    check.check('complementary reset returns exactly the unchanged original',
                counterexample['back'] == counterexample['n'] < counterexample['up'])
    run('offset_match')
    run('power_exponent_cover', 16)
    generated = read('power_exponent_cover_16')
    generated.pop('seconds', None)
    generated.pop('cache_entries', None)
    retained = json.loads(gzip.decompress((HERE / 'assets/power_cover.json.gz').read_bytes()))
    check.check('every retained cylinder is regenerated from exact offsets', generated == retained)
    run('verify_power_cover')
    row = read('verify_power_cover')
    check.check('separate arithmetic replay checks every retained cylinder',
                row['checked_cylinders'] == 8859 and row['missing'] == 7525
                and row['safe_h_min'] == 14 and not row['global_coverage'])
    run('audit')


def reserve(check):
    run('reserve9')
    row = read('reserve9')
    check.check('all exceptional potential edges checked exactly',
                len(row['exceptional_edges']) == 23 and len(row['exceptions']) == 13)


def guards(check):
    cover_input()
    run('inverse_price', 12)
    run('mixed_guard')
    row = read('mixed_guard')
    check.check('literal ternary supplier and complete ordinary h congruence',
                row['h_class'] == 32101 and row['h_period'] == 39366
                and row['n_residue'] == 155176 and len(row['literal_replays']) == 6)
    check.check('completed smaller orbits show 61 is a reverse minimum',
                row['owners_of_61_below_61'] == [])
    check.check('all obstruction lifts through 32 and mixed witness checked',
                len(row['obstruction_lifts']) == 30
                and row['obstruction_lifts'][-1]['mixed_h'] == 696308463521251329)


def repairs(check):
    run('second_run')
    run('second_run_replay')
    row = read('second_run_replay')
    check.check('four separated second-run identities replayed without a positive gain',
                len(row['nontrivial_uniform_examples']) == 4 and not row['positive_inner_gain'])


def probes(check):
    run('return_scan')
    row = read('return_scan')
    check.check('rough-unit finite domain completed with exact scope',
                row['tested'] == 155184 and row['same_unit'] == 1472
                and row['counterexamples'] == [] and row['unresolved'] == []
                and row['max_time'][0] == 924)
    run('center_scan')
    rows = read('center_scan')['rows']
    check.check('all 122 known-center starts resolve within forty later steps',
                len(rows) == 122 and max(r['tail_time'] for r in rows) == 40
                and all(r['successes'] or r['first_descent'] is not None for r in rows))
    run('mixed_candidates')
    row = read('mixed_candidates')
    check.check('restricted mixed-word domain, without extending its absence scope',
                row['checked'] == row['total'] == 444 and row['counterexamples'] == [])
    run('hazard_first_test')
    run('two_run', 128)
    rows = read('two_run_128')['rows']
    check.check('two-run finite query domain has no paying head',
                len(rows) == 32768 and all(Fraction(r['price']) >= 1 for r in rows))
    run('offset_match')
    run('parametric_suffix')
    guards(check)
    run('joint_stress')
    rows = read('joint_stress')
    retained = json.loads((HERE / 'assets/joint_stress.json').read_text())
    check.check('all retained joint stress witnesses and heads regenerated', rows == retained)
    check.check('finite joint supplier certifies three, leaves 27 unclassified',
                len(rows) == 30 and sum(r['certificate'] is not None for r in rows) == 3)
    check.check('final complete zero-head deficit spectrum',
                {r['d'] for r in rows[-1]['final_zero_heads']} == {0, 1, 2, 3})


def main():
    sections = dict(compiler=compiler, families=families, reserve=reserve,
                    guards=guards, repairs=repairs, probes=probes)
    parser = evidence_parser(__doc__)
    parser.add_argument('--section', choices=['all', *sections], default='all')
    args = parser.parse_args()
    check = Checker()
    selected = sections if args.section == 'all' else {args.section: sections[args.section]}
    for name, function in selected.items():
        print('Checking ' + name, flush=True)
        try:
            function(check)
        except Exception as error:
            check.check(name + ' completed all obligations', False, repr(error))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
