"""Replay the declared finite canonical-gap evidence for L2322-L2325.

The full run recomputes the three whole-product cylinders, five complete
60-label canonical scans and all 1691 close-gap expansions, five additional
named expansions, two source-law repairs, elementary reference identities,
and four literal integer controls. Every decision is exact and survives -O.
The optional --quick omits the five complete scans and their subsum census.
The asymptotic S-unit theorem and its external premise are not machine proved.
"""
from pathlib import Path
import json
import subprocess
import sys

import gmpy2 as g
from tools import Checker, evidence_parser

HOME = Path(__file__).resolve().parent
OUTPUT = HOME / 'output'
OUTPUT.mkdir(exist_ok=True)
sys.path.insert(0, str(HOME / 'util'))
from sunit_expansion import src, analyze, extend_back, certify_minimum  # noqa: E402
from forms import canonical, strip, val  # noqa: E402

CHECKER = Checker()


def require(condition, name):
    if not CHECKER.check(name, bool(condition)):
        raise ArithmeticError(name)


def run(name, *args):
    with (OUTPUT / (name + '.log')).open('w') as log:
        result = subprocess.run(
            [sys.executable, '-O', str(HOME / 'util' / (name + '.py')), *args],
            stdout=log, stderr=subprocess.STDOUT, check=False)
    require(result.returncode == 0, name + ': exact optimized replay')


def read(name):
    return json.loads((OUTPUT / (name + '.json')).read_text())


def explicit_witnesses(cases):
    s = src(15601, 24727, 1, 80)
    n, D = s['n'], s['D']
    values = []
    for labs, coeffs, branch in [([10, 43, 50], [1, -15, 14], (2, 8)),
                                ([18, 26, 46], [1, 1, -2], (3, 2))]:
        cc = canonical(s, labs)
        require(cc == dict(zip(labs, coeffs)) or cc == dict(zip(labs, [-c for c in coeffs])),
                'converse witness is an original canonical vector')
        z = sum((c*n[t] for t, c in cc.items()), g.mpz(0))
        require((val(z, 2), val(z, 3)) == branch, 'converse witness actual branch')
        values.append(strip(z))
    delta = abs(values[0] - values[1])
    require(4*D < delta < 5*D and 8*strip(delta) > D and 7*strip(delta) < D,
            'strict normalized difference does not imply a gap below two')
    row = cases['constant_deletion']
    extend_back(s)
    certify_minimum(s)
    out = analyze(s, [row['first'], row['second']])
    require(out['reference'] == 14 and out['branches'] == [tuple(b) for b in row['branches']],
            'constant-deletion witness actual reference and branches')
    require(g.mpq(out['R']) == g.mpq(-10865395, 6597069766656)
            and g.mpq(out['C']) == g.mpq(666458629325, 6597069766656),
            'constant-deletion witness whole affine decomposition')
    require(any(g.mpq(z['affine_constant']) == g.mpq(row['removed_constant'])
                for z in out['deleted_zero_groups']),
            'a vanishing leading group retains the nonzero constant 1/432')
    (OUTPUT / 'explicit_witnesses.json').write_text(json.dumps(out, indent=2) + '\n')


def main():
    args = evidence_parser(__doc__, quick=True).parse_args()
    print('Coverage: ' + ('REDUCED finite replay' if args.quick else 'FULL declared finite replay'), flush=True)
    cases = json.loads((HOME / 'assets/cases.json').read_text())
    for name in ['elementary_checks', 'offset_bound_check', 'full_response',
                 'fast_climb', 'sunit_groups', 'sunit_expansion']:
        run(name)
    elementary = json.loads((OUTPUT / 'elementary_checks.log').read_text())
    require(elementary == dict(form_reference_checks=15939, alias_checks=44,
                               close_events=2388, controls=4), 'declared elementary coverage')
    for row, expected in zip(read('full_response'), cases['stable'], strict=True):
        require(all(row[k] == expected[k] for k in ['K', 'E', 'seed', 'first', 'second', 'branches']),
                'retained stable-cylinder presentation and branches')
        t = next(t for t in row['tests'] if t['condition'] == 'stable_recipe')
        require(t['recipe_certificate'] is not None and t['all_inside_close_window'] and t['zero_excluded'],
                'whole-product actual canonical gap certificate')
        require(t['lower_outward'] == expected['lower'] and t['upper_outward'] == expected['upper']
                and t['free_blocks'] == expected['free_blocks'], 'exact outward cylinder enclosure')
        K, E = row['K'], row['E']
        closing = E % 6 or 6
        mc = (K-1)//2-(E-closing)//6
        md = (E-closing)//6-mc
        require(t['fixed_blocks'] == sorted(set(range(32)) | set(range(mc+md-8, mc+md+1))),
                'exactly the declared forty random blocks are fixed')
        require(2*32+8 == expected['fixed_random_bits']
                and 2*(mc-32)+(md-8) == expected['free_choice_bits'], 'cylinder mass and completion count')
    fast = read('fast_climb')
    require([r['prefix_length'] for r in fast['one_run']] == [0, 8, 16, 24, 40, 64, 96],
            'declared one-run modifications')
    require(all(r['strict_pair'] and r.get('canonical') for r in fast['one_run'] if r['prefix_length'] >= 16),
            'long-run repairs have strict original canonical forms')
    f = fast['fast_blocks']
    require((f['mc'], f['md'], f['closing'], f['triangles'], f['strict_count'], len(f['gaps']))
            == (2208, 1176, 7, 28661, 1, 22), 'complete faster-law 60-label first test')
    expansions = read('sunit_expansion')
    require([a['full_terms'] for a in expansions] == [8, 4, 12, 18, 8]
            and all(not a['deleted_zero_groups'] for a in expansions), 'five named nondegenerate unit expansions')
    explicit_witnesses(cases)
    if not args.quick:
        run('branch_census', *(f"{r['K']}:{r['E']}:{r['seed']}" for r in cases['census']))
        for expected in cases['census']:
            row = read(f"branches_{expected['K']}_{expected['seed']}")
            require(row['triangles'] == expected['triangles']
                    and row['all_distinct_adjacent']['count'] == expected['adjacent_distinct']
                    and row['close']['count'] == expected['close']
                    and row['extra_factor3'] == expected['extra3'] and row['equal_nonalias'] == 0,
                    f"complete canonical scan K={row['K']}, input={row['seed']}")
        run('sunit_zero_census')
        for row, expected in zip(read('sunit_zero_census'), cases['census'], strict=True):
            require(row['K'] == expected['K'] and row['seed'] == expected['seed']
                    and row['counts'] == expected['expansion_counts'], 'complete close-gap zero-subsum census')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
