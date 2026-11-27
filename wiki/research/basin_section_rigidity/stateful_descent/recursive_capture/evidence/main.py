"""Exact author evidence for L5847--L5852 and the recursive-capture probes.

From the repository root: uv run --no-sync python <this path>.
Uses exact Python integers/Fractions and the retained L5843 decoder.
Default coverage is full; typical runtime is seconds to a few minutes.
The catalogue assets are regenerated and each rule is replayed. This checks
finite domains and literal witnesses, not universal convergence or coverage.
No network, private runtime input, Lean build or convergence oracle is used.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import importlib.util
import json
import runpy
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def run(name, args=()):
    old = sys.argv
    stream = StringIO()
    try:
        sys.argv = [str(HERE/'util'/f'{name}.py'), *map(str,args)]
        with redirect_stdout(stream):
            runpy.run_path(sys.argv[0], run_name='__main__')
    finally:
        sys.argv = old
    content = stream.getvalue().lstrip()
    rows = []
    decoder = json.JSONDecoder()
    while content:
        row, end = decoder.raw_decode(content)
        rows.append(row)
        content = content[end:].lstrip()
    return rows


def load_mixed():
    spec = importlib.util.spec_from_file_location('mixed', HERE/'util/mixed.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def section(name, check):
    if name == 'packets':
        row = run('packets')[0]
        check.check('complete residue permutations through three to the seventh',
                    row['phi_permutation_checked_through_modulus'] == 2187)
        check.check('two literal packet families checked through parameter fourteen',
                    len(row['literal_supplier_rows']) == 15 and
                    row['synchronized_macro_s_checked'] == list(range(15)))
    elif name == 'runs':
        row = run('runs')[0]
        check.check('sharp heights and independent reserve comparisons',
                    row['sharp_height_tests'] == 1001 and
                    row['complete_query_comparisons'] == 21140)
        check.check('packet inverse equality retains original', row['packet_equality_checks'] == 160)
        check.check('eight-run minimal fixture', row['fixtures'][2]['minimum_V_runs'] == 8)
    elif name == 'family':
        row = run('family')[0]
        check.check('literal arbitrary-parameter and delayed-stem fixtures',
                    row['literal_family_samples'] == 297 and
                    row['original_preserving_packet_lifts'] == 120 and
                    row['delayed_stem_samples'] == 26)
        check.check('earlier original defeats the a5 delayed extension',
                    row['a5_rejected_delayed_stem'] == dict(a=5,
                        earlier_original=173237305507, packet_source=219253464783,
                        endpoint=184995110911))
    elif name == 'single':
        row = run('single')[0]
        witness = json.loads((HERE/'assets/height_component.json').read_text())
        check.check('exact closed height component', row['closed_component'] == witness and
                    len(witness['vertices']) == 39 and min(witness['vertices']) == 13)
        check.check('complete one-run comparisons', row['comparisons'] == 15000)
        check.check('all requested packet queries fail in the restricted language',
                    all(r['packet_exit_paid'] == [] and r['packet_exit_unpaid'] == list(range(1,81))
                        for r in row['packet_families']))
        check.check('retained large merge and odd-run count', row['required_merge'] ==
                    dict(original=135135, forward=117, owner=84717,
                         owner_forward=3, vertex=142961, odd_runs=28))
    elif name == 'guards':
        check.check('all short relative guards and 81 retracing words', load_mixed().guards() == 1600)
    elif name == 'resets':
        for B in (16,20):
            rows = run('resets',[B])
            expected = json.loads((HERE/'assets'/f'reset_cover_{B}.json').read_text())
            check.check(f'every stored reset cylinder regenerated at depth {B}', rows == expected)
            check.check(f'all reset rules replayed at depth {B}', all(
                r['literal_rule_replays'] == r['unique_rules'] for r in rows))
    elif name == 'mixed':
        row = run('mixed')[0]
        check.check('complete no-adjacent-u finite domain', row['no_adjacent_u_prefixes'] == 28655)
        check.check('93 literal counterexample instances', row['literal_counterexamples'] == 93)
        check.check('relative guard comparison domain', row['relative_guard_pairs'] == 1600)
    elif name == 'rough':
        row = run('rough')[-1]
        check.check('finite first-return domain fully completed', row['tested'] == 50598 and
                    row['same_unit_returns'] == 1126 and row['unresolved'] == [])
        check.check('exact exceptional first returns',
                    {(r['n'],r['end'],r['deltaW']) for r in row['nondecreasing']} ==
                    {(3,5,1),(7,17,2),(15,45,3),(51,125,3)})
    elif name == 'controls':
        M = load_mixed()
        from fractions import Fraction as F
        check.check('literal plus guard distinguishes native basins', M.inverse('UV',F(6),True) == 5)
        check.check('increasing guarded heads are rejected',
                    M.inverse('UUUV',F(135),True) == 213 and
                    M.inverse('UUUUUVV',F(1215),True) == 2275)
        check.check('inverse then forward cancellation preserves the original',
                    M.inverse('U',F(3),True) == 4 and M.S(4) == 3)
        def basin(start,a,b):
            x=start
            seen={}
            trail=[]
            for _ in range(10000):
                if x in seen:
                    return min(trail[seen[x]:])
                seen[x]=len(trail)
                trail.append(x)
                x=(a*x+b)//2 if x%2 else x//2
            raise RuntimeError('native orbit unresolved, never assigned terminal')
        check.check('completed native control basins',
                    [basin(x,3,-1) for x in (20,17)] == [5,17] and
                    [basin(x,5,1) for x in (20,17)] == [13,17])
    else:
        raise ValueError(name)


def main():
    names = ['packets','runs','family','single','guards','resets','mixed','rough','controls']
    parser = evidence_parser(__doc__)
    parser.add_argument('--section', choices=['all',*names], default='all')
    args = parser.parse_args()
    checker = Checker()
    for name in names if args.section == 'all' else [args.section]:
        print('Checking '+name, flush=True)
        try:
            section(name,checker)
        except Exception as error:
            checker.check(name+' completed all obligations',False,str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
