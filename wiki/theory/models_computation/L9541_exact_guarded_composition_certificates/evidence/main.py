"""Complete small-word successor, signed-cylinder and rounding checks, the full S4-square row certificate, and source-preserving counterexamples."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
    'L9541_exact_guarded_composition_certificates' / 'evidence' / 'util'))

from tools import Checker, evidence_parser
from hf_native import require, standard, trace, replay, passes, classes, least_through
from itertools import product
import json
from fractions import Fraction
from hf_native import signed_residues
from hf_successor import compose_min
from hf_rounding import roundtrip


def run(checker, name, function):
    try:
        function()
    except Exception as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)


def small_words(quick):
    limit = 4 if quick else 6
    for k in range(1,limit+1):
        for letters in product('AB',repeat=k):
            word = ''.join(letters)
            q = 3**k
            residues = {x for x in range(q) if passes(word,x)}
            require(signed_residues(word) == residues)
            expected = next(x for x in range(1,q+1) if passes(word,x))
            for j in range(1,k):
                row, certificate = compose_min(word[:j],word[j:])
                require(row['mu'] == expected)
    limit = 4 if quick else 8
    for k in range(1,limit+1):
        for letters in product('AB',repeat=k):
            word = ''.join(letters)
            for x in range(1,100):
                r = roundtrip(word,x)
                require(r >= x and (r == x) == passes(word,x))


def successor(quick):
    ss = standard()
    certificate = json.loads((Path(__file__).parent/'assets'/'square_rows.json').read_text())
    row, rows = compose_min(ss[4],ss[4])
    require(certificate['prefix'] == ss[4] and certificate['suffix'] == ss[4])
    require([list(r) for r in rows] == certificate['rows'])
    require((row['mu'],row['first_image']) == (45322,44712))
    row, rows = compose_min(ss[3]*2,ss[2])
    require((row['mu'],row['first_image']) == (79,88))
    row, rows = compose_min('B',ss[4])
    require((row['mu'],row['first_image']) == (59,79))
    if not quick:
        row, rows = compose_min(ss[5][:20],ss[5][20:])
        require((row['mu'],row['first_image']) == (90842733,111898677))


def source_obstructions():
    ss = standard()
    require({x for x in range(9) if passes('AB',x)} == {0,3,6})
    require({x for x in range(9) if passes('BA',x)} == {0,2,7})
    for n in range(2,9):
        uv,vu = ss[n]+ss[n-1],ss[n-1]+ss[n]
        require(uv[:-2] == vu[:-2] and {uv[-2:],vu[-2:]} == {'AB','BA'})
    d = 90842733
    require(passes(ss[4]*4,d) and passes(ss[4]+ss[3],d))
    wrong = trace(ss[3]+ss[4],d)
    require(len(wrong) == len(ss[3]+ss[4]))
    require(wrong[-1] == 141621764 and wrong[-1]%3 == 2)
    require(ss[8].find(ss[4]*4) == 0 and ss[8].find(ss[3]+ss[4]) == 36)
    for word in ss[1:9]:
        for x in [1,2,3,79,45322,90842733,2**32,2**64]:
            require(0 <= 3*(roundtrip(word,x)-x) <= 25*len(word))


def middle_intersections(quick):
    ss = standard()
    tests = [(ss[4]*3,18,2**24,0,Fraction(27,32)),
             (ss[4]*3,18,2**30,60,Fraction(54))]
    if not quick:
        tests.append((ss[5],21,2**30,12,Fraction(81,8)))
    for word, split, bound, expected, product_bound in tests:
        p, q, left = classes(word[:split])
        pp, qq, right = classes(word[split:])
        residues = {r for r,v in right}
        hits = candidates = 0
        for r,v in left:
            for h in range(1 if v == 0 else 0,(bound-v)//p+1):
                middle = v+p*h
                candidates += 1
                if middle % qq in residues:
                    source = r+q*h
                    trajectory = replay(word,source)
                    require(trajectory[split] == middle and source >= 1)
                    hits += 1
        require(hits == expected)
        require(Fraction(bound*len(left)*len(right),p*qq) == product_bound)
        if bound == 2**24:
            require(candidates == 5528)
        else:
            require(hits > product_bound, 'coefficient-one product upper bound fails')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    run(checker, 'complete small-word signed cylinders, successors and rounding guards', lambda: small_words(args.quick))
    run(checker, 'complete retained composition certificate and standard minima', lambda: successor(args.quick))
    run(checker, 'same-source commutation counterexample and critical rounding bounds', source_obstructions)
    run(checker, 'exact correlated middle cuts and failed coefficient-one product upper bound', lambda: middle_intersections(args.quick))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
