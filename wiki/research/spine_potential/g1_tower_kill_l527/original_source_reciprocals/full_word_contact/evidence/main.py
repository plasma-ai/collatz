"""Replay exact complete-word contact and transfer tests.

Dependencies: standard library, SymPy and the repository tools package.
Full coverage: 49 rational-basis fixtures, 30 integral-kernel fixtures,
60 saturated kernels and their 55 successive normal-order transfers,
15 center shifts, four literal cyclic/expanding controls, 330 grouped
transfers, 18 rectangular kernels, and source-flag and small-root controls.
Expected runtime: under one minute. Every invocation runs the full domain.
Finite fixtures do not certify an infinite source or any cofinal height bound.
No output file or discovery log is read or written.
"""

from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    __package__ = Path(__file__).resolve().parent.name
sys.dont_write_bytecode = True

from tools import Checker, evidence_parser
from .util.contact import test
from .util.transfer import run, center_identity, controls
from .util.words import bind_checker, check
from .util.grouped import profile
from .util.quotient import run as rectangle
from .util.flags import mismatch, controls as flag_controls


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    bind_checker(checker)
    try:
        rational = []
        cases = [
            (name, i, h, None)
            for name in ('ramp', 'thue', 'mixed', 'mixed_thue', 'irregular')
            for i, h in ((8, 2), (16, 4), (16, 8), (32, 8), (32, 16))
        ]
        cases += [
            (name, 16, h, None)
            for name in ('constant1', 'constant2', 'constant4')
            for h in (2, 4, 8)
        ]
        cases += [
            (name, 32, 12, p)
            for name in ('thue', 'mixed_thue', 'irregular')
            for p in (6, 9, 12, 15, 18)
        ]
        for args in cases:
            rational.append(test(*args))
        check(len(rational) == 49, 'complete rational-basis fixture domain')
        integral = []
        for name in ('ramp', 'thue', 'mixed', 'mixed_thue', 'irregular'):
            for i, h, p in ((16, 8, 8), (32, 8, 8), (32, 16, 16),
                            (32, 12, 6), (32, 12, 12), (32, 12, 18)):
                integral.append(test(name, i, h, p, integral=True))
        check(len(integral) == 30, 'complete integral-kernel fixture domain')
        pins = {
            ('thue', 32, 16, 16): (1355, 1364),
            ('mixed_thue', 32, 16, 16): (11094, 12342),
            ('mixed_thue', 32, 12, 18): (12644, 11978),
            ('irregular', 32, 12, 12): (1783, 1588),
        }
        for row in integral:
            key = (row['name'], row['i'], row['h'], row['p'])
            if key in pins:
                got = row['reduced'][0]
                check((got['source_order'], got['norm_bits']) == pins[key],
                      f'quoted fully primitive witness {key}')
        for row in rational + integral:
            for pair in row.get('reduced', []):
                check(pair['determined'], 'nonzero source value fixed by the retained word')
        order, centers = [], []
        for name in ('ramp', 'thue', 'mixed', 'mixed_thue', 'irregular'):
            order += run(name, 32, 12)
            for p in (6, 8, 10):
                centers.append(center_identity(name, 24, 8, p))
        check(len(order) == 55 and all(r['normal'] for r in order),
              'all 55 exact normal-order transitions')
        check(sum(r['contraction'] for r in order) == 0,
              'no raw primitive transfer has real operator norm below one in this domain')
        check(sum(r['directional_positive'] for r in order) == 37,
              '37 positive source-directional steps in the 55-step finite domain')
        check(len(centers) == 15, 'all 15 independently checked center contacts')
        cyclic = controls()
        check(len(cyclic) == 4, 'complete literal control domain')
        grouped = [profile(name,32,12) for name in
                   ('ramp','thue','mixed','mixed_thue','irregular')]
        check(sum(len(r['blocks']) for r in grouped)==330,
              'complete grouped-transfer domain')
        check(sum(b['positive'] for r in grouped for b in r['blocks'])==286,
              '286 exact positive grouped bounds in the finite domain')
        check(all(b['matches'] for r in grouped for b in r['rows']),
              'all sixty regular-window source congruences match')
        check(mismatch()==(13,153,148),'irregular source-flag witness')
        rectangles=[]
        for name in ('thue','mixed_thue','irregular'):
            for extra in (0,1,2,4,8,12):
                row=rectangle(name,32,12,extra)
                rectangles.append(row)
                check(row['dimension']==2*(extra+1) and row['image_rank']==2,
                      'rectangular space and quotient dimensions')
                check(row['zero_kernel_dimension']==2*extra,
                      'entire numerical-factor kernel dimension')
                check(all(not r['positive_integer_root'] for r in row['image_rows']),
                      'selected primitive image rows have no positive integer root')
        check(len(rectangles)==18,'complete rectangular-domain replay')
        pins={('thue',14):[(1199,855),(1196,848)],
              ('mixed_thue',13):[(9284,6257),(9289,6259)],
              ('irregular',13):[(1724,1297),(1723,1295)]}
        for row in rectangles:
            key=row['name'],row['H']
            if key in pins:
                check([(r['source_precision'],r['norm_bits'])
                       for r in row['image_rows']]==pins[key],
                      f'quoted rectangular original-price witnesses {key}')
        check(flag_controls()==15624,'full source and coefficient-root controls')
    except (AssertionError, ValueError, RuntimeError) as error:
        checker.check(f'finite replay completed: {error}', False)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
