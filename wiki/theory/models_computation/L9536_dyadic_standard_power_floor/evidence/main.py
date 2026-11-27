"""Complete bounded ternary-cylinder searches, exact finite failed induction rules, and the length-18 recurrence-constrained optimizer counterexample."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
    'L9541_exact_guarded_composition_certificates' / 'evidence' / 'util'))

from tools import Checker, evidence_parser
from hf_native import require, standard, trace, replay, passes, classes, least_through
import json
from hf_rotation import points, code, cmp, maxgap, sub, descriptor


def run(checker, name, function):
    try:
        function()
    except Exception as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)


def floors(quick):
    ss = standard()
    for word, expected in [(ss[4],79),(ss[4]*2,45322),(ss[4]*3,31866777),
                           (ss[4]*4,90842733),(ss[5],90842733),(ss[6],90842733)]:
        require(least_through(word,expected) == expected, (len(word),expected))
    require(90842733 < 2**6*31866777)
    if not quick:
        for word in [ss[4]*5,ss[5]*2,ss[6]*2]:
            require(least_through(word,2**32) is None, 'complete finite exclusion')
    require('B'+ss[8] == code((0,0),len(ss[8])+1,'left'))
    for n,j,position in [(4,4,1),(4,5,42),(5,2,1),(5,3,266),(6,2,1)]:
        anchored = 'B'+ss[8]
        require(anchored.find(ss[n]*j) == position)


def selection():
    data = json.loads((Path(__file__).parent/'assets'/'length18.json').read_text())
    pp = points(19)
    observed = []
    for lo,hi in zip(pp,pp[1:]+((1,0),)):
        word = code(lo,18,'right')
        require(word == code(hi,18,'left'))
        mu = next(d for d in range(1,27247) if passes(word,d))
        n = next(n for n in range(1,54) if cmp(maxgap(n),sub(hi,lo)) <= 0)
        observed.append(dict(w=word,mu=mu,N=n))
    require(sorted(observed,key=lambda r:r['w']) == sorted(data,key=lambda r:r['w']))
    require(max(r['mu'] for r in observed) == 27246)
    require(max(r['mu'] for r in observed if r['N'] <= 38) == 16092)


def fixed_points():
    for n, ceiling in [(4,137),(5,578),(6,4041)]:
        word = standard()[n]
        p,q,c = descriptor(word)
        require(c//abs(p-q) == ceiling)
        require(not any(passes(word,x) and replay(word,x)[-1] == x
                        for x in range(1,ceiling+1)))


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    run(checker, 'exact standard floors, plateau, critical powers and bounded exclusions', lambda: floors(args.quick))
    run(checker, 'all 19 length-18 phase cells, exact floors and minimal covers', selection)
    run(checker, 'complete possible fixed-point intervals at lengths 12,41,53', fixed_points)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
