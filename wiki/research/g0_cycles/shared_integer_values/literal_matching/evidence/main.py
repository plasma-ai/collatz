"""Replay literal matching, native controls, failure witnesses and finite cells.

Python integers and fractions only. Default coverage includes the complete
small Boolean systems, the bounded graphs, the entire forward closure from
vertices below 2**20, and eight complete capped-path cells. --quick omits
those four searches but retains the exact counterexample constructors.
See the adjacent index for the mathematical scope and runtime.
"""
import json
import os
from fractions import Fraction
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from time import perf_counter

from tools import Checker, evidence_parser


CELLS = [(17, 27), (41, 65), (94, 149), (147, 233), (200, 317),
         (253, 401), (306, 485), (971, 1539)]


def validate(work, checker, quick):
    def read(name):
        return json.loads((work / (name + '.json')).read_text())

    bits = read('bit_transport')
    checker.check('428 small rational necklaces', bits['small_grid']['count'] == 428)
    exact = read('exact_checks')
    scan = exact['exact_seed_scan']
    checker.check('seven exact capped descending lifts', len(exact['survivors']) == 7)
    checker.check('nine native controls retain full forcing', len(exact['native_controls']) == 9)
    checker.check('50,000 exact odd starts; no capped nondecrease',
                  scan['seeds'] == 50000 and scan['max_steps'] == 129
                  and scan['uncapped_nondecreasing_positive_gap'] == 148
                  and scan['cap_failures'] == [])
    boundary = read('boundary_test')
    checker.check('four short-boundary counterexamples',
                  [(r['K'], r['E'], r['seed'], r['first_rejecting_bit']) for r in boundary]
                  == [(306, 485, 41, 62), (306, 485, 71, 53),
                      (971, 1539, 41, 62), (971, 1539, 71, 53)])
    first = boundary[0]
    checker.check('displayed short-boundary word and exact intervals',
                  first['prefix'] == [2, 1, 1, 1, 1, 2, 2, 1, 2, 1, 1, 2, 1, 1, 1, 2,
                                      3, 1, 1, 2, 1, 2, 1, 1, 1, 1, 1, 3, 1, 1, 1,
                                      4, 2, 2, 4, 3, 1, 1]
                  and first['suffix'] == [5, 2, 3, 3, 2, 2, 3, 2, 2, 2, 3]
                  and (first['middle_ones'], first['middle_twos'], first['b'], first['h'])
                  == (118, 139, 29, 11)
                  and 143790 < Fraction(first['bound']) < 143791
                  and 5361 < Fraction(first['fixed']) < 5362)
    floor = read('floor_cycle')
    checker.check('monotone domination uses a nonzero physical remainder',
                  floor['values'][0] == 27 and floor['remainder'][-1] == 52
                  and floor['dominating_zero_steps'] == 16)
    charges = read('modular_charge')
    checker.check('exhaustive small-state signed charges',
                  [(r['states'], r['initial_charge']) for r in charges[:3]]
                  == [(256, 2), (2048, 9), (2048, 19)])
    ranks = read('press_math')
    block = ranks['positive_gap_block']
    checker.check('eleven exact periodic-potential constructions',
                  len(ranks['periodic_potential']) == 11)
    checker.check('positive offset survives positive gap and all caps',
                  (block['seed'], block['target'], block['R'], block['K'], block['E'])
                  == (131071, 126113, 900, 17, 27)
                  and block['offset'] == '70026691/134217728')
    remainder = read('remainder_module')
    checker.check('complete cyclic boxes',
                  [r['box_size'] for r in remainder['boxes']] == [1, 1, 1, 4, 114]
                  and remainder['boxes'][-1]['positive'] == 110)
    checker.check('complete backward boxes preserve intermediate integers',
                  [[x['source'] for x in r['lifts']] for r in remainder['endpoint_lifts']]
                  == [[1573], [131071]])
    returns = read('return_witnesses')
    checker.check('six specified floor returns fail the mod-nine condition',
                  len(returns) == 6 and [r['R'] for r in returns] == [6, 24, 2, 20, 8, 2])
    if quick:
        return
    boolean = read('boolean_invariants')
    checker.check('minimal separator degrees and the terminating control',
                  [[t['degree'] for t in r['tests'] if t['separates']] for r in boolean]
                  == [[], [6], [10], [10]])
    graphs = read('floor_congruence')['graphs']
    checker.check('mod-3 repair fails on an actual matched floor return',
                  graphs[0]['K'] == 17 and graphs[0]['E'] == 27
                  and any(r == 6 for r in graphs[0]['remainder']))
    checker.check('bounded mod-9 and mod-27 graphs have no back edge',
                  all(r['found'] is False and r['nonpositive_back_cycles'] == 0
                      for r in graphs[1:])
                  and graphs[1]['vertices'] == 349524 and graphs[1]['edges'] == 545550)
    cells = read('cap_floor_transient')
    checker.check('all eight complete cells reject nondecreasing paths',
                  [(r['K'], r['E']) for r in cells] == CELLS
                  and all(not r['nondecreasing'] for r in cells)
                  and [r['source_bound'] for r in cells]
                  == [207, 1705, 4803, 9678, 18469, 39062, 143790, 477000]
                  and [r['last_level'] for r in cells] == [17, 41, 72, 74, 74, 78, 95, 129]
                  and [r['nonliteral_transitions'] for r in cells]
                  == [0, 22, 147, 278, 503, 853, 3066, 11051])
    closure = read('closed_graph')
    checker.check('entire reachable closure and independent rank audit',
                  not closure['cycle'] and closure['vertices'] == 566621
                  and closure['edges'] == 999977 and closure['peak'] == 17494428437
                  and closure['max_rank'] == 242
                  and closure['rank_443'] == 40 and closure['rank_41'] == 39)


def main():
    start = perf_counter()
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    owner = Path(__file__).resolve().parent
    output = owner / 'output'
    output.mkdir(exist_ok=True)
    names = [('bit_transport', []), ('exact_checks', []), ('boundary_test', []),
             ('floor_cycle', []), ('modular_charge', []), ('press_math', []),
             ('remainder_module', []), ('return_witnesses', [])]
    if args.quick:
        print('REDUCED COVERAGE: omitting Boolean-degree search, bounded mod-9/mod-27 '
              'graphs, mod-3 discovery and stopping-time comparison, eight full '
              'capped cells, and entire reachable-graph closure.', flush=True)
    else:
        names += [('boolean_invariants', []), ('floor_congruence', []),
                  ('cap_floor_transient', [f'{k},{e}' for k, e in CELLS]),
                  ('closed_graph', ['1048575'])]
    # Helpers write only into this new disposable directory. A dependent helper
    # reads a result produced in this invocation, never a retained success file.
    with tempfile.TemporaryDirectory(prefix='replay-', dir=output) as folder:
        work = Path(folder)
        for source in (owner / 'util').glob('*.py'):
            shutil.copy2(source, work / source.name)
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        for name, arguments in names:
            print('CHECK:', name, flush=True)
            result = subprocess.run([sys.executable, '-O', str(work / (name + '.py')),
                                     *arguments], capture_output=True, text=True, env=env)
            if not checker.check(name, result.returncode == 0, result.stderr[-4000:]):
                print(result.stdout[-4000:])
                return checker.finish()
        validate(work, checker, args.quick)
    print(f'Elapsed: {perf_counter() - start:.1f} seconds.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
