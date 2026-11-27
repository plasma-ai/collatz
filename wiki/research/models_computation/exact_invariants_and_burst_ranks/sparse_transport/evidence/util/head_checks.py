"""Finite checks for L5155--L5158 and their precisely scoped route failures."""

from fractions import Fraction

from util import blocks, excursions, grammar_checks, heads, record_checks, shadow_checks
from util.catalog import compile_heads
from util.head_search import search
from util.literal import first_ancestor, walk
from util.obligations import bind


def check_head_families(check):
    bind(check)
    heads.main()
    record_checks.main()
    blocks.main()
    excursions.main()
    grammar_checks.main()
    shadow_checks.main()

    word = '1111011100101111110100'
    values = [459759, 689639, 1034459, 1551689, 2327534, 1163767,
              1745651, 2618477, 3927716, 1963858, 981929, 1472894,
              736447, 1104671, 1657007, 2485511, 3728267, 5592401,
              8388602, 4194301, 6291452, 3145726, 1572863]
    check.check('full retained W witness', all(
        walk(values[i], bit) == values[i+1] for i, bit in enumerate(word)))
    check.check('W charge factor', 9*heads.A < 8*heads.M)
    for r in (19, 3188665):
        y = ((1 << (r+22))-heads.C)//heads.M
        check.check('literal W at both stated sparse exponents',
                    walk(y, word) == 3*(1 << r)-1
                    and heads.pi(y) == heads.pstep((r, 1)))

    # Finite complete cylinder construction; no density extrapolation.
    catalogs = [compile_heads(20, mode) for mode in ('H', 'F')]
    check.check('length-20 minimal cylinder counts',
                [len(c['cylinders']) for c in catalogs] == [766, 1430])
    depth = max(row['depth'] for c in catalogs for row in c['cylinders'])
    exponent = 1+2*3**(depth-1)
    check.check('common excluded finite-catalogue witness',
                depth == 12 and exponent == 354295
                and pow(2, exponent, 3**depth) == 2
                and all(pow(2, exponent, row['modulus']) != row['residue']
                        for c in catalogs for row in c['cylinders']))

    # A cap is part of a quantified finite search, never an all-depth conclusion.
    for d in range(1, 9):
        r = 1+2*3**(d-1)
        height = (1 << r)-1
        for mode, root in (('H', height), ('F', 3*(height+1)-1)):
            stats = {'visited': 0, 'pruned': 0}
            found = first_ancestor(root, height, 48, stats, node_cap=500000)
            if r == 19 and mode == 'F':
                check.check('bounded corner search recovers W',
                            found == (459759, word))
            else:
                check.check('complete length-48 corner scope', found is None)
    for r in (55, 163, 487):
        height = (1 << r)-1
        for root in (height, 3*(height+1)-1):
            outcome = search(root, height)
            check.check('complete odd-height-bounded corner scope',
                        not outcome['found'] and outcome['complete_for_height_bound'])

    # Signed norm conservation is false; class signed-sum conservation survives.
    check.check('signed norm collapse on a literal control class',
                (3*7-1)//2 == 20//2 == 10)
    check.check('fractional shadow boundary is retained',
                walk(2695, '11101000') == 853
                and Fraction(2**13, 3)-2695 == Fraction(107, 3))
    print('Head tails, countable grammar, bounded searches and shadow boundary checked.')
    print('Scope: bounded-error transport only; the surviving positive energy remains open.')
