"""Replay exact source-moment witnesses and finite complete-band diagnostics.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_moments/evidence/main.py

Exact obligations: two complete original-band adjoint signs; all age-six
survivors in B_21 and B_22 and three interval-certified moment expansions;
polynomial/geometric finite boundaries; fixed-source 13/20/27/31/63728127,
moving all-odd and ternary-spike controls; finite-core entry for 1..4095;
and rational radical enclosures for initial-window and transfer constants.
Default floating diagnostics use every original 2<=m<2^25, with complete
heads and all reset roots. --quick reduces only those diagnostics to 2^17.
No finite diagnostic proves a uniform arithmetic estimate. Dependencies are
the standard library, tools and cc. Single-threaded full runtime is normally
a few minutes; peak memory is about 1.3 GiB. All products go to output/.
Every exhausted guard or failed obligation fails under python -O as well.
"""

from contextlib import redirect_stdout
import json
from pathlib import Path
import runpy
import shutil
import subprocess

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
UTIL = HERE / 'util'


def main():
    args = evidence_parser(__doc__).parse_args()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    try:
        for name in ('exact_adjoint', 'verify_moments', 'control_boundaries',
                     'age_weight', 'first_window'):
            with (output / (name + '.out')).open('w') as stream:
                with redirect_stdout(stream):
                    runpy.run_path(str(UTIL / (name + '.py')), run_name='__main__')
        adj = json.loads((output / 'exact_adjoint.json').read_text())
        expected_adj = [
            (14, 12, 3, 108, 40, 68, 9451293710256061253, 9451293710256061960),
            (13, 12, 4, 9, 7, 2, 280211758154929698, 280211758154929769),
        ]
        keys = ('K', 'H', 'g', 'contributing_originals', 'positive_originals',
                'negative_originals', 'lower_numerator', 'upper_numerator')
        checker.check('complete original-band signs and stated exact intervals',
                      [tuple(row[k] for k in keys) for row in adj] == expected_adj)
        checker.check('adjoint denominator and positive witness source',
                      all(row['denominator'] == 6044629098073145873530880 for row in adj)
                      and adj[0]['positive_top'][0]['token'][0] == 18710)
        mom = json.loads((output / 'exact_moments.json').read_text())
        checker.check('complete low-moment survivor domains and positive intervals',
                      [(r['H'], r['q'], r['survivors'], r['lower_numerator']) for r in mom]
                      == [(21, '2', 710, 45080402028120234),
                          (22, '2', 957, 43821937549307380),
                          (22, '3/2', 957, 1267735109190983)])
        age = json.loads((output / 'age_weight.json').read_text())
        checker.check('finite boundary and full lower-core scope',
                      (age['polynomial_boundary_checks'], age['reciprocal_floor_checks'],
                       age['finite_core_roots'], age['finite_core_max_sampled_steps'])
                      == (101, 72, 4095, 17))
        control = json.loads((output / 'control_boundaries.json').read_text())
        checker.check('original-labelled finite control boundaries',
                      (control['finite_control_inventories'], control['sources']) == (210, 21))
        first = json.loads((output / 'first_window.json').read_text())
        checker.check('initial-window and transfer exact enclosure coverage',
                      first['q'] == '7/4' and first['r'] == '49/80'
                      and first['first_window_exponent_upper'] == '1/4'
                      and {13, 20, 27, 31, 63728127}.issubset(
                          {row['z'] for row in first['controls']}))
        compiler = shutil.which('cc')
        if compiler is None:
            raise RuntimeError('cc is required for the complete stated enumeration')
        extent = 17 if args.quick else 25
        for name in ('attack_panel', 'quarter_moment'):
            binary = output / name
            with (output / (name + '.build')).open('w') as log:
                subprocess.run([compiler, '-O2', '-std=c11', str(UTIL / (name + '.c')),
                                '-lm', '-o', str(binary)], check=True,
                               stdout=log, stderr=subprocess.STDOUT)
            with (output / (name + '.out')).open('w') as stream:
                subprocess.run([str(binary), str(extent)], check=True, stdout=stream)
        rows = {}
        for line in (output / 'quarter_moment.out').read_text().splitlines():
            if line.startswith('H '):
                words = line.split()
                rows[int(words[1]), words[3]] = (
                    float(words[7]), float(words[15]), int(words[17]))
        checker.check('complete floating two-moment band coverage',
                      set(rows) == {(h, q) for h in range(4, extent) for q in ('1.75', '2.00')})
        checker.check('finite surviving polynomial-age test, not a uniform theorem',
                      all(rows[h, q][0] == 0 and rows[h, q][1] < 0.8
                          for h in range(8, extent) for q in ('1.75', '2.00')))
        broad = max(range(8, extent), key=lambda h: rows[h, '1.75'][1])
        late = max(range(12, extent), key=lambda h: rows[h, '1.75'][1])
        checker.check('reported two-window diagnostic maxima and ages',
                      (broad, rows[broad, '1.75'][2], late, rows[late, '1.75'][2])
                      == (8, 1, 12, 3)
                      and 0.5316559 < rows[broad, '1.75'][1] < 0.5316560
                      and 0.3761530 < rows[late, '1.75'][1] < 0.3761531)
        panel = (output / 'attack_panel.out').read_text().splitlines()
        checker.check('original incoming diagnostic band coverage',
                      {int(line.split()[1]) for line in panel if line.startswith('B ')}
                      == set(range(4, extent)))
        if not args.quick:
            defects = [line.split() for line in panel if line.startswith('D ')]
            checker.check('stated finite incoming signed test only',
                          {int(row[1]) for row in defects} == set(range(12, 17))
                          and all(float(row[4]) <= 0 for row in defects))
            bands = {int(line.split()[1]): line.split() for line in panel
                     if line.startswith('B ')}
            bulk = {12: (8110, 11.9864), 14: (28408, 34.7569),
                    16: (108973, 46.9843), 18: (319339, 61.9741),
                    20: (1939459, 146.538)}
            checker.check('stated original bulk prices and maximizing roots',
                          all(int(bands[h][9]) == root
                              and abs(float(bands[h][8]) - value) < 0.001
                              for h, (root, value) in bulk.items()))
    except Exception as exc:
        checker.check('complete replay', False, f'{type(exc).__name__}: {exc}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
