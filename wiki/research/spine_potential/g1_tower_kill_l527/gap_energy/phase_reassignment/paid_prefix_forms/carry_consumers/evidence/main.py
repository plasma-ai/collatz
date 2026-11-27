"""Replay exact signed carry consumers and their declared finite failures.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/evidence/main.py

Default coverage: terminating refill witnesses; all odd cone residues through
precision eight; fixed rational controls; complete deep/CRT and stair lifts;
function-field windows through degree 24 and the declared product mixtures;
dense source polynomials at lengths 20, 40 and 80; all two-group paths on the
19-row deep and 16-row stair fixtures; all ordered partitions on the 12-row
deep and 14-row stair prefixes; and direct-norm audits on four six-row domains.
The full run normally takes several minutes, mostly exact large-integer gcds.
--quick omits the two largest two-group scans, reduces the all-path domains
to eight rows, and omits the largest polynomial/window sweeps. --section
selects one mathematical section. Integers, Fractions and the pinned FLINT
backend decide every identity and optimum; floating logs only display prices.
No external theorem, arbitrary-H1 estimate, independent tier or L527 solution
is checked. Output is disposable; no cached output is read as evidence.
"""
import contextlib
from fractions import Fraction as F
import json
import math
from pathlib import Path
import sys
import time
import traceback

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from support import pc, require
import all_paths
import carry_cone
from cone_geometry import positive_minimum
import controls
import mixed_forms
import nonlinear_forms
import norm_lifts
import path_audit
import pullback_forms
import subset_consumer
import terminating_refills
import window_field


def stairs(n, h=16, q=3, sign=1):
    return pc.rows_for_depths([h+i//2 for i in range(n+1)], [1]*n, q=q, sign=sign)


def cycle_rows(q, sign, d, g, n):
    require(q**d+sign*((1 << g)-1) == 1 << (d+g), 'actual control cycle')
    return [dict(u=1, v=1, D=d, k=d+g, C=(1 << g)-1,
                 depth=d, next_depth=d, G=g, o=0) for _ in range(n)]


def refills(quick):
    result = [terminating_refills.construct(2, n) for n in (1, 2, 3)]
    require([r['T'] for r in result] == [3195, 11943, 2137707], 'terminal exponent witnesses')
    require([r['refilled_H'] for r in result] == [5, 9, 13], 'exact refill depths')
    return dict(terminating=result, source_pullbacks=pullback_forms.main())


def cone(quick):
    small_count = 0
    for V in range(1, 9):
        modulus = 1 << V
        for residue in range(1, modulus, 2):
            A, B, _ = positive_minimum(residue, V)
            brute = min(max(a, (-a*residue) % modulus or modulus)
                        for a in range(1, modulus+1))
            require(max(A, B) == brute, 'independent positive-box optimum')
            small_count += 1
    require(small_count == 255, 'every odd residue at precisions one through eight')
    rational = []
    for p, q in ((0, 1), (1, 1), (3, 1), (7, 1), (27, 1),
                 (1, 3), (2, 5), (7, 9), (17, 5)):
        for V in (16, 32, 64, 128):
            modulus = 1 << V
            A, B, certificate = positive_minimum(p*pow(q, -1, modulus) % modulus, V)
            H = max(A, B)
            require(H*(p+q) >= modulus, 'positive rational lower bound')
            require(H*(p+q) <= modulus+max(p, q)*(p+q), 'rational upper bound')
            if q == 1:
                require(H == (modulus+p)//(p+1), 'exact integer-source saturation')
            rational.append(dict(p=p, q=q, V=V, A=str(A), B=str(B), certificate=certificate))
    lifts = []
    norms = []
    for fixture in pc.original_fixtures():
        lifts.append(carry_cone.lift(fixture['name'], fixture['path']))
        norms.append(norm_lifts.run(fixture['name'], fixture['path']))
    for n in ((40,) if quick else (40, 80, 160)):
        rows = stairs(n)
        lifts.append(carry_cone.lift(f'stair_{n}', rows))
        norms.append(norm_lifts.run(f'stair_{n}', rows))
    for q, sign in ((3, -1), (5, 1)):
        rows = stairs(40, q=q, sign=sign)
        lifts.append(carry_cone.lift(f'control_{q}_{sign}', rows, q, sign))
        norms.append(norm_lifts.run(f'control_{q}_{sign}', rows, q, sign))
    for q, sign, d, g in ((3, 1, 1, 1), (3, -1, 2, 1), (5, 1, 2, 3)):
        for n in (4, 8, 16):
            result = norm_lifts.run(f'cycle_{q}_{sign}_{n}', cycle_rows(q, sign, d, g, n), q, sign)
            require(not result['new']['valid'], 'zero complementary cycle output is rejected')
            require(result['patched']['coordinates'] == ['2', '-1', '-1'], 'priced cycle correction')
            norms.append(result)
    return dict(small_residues=small_count, rational_controls=rational,
                complete_lifts=lifts, complete_norms=norms)


def windows(quick):
    limit = 8 if quick else 24
    records = [window_field.solve(n, n) for n in range(1, limit+1)]
    even = [0, 2, 8, 20, 40, 70, 112, 168, 240, 330, 440, 572]
    odd = [0, 0, 2, 11, 26, 49, 85, 133, 195, 276, 375, 494]
    require([r['denominator_degree'] for r in records[1::2]] == even[:limit//2], 'finite even degrees')
    require([r['denominator_degree'] for r in records[::2]] == odd[:(limit+1)//2], 'finite odd degrees')
    mixtures = []
    for nrows, n in ((40, 16),) if quick else ((40, 16), (80, 32)):
        rows = stairs(nrows)
        m = nrows-n
        for extra in sorted({0, 1, 2, 4, n//4, n//2}):
            if n+extra > m:
                continue
            placements = ['spread'] if extra in (0, n//2) else ['first', 'spread', 'last']
            for placement in placements:
                Q = mixed_forms.mixed(m, n, extra, F(2, 3), placement)
                result = pc.case(f'mixture_{nrows}_{extra}_{placement}', rows, m, n, prescribed_Q=Q)
                result.update(extra=extra, placement=placement)
                mixtures.append(result)
    return dict(function_field=records, mixtures=mixtures)


def nonlinear(quick):
    records = []
    crosschecks = []
    for n in ((20,) if quick else (20, 40, 80)):
        rows = stairs(n)
        shapes = [(1, 2*n//5)] + [(d, w) for d in (2, 3) for w in
                  sorted({max(1, n//(d+2)-1), max(1, n//(d+1)-1), max(1, (n-2)//d-2)})]
        current = [nonlinear_forms.run(f'stair_{n}', rows, d, w) for d, w in shapes]
        require(all(r['unique_least'] for r in current), 'nonvanishing by a unique least contribution')
        linear = current[0]
        baseline = pc.case(f'linear_crosscheck_{n}', rows, linear['m'], linear['width'])
        pair = [-int(baseline['B']), -int(baseline['A'])]
        coefficients = list(map(int, linear['coefficients']))
        require(coefficients in (pair, [-x for x in pair]), 'degree-one primitive coefficients')
        require(linear['V'] == baseline['V'], 'degree-one exact valuation')
        crosschecks.append(dict(N=n, V=linear['V']))
        M1 = max(map(abs, coefficients))
        for r in current[1:]:
            degree = r['actual_degree']
            height = max(abs(int(x)) for x in r['coefficients'])
            require(F(2)**r['V']*M1**degree <= F(2)**(degree*linear['V'])*height,
                    'tested nonlinear gain per degree does not exceed linear gain')
        records.extend(current)
    for q, sign in ((3, -1), (5, 1)):
        records.append(nonlinear_forms.run(f'control_{q}_{sign}', stairs(20, q=q, sign=sign), 2, 5, q, sign))
    return dict(forms=records, linear_crosschecks=crosschecks,
                complete_source_norms=norm_lifts.source_norms(records))


def paths(quick):
    fixture = next(f for f in pc.original_fixtures() if f['name'] == 'deep')
    two = []
    if not quick:
        for name, rows in (('deep19', fixture['path']), ('stair16', stairs(16))):
            result = subset_consumer.search(name, rows)
            require(F(result['ratio_vs_direct']) < 1, 'direct path beats every two-group path')
            two.append(result)
    full = []
    for name, rows in (('deep', fixture['path'][:8 if quick else 12]),
                       ('stair', stairs(8 if quick else 14))):
        result = all_paths.optimize(name, rows)
        require(result['blocks'] == [list(range(len(rows)))], 'exact all-partition direct optimum')
        full.append(result)
    for q, sign, d, g in ((3, 1, 1, 1), (3, -1, 2, 1), (5, 1, 2, 3)):
        result = all_paths.optimize(f'cycle_{q}_{sign}', cycle_rows(q, sign, d, g, 8), q, sign)
        require(result['blocks'] == [[j] for j in range(8)], 'exact cycle optimum retains separate tolls')
        full.append(result)
    rows = stairs(6, h=2)
    while int(rows[0]['u']) % 3 == 0:
        u = int(rows[0]['u'])+(1 << (sum(r['k'] for r in rows)+1))
        for r in rows:
            r['u'] = u
            u = (3**r['D']*u+1) >> r['k']
            r['v'] = u
    audit = [path_audit.audit('small_stair', rows)]
    for q, sign, d, g in ((3, 1, 1, 1), (3, -1, 2, 1), (5, 1, 2, 3)):
        audit.append(path_audit.audit(f'small_cycle_{q}_{sign}', cycle_rows(q, sign, d, g, 6), q, sign))
    require(all(r['ordered_partitions'] == 4683 for r in audit), 'complete independent six-toll domains')
    return dict(two_groups=two, all_partitions=full, direct_audits=audit,
                signed_two_group_controls=[controls.cycle(q, s, d, g, 8)
                    for q, s, d, g in ((3, 1, 1, 1), (3, -1, 2, 1), (5, 1, 2, 3))])


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--section', choices=['refills', 'cone', 'windows', 'nonlinear', 'paths'])
    args = parser.parse_args()
    sys.set_int_max_str_digits(0)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    sections = [('refills', refills), ('cone', cone), ('windows', windows),
                ('nonlinear', nonlinear), ('paths', paths)]
    if args.section:
        sections = [(name, fn) for name, fn in sections if name == args.section]
    if args.quick:
        print('Reduced coverage: largest path, polynomial and window domains omitted.')
    for name, fn in sections:
        started = time.monotonic()
        try:
            with (output / (name+'.txt')).open('w') as transcript:
                with contextlib.redirect_stdout(transcript):
                    result = fn(args.quick)
            (output / (name+'.json')).write_text(json.dumps(result, indent=2, default=str))
        except Exception:
            checker.check(name, False, traceback.format_exc())
        else:
            checker.check(name, True)
        print(name, 'seconds', round(time.monotonic()-started, 2), flush=True)
    checker.check('preserved_zero', F(9*(7-7), 4096) == 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
