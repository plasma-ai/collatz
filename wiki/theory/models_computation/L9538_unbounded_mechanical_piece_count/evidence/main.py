"""Literal positive-integer coverage counterexamples, with exact mechanical phase propagation and minimum piece counts for each retained path."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
    'L9541_exact_guarded_composition_certificates' / 'evidence' / 'util'))

from tools import Checker, evidence_parser
from hf_native import require, standard, trace, replay, passes, classes, least_through
from hf_coverage import cover_data, orbit


def run(checker, name, function):
    try:
        function()
    except Exception as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)


def coverage(quick):
    for n, count in [(4,2),(8,2),(16,4),(32,7),(64,13)]:
        if quick and n > 16:
            continue
        x = 2**(3*n+1)-10
        xs = [x]
        for bit in [0,1,1]*n:
            require(x % 2 == bit)
            x = (3*x+1)//2 if bit else x//2
            xs.append(x)
        require(x == 2*9**n-10)
        require(len(set(xs)) == len(xs))
        require(max(xs[:-1]) < x)
        data = cover_data(xs)
        require(data['count'] == count)
        require(all(p['end']-p['start'] <= 47 for p in data['pieces']))
    for x, y, time, count in [(27,4616,45,10),(703,125252,48,13),(77671,785412368,39,13)]:
        data = cover_data(orbit(x))
        require((data['record'],data['time'],data['count']) == (y,time,count))
    require(3**12 > 2**19 and 3**5 < 2**8)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    run(checker, 'exact literal family and minimum mechanical/narrow piece counts', lambda: coverage(args.quick))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
