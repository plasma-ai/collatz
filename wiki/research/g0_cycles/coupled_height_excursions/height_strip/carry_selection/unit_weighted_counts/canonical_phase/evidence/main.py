"""Check canonical bounds, virtual witnesses, residue repairs and finite counts.

All arithmetic is integral or rational. The default includes every finite
domain stated by the owner. --quick omits the complementary-path censuses
and calibrated crossing sums, but retains all theorem witnesses, full control
cells, decoder checks and conductor-class checks. Neither mode proves the
open ordinary-unit source exclusion or assumes a random-residue model.
"""

import json
from fractions import Fraction as Q
from math import comb
from pathlib import Path

from tools import evidence_parser
from util.arithmetic import (
    CHECKER, canonical, compositions, decode, full_cell, itinerary,
    midpoint_fixture, pair_split, require, rho, scan_cell, square_root,
    structural_cell, witness,
)
from util.endpoint import cell


def check_controls(inputs):
    specs = [(3,5,1,0,0,0), (3,5,59,36,0,12720),
             (4,7,1,0,0,0), (4,7,11,8,8,0)]
    for t,a,d,nfull,nzero,weight in specs:
        whole = structural_cell(t,a,d)
        split = full_cell(t,a,d)
        require(whole['rooted_full'] == whole['zero_lift_full'] == nfull,
                'complete full controls have zero full lifts')
        require(whole['half_words'] == whole['sum_squared_carries'] == 0,
                'no half target or positive squared full-carry term')
        require((split['rooted_full'], split['all_half_quotients_zero'],
                 split['half_words'], split['sum_square_quotient_weights'])
                == (nfull,nzero,0,weight), 'complete half-quotient weights')
        print(f'full and half cell {(t,a,d)}: {nfull}, 0; quotient weight {weight}')
    phases = []
    for args in inputs['virtual']:
        row = witness(*args)
        phases.append(Q(row['phase']))
    require(phases[1] == Q(-793909427048091,3287477735256421),
            'literal virtual counterexample in negative unit interval')
    require(-Q(3,100) < phases[2] < 0, 'closer negative virtual witness')
    pairs = {key:pair_split(**row) for key,row in inputs['pairs'].items()}
    require(pairs['unit_pair']['closing_k'] == '11/499', 'inhabited unit phase')
    require(pairs['nonclosed_187']['gamma'] == [2,3], 'forcing endpoint corrections')
    require(pairs['negative_unit_defect']['epsilon'] == -66, 'exclude nonclosed sum wedge')
    for key in ['W1016','W2337']:
        root = square_root(inputs['words'][key])
        require(root['all_cuts_integral'] and root['root_word'] is None,
                'integer roots at all cuts do not give word roots')
    require(square_root(inputs['words']['L1077'])['root_coefficient']
            == '2300996427893/439291', 'padding has a distinct mechanism')
    fixtures = [midpoint_fixture(inputs['words']['W1016'],5),
                midpoint_fixture(inputs['words']['W2337'],20),
                midpoint_fixture((1,1,2,2,1,1,3,3),3,11)]
    require([z['midpoint'] for z in fixtures] == [441267,903278037261,141],
            'exact missing conductor midpoints')
    require(all(z['midpoint_in_same_class'] for z in fixtures), 'same conductor class')
    require(fixtures[-1]['D_divides_scaled_midpoint'], 'forcing-11 midpoint is ordinary')
    for m,d,w,x in inputs['native']:
        values = itinerary(w,x,d,m)
        require(values[-1] == x and len(set(values[:-1])) == len(w),
                'natural control has the stated primitive cycle')
        require(len(w)%2 or sum(w)%2, 'native primitive totals outside even-even')


def check_decoding_and_paths():
    ndecode = npaths = 0
    for n in range(1,7):
        for total in range(n,2*n+2):
            for w in compositions(n,total):
                word, fail = decode(n,total,rho(w))
                require(word == w and fail is None, 'exact numerator inverse')
                ndecode += 1
    for x in range(-501,502,2):
        y, w = x, []
        for length in range(1,13):
            z = 3*y+1
            e = (z & -z).bit_length()-1
            y = z >> e
            w.append(e)
            r,R = canonical(w)
            k = (x-r)//(1 << (sum(w)+1))
            require(y == R+2*3**length*k and k == y//(2*3**length),
                    'actual signed unit path quotient identity')
            npaths += 1
    require((ndecode,npaths) == (2352,6024), 'complete decoder and signed path domains')
    rows = [scan_cell(t,a) for t in range(2,11)
            for a in range((3**t).bit_length(),2*t)]
    require((len(rows),sum(r['words'] for r in rows)) == (18,119518),
            'complete conductor-class word domain')
    require(all(r['distinct_reflected_pairs'] == 0 for r in rows),
            'finite combined-conductor intersection only')
    first = next(r for r in rows if r['first_hole'])
    require((first['t'],first['a'],first['first_hole']['missing']) == (6,11,8193),
            'first missing class point in this finite range')
    r = next(r for r in rows if (r['t'],r['a']) == (10,16))
    require((r['conductor_classes'],r['collision_classes'],
             r['classes_with_holes'],r['missing_class_points']) == (4928,77,55,77),
            'complete (10,16) class and hole counts')


def support(tmax, cap):
    cells = []
    omitted = 0
    for t in range(2,tmax+1):
        for a in range((3**t).bit_length(),2*t):
            if comb(a-1,t-1)>cap:
                continue
            hs = [h for h in range(a-t+1) if comb(a+h-1,t-1)<=cap]
            cells.append((t,a,hs))
            omitted += a-t+1-len(hs)
    return cells, omitted


def check_support():
    for tmax,cap,expected in [(11,100000,(21,95,51)),
                              (13,300000,(26,119,76)),
                              (14,400000,(27,128,78))]:
        cells,omitted = support(tmax,cap)
        require((len(cells),sum(len(hs) for _,_,hs in cells),omitted) == expected,
                'exact capped-height coverage')
        if tmax == 14:
            require(all(t<14 for t,_,_ in cells), 'no t=14 cell at cap 400000')


def count_totals(rows):
    return tuple(sum(s[k] for row in rows for s in row['slices'])
                 for k in ['sumclosed','pairs','reversals'])


def check_censuses():
    rows = [cell(t,a,1) for t in range(2,10)
            for a in range((3**t).bit_length(),2*t)]
    require(count_totals(rows) == (13540,12,0), 'complete unit cells through t=9')
    require(sum(s['filtered_pairs'] for row in rows for s in row['slices']) == 8,
            'eight filtered pairs in the finite unit census')
    for t,a,d,hs,expected in [(10,16,1,None,(11930,0,0)),
                            (14,23,1,[0,1],(83032,0,0)),
                            (3,5,59,None,(18,153,18)),
                            (4,7,11,None,(16,6,4))]:
        require(count_totals([cell(t,a,d,hs)]) == expected,
                f'exact endpoint census {(t,a,d,hs)}')
        print(f'endpoint census {(t,a,d,hs)}: {expected}', flush=True)
    cells,_ = support(11,100000)
    for d,rev in [(1,0),(11,16)]:
        rows = [cell(t,a,d,hs,crossing=True) for t,a,hs in cells]
        require(count_totals(rows)[2] == rev, 'reversals on exactly 95 capped slices')
        sums = [sum(Q(s[k]) for row in rows for s in row['slices'])
                for k in ['expected_reversals','cross_real','cross_integer']]
        if d == 1:
            require(sums == [Q(580158370499,743008370688),
                             Q(834923096881,743008370688),
                             Q(2569735571302472327,7058727916818923520)],
                    'exact unit uniform-length and reweighted sums')
        print(f'95-slice forcing {d}: exact sums {list(map(str,sums))}',flush=True)


def main():
    args = evidence_parser(__doc__).parse_args()
    inputs = json.loads((Path(__file__).parent/'assets/inputs.json').read_text())
    check_controls(inputs)
    check_decoding_and_paths()
    check_support()
    if args.quick:
        print('QUICK: complementary-path censuses and crossing sums omitted.')
    else:
        check_censuses()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
