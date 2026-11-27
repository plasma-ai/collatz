"""Exact evidence for L5842--L5846; no test proves universal capture.

Run from the repository root with uv run --no-sync python <this path>.
Python integer/Fraction arithmetic is exact. The fixed-row section also
requires a C compiler with unsigned __int128; its certified domain prevents
overflow. Default coverage includes the full 2,393,449,200-start census
(several minutes, depending on hardware). --quick explicitly omits that census.
Other sections take seconds to about one minute. Matveev's stated corollary
is an imported premise, not checked by execution. Inputs live in assets/;
outputs and compiled executables go only to ignored output/.
"""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
UTIL = HERE / 'util'
OUTPUT = HERE / 'output'


def run(name, arguments=()):
    stream = StringIO()
    old = sys.argv
    try:
        sys.argv = [str(UTIL / (name + '.py')), *map(str, arguments)]
        with redirect_stdout(stream):
            runpy.run_path(sys.argv[0], run_name='__main__')
    finally:
        sys.argv = old
    content = stream.getvalue()
    (OUTPUT / (name + '.txt')).write_text(content)
    decoder = json.JSONDecoder()
    objects = []
    while content.strip():
        content = content.lstrip()
        obj, end = decoder.raw_decode(content)
        objects.append(obj)
        content = content[end:]
    return objects


def section(name, check, quick):
    if name == 'bounds':
        bounds = run('certified_bounds')[0]
        check.check('complete reduced two-row box', bounds['two_rows'] ==
                    {'Q': 41, 'K0_max': 8, 't_max': 5})
        check.check('ten-row sufficient strict bound',
                    bounds['fixed_rows'][-1]['strict_integer_bound'] == 2393449104)
        rows = run('first_tests')[0]['two_rows']
        check.check('genuine two-row first returns',
                    {r['x'] for r in rows if r['w1'] > r['w']} == {7, 33, 42, 78, 186})
        compiler = shutil.which('cc')
        check.check('C compiler available', compiler is not None)
        if compiler is None:
            return
        binary = OUTPUT / 'census'
        subprocess.run([compiler, '-O3', '-std=c11', str(UTIL/'census.c'), '-o', str(binary)], check=True)
        limit = 100000 if quick else 2393449200
        result = subprocess.run([str(binary), str(limit), '10'], check=True,
                                text=True, capture_output=True).stdout
        (OUTPUT / 'census.txt').write_text(result)
        check.check('four explicit nondecreasing exceptions',
                    {int(x) for x in re.findall(r'INC x0=(\d+)', result)} == {3, 7, 15, 51})
        if not quick:
            check.check('full census counts by row',
                        [int(x) for x in re.findall(r'same-unit first returns=(\d+)', result)] ==
                        [5, 5, 5, 8, 1, 2, 1, 0, 3, 1])
        else:
            print('REDUCED COVERAGE: census only x < 100000; no full fixed-row verification.')
    elif name == 'compiler':
        row = run('verify_compiler')[0]
        check.check('literal compiler inputs and all calibration fixtures',
                    row['literal_certificates'] == 1250 and
                    row['native_controls'] == {'minus': [5, 17], 'five': [13, 17]})
        candidates = run('long_odd_compiler', [5])[0]['candidates']
        check.check('short tails with actual infinite guards',
                    {r['g'] for r in candidates} == {'uoppu', 'poppu'})
    elif name == 'decoder':
        row = run('zero_decoder')[0]
        check.check('decoder comparison domains', row == dict(
            generated_shadow_spectra=6560, decoded_witnesses=15544,
            random_long_word_reversals=1000, arbitrary_odd_numerator_spectra=3644,
            cycle_head_queries=24200))
    elif name == 'normal_form':
        rows = run('normal_form')
        check.check('complete eventual fixed-tail comparisons', rows[0] == dict(
            eventual_fixed_tail_comparisons=1456, nonempty_comparisons=128,
            largest_tested_cutoff=78))
        check.check('a genuine missing residual excess', 7 in rows[1]['finisher_holes_through_64'])
    elif name == 'repairs':
        row = run('verify_repairs')[0]
        check.check('three full-head families, 63 literal inputs',
                    row['independent_literal_certificates'] == 63 and
                    [r['h'] for r in row['packet_families']] == [12, 35, 48])
        check.check('two full heads outside zero factorization at these prefixes',
                    all(not r['generalized_zero_head_factorizations'] for r in
                        row['packet_families'] if r['h'] in (12, 48)))
    elif name == 'obstructions':
        run('asynchronous_repair')
        rows = run('terminal_complement')[0]
        check.check('all-tail obstruction at three completed inputs',
                    all(r['no_compiler_at_any_literal_prefix'] for r in rows[:3]))
        row = run('recursive_heads')[0]
        check.check('greedy and contracting-run tests',
                    row['tested'] == 6560 and row['absorbed_p_extensions'] == 658)
        run('two_run_heads')
    elif name == 'catalogue':
        row = run('verify_catalogue')[0]
        check.check('finite disjoint guard union', row['checked_classes'] == 524 and
                    row['dyadic_measure'] == '5669/65536')
    elif name == 'adaptive':
        earlier = run('adaptive_decode', [512, 1, 128])
        complete = run('full_cycle_repair', [512, 1, 128])
        check.check('bounded adaptive zero-head captures',
                    sum('g' in r for r in earlier) == 94)
        check.check('bounded full-head captures', sum('g' in r for r in complete) == 97)
        retained = json.loads((HERE / 'assets/full_cycle_512_1_128.json').read_text())
        check.check('retained full-head certificates regenerated exactly', complete == retained)
    elif name == 'precision':
        run('verify_guards')
        rows = run('verify_large_complement')
        check.check('actual integer precision crossings',
                    [r['original_bits'] for r in rows] == [1572865, 3145729])
    else:
        raise ValueError(name)


def main():
    parser = evidence_parser(__doc__)
    choices = ['bounds', 'compiler', 'decoder', 'normal_form', 'repairs',
               'obstructions', 'catalogue', 'adaptive', 'precision']
    parser.add_argument('--section', choices=['all', *choices], default='all')
    # evidence_parser provides the conventional --quick flag.
    args = parser.parse_args()
    OUTPUT.mkdir(exist_ok=True)
    checker = Checker()
    for name in choices if args.section == 'all' else [args.section]:
        print('Checking ' + name, flush=True)
        try:
            section(name, checker, args.quick)
            checker.check(name + ' completed without an unresolved obligation', True)
        except Exception as error:
            checker.check(name + ' completed without an unresolved obligation', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
