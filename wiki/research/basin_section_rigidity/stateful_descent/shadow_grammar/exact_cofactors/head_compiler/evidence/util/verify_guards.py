"""Consume all successful targeted certificates without a stabilized-cofactor substitution."""
from fractions import Fraction as Q
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
C = runpy.run_path(str(HERE / 'long_odd_compiler.py'))
L = runpy.run_path(str(HERE / 'verify_compiler.py'))


def main():
    rows = json.loads((HERE.parent / 'assets/targeted_complement.json').read_text())
    checked = []
    for row in rows:
        if 'g' not in row:
            continue
        h = row['h']
        t = h + 3
        g = row['g']
        G = row['H'] + 'V' * row['T'] + row['J']
        aJ, bJ = C['counts'](row['J'])
        slope = Q(2)**(row['d']+bJ) / Q(3)**aJ
        L['require'](C['actual_tail'](h, g), 'exact actual cofactor guard')
        L['require'](L['matrix']('o'*t+g+G) == (slope, 3*slope-3),
                     'entire targeted affine identity')
        L['require'](1+row['d']+bJ >= 0 and 2**h >= aJ, 'actual reserves')
        L['require'](C['actual_class'](row) == row['stable_class'],
                     'correct stabilization range and exponent congruence')
        if h in (23, 24):
            cl = row['stable_class']
            L['require'](cl['h_residue'] == h and cl['h_period'] == 262144,
                         'unbounded guard class')
        checked.append(h)
    L['require'](checked == [20, 21, 23, 24], 'targeted certificate domain')
    print(json.dumps({'targeted_certificates': checked}))


if __name__ == '__main__':
    main()
