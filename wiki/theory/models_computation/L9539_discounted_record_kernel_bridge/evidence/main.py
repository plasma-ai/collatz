"""Exact rational record kernels through endpoint 2048, native valuation-reset paths and preserved multiplier-three-minus and multiplier-five-plus cycles."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
    'L9541_exact_guarded_composition_certificates' / 'evidence' / 'util'))

from tools import Checker, evidence_parser
from hf_native import require, standard, trace, replay, passes, classes, least_through
from fractions import Fraction
from hf_kernel import kernel


def run(checker, name, function):
    try:
        function()
    except Exception as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)


def kernels(limit):
    for beta, expected in [(Fraction(15,16),Fraction(130321,32768)),
                           (Fraction(63,64),Fraction(38950081,8388608)),
                           (Fraction(255,256),Fraction(10355301121,2147483648))]:
        best = Fraction(0)
        maxnodes = 0
        by = 0
        for y in range(2,limit+1):
            value, nodes, depth = kernel(y,beta)
            score = y*value**4
            if score > best:
                best, by = score, y
            maxnodes = max(maxnodes,nodes)
        require(best == expected and by == 2)
        if limit == 2048:
            require(maxnodes == 377)


def controls():
    for h in [3,5,9,17]:
        x = 2**h-1
        for j in range(h):
            require(x % 2 == 1)
            x = (3*x+1)//2
        require(x == 3**h-1)
        z = (5*3**h-1)//2
        u, v, y = 2*z, (3*z+1)//2, (9*z+5)//4
        require(z % 4 == 3 and (z+1)%3 != 0 and u+1 == 5*3**h)
        require(u//2 == z and v%2 == 1 and (3*v+1)//2 == y)
        require(len({u,z,v,y}) == 4 and max(u,z,v) < y)
    for a,c,cycle in [(3,-1,[1]),(3,-1,[5,7,10]),
                      (3,-1,[17,25,37,55,82,41,61,91,136,68,34]),
                      (5,1,[1,3,8,4,2])]:
        require([(a*x+c)//2 if x%2 else x//2 for x in cycle] == cycle[1:]+cycle[:1])
        for y in range(2,65):
            kernel(y,Fraction(63,64),a=a,c=c)
    images = []
    for x in [2,3,4]:
        digits = [d for d in [1,2,4] if (8*x-d)%5 == 0]
        require(len(digits) == 1)
        images.append((8*x-digits[0])//5)
    require(images == [3,4,6])


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    limit = 256 if args.quick else 2048
    run(checker, f'exact kernels at every endpoint 2..{limit}', lambda: kernels(limit))
    run(checker, 'native reset families and all retained control cycles', controls)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
