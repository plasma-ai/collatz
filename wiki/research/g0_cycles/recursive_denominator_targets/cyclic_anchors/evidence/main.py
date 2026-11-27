"""Replay cyclic-anchor suppliers, finite contraction searches and divisor compression.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence/main.py

Exact integers/Fractions, tools.Checker, and adjacent required assets only.
Full coverage includes every one of the 141 transported anchors. No search
product is written. Finite tests do not prove a uniform ordinary supplier.
"""
import json
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser
from util.exact import (A, B, B2, C, affine, compose, compositions, contract,
                        data, rank, require, rotations, smooth, trace, values)
from util.normalized import check_normalized


def check_complete(w, t, p, beta):
    k, a, n, d = data(w)
    require(data(t)[:2] == (k, a), 'same original totals')
    nt = data(t)[2]
    require(81*nt == p*n+beta*d, 'full divisor identity')
    if d > 0:
        g, gt = gcd(n, d), gcd(nt, d)
        require(gt == g*gcd(p, d//g), 'complete gcd factor')
        rotations(w, g)
        rotations(t, gt)
        require(rank(t) < rank(w), 'actual primitive rank decrease')


def suppliers():
    maps = ((F(61,81),F(-100,81)), (F(73,81),F(-40,81)))
    for j in range(2,31):
        w, t = (2,)*j+C*2, (2,1,1)+(2,)*(j-2)+(1,1,4)
        require(compose(affine(t),maps[0]) == compose(maps[0],affine(w)), '61 both coefficients')
        require(sum(e>1 for e in w)-sum(e>1 for e in t) == 2, '61 block charge')
    require(compose(affine((1,1,3,1,1)),maps[0]) == compose(maps[0],affine(A)), '61 one insertion')
    require(compose(affine(C),maps[0]) == compose(maps[0],affine(C)), '61 neutral C')
    w,t = A+(2,)*7+C*2, (1,1,3,1,1)+(2,1,1)+(2,)*5+(1,1,4)
    for q in (1,2,3):
        check_complete(w*q,t*q,61,-100)
    pairs = ((C,C),(A,(1,1,2,2,1)),(B,(2,1,1,2,2)))
    for w,t in pairs:
        require(compose(affine(t),maps[1]) == compose(maps[1],affine(w)), '73 both coefficients')
    positive = 0
    for size in range(1,9):
        for tokens in product(range(3),repeat=size):
            w = sum((pairs[i][0] for i in tokens),())
            t = sum((pairs[i][1] for i in tokens),())
            if data(w)[3] <= 0:
                continue
            positive += 1
            check_complete(w,t,73,-40)
            xs, ys = values(w), values(t)
            pos, cuts = 0, []
            for i in tokens:
                cut = pos+(i==2)
                cuts.append(cut)
                require(ys[cut] == (73*xs[cut]-(28 if i==2 else 40))/81, 'actual minimum counterpart')
                pos += len(pairs[i][0])
            require(min(xs) == min(xs[c] for c in cuts), 'complete candidate minima')
    require(positive == 87, 'all positive token lists of length at most eight')
    stress = ((1,)+(2,)*13,(1,1)+(2,)*25,(1,0,1)+(2,)*27,
              (1,1,1)+(2,)*37,(1,)+(2,)*8+(1,)+(2,)*17)
    for tokens in stress:
        w = sum((pairs[i][0] for i in tokens),())
        t = sum((pairs[i][1] for i in tokens),())
        for q in (1,2,3):
            check_complete(w*q,t*q,73,-40)
    bad = (1,1,2,2,1)*2+(2,1,1,2,2)*25
    require((1,1,1) in tuple((bad+bad)[j:j+3] for j in range(len(bad))), 'composition obstruction has cyclic 111')
    require(trace(-5+6*F(61,81),F(1),10) == (2,1,1), 'compatible entry')
    exit_map = affine((1,1,4))
    require(sum(exit_map) == -5+6*F(61,64), 'compatible formal exit equation')
    require(trace(-5+F(4,3)*F(61,81),F(-5),10) == (1,1,3,1,1), 'compatible one-return')
    require(trace(-F(527,81),F(-1),10) == (2,2,1,2,3), 'single two reaches wrong fixed point')


def contexts():
    blocks = (C,(1,1,2),(1,2,2))
    cells = [data(w) for w in blocks]
    pts = [F(n,d) for _,_,n,d in cells]
    tables = [{F(data(w)[2],data(w)[3]):w for w in compositions(k,a)} for k,a,_,_ in cells]
    nums = [{data(w)[2]:w for w in table.values()} for table in tables]
    count = 0
    solutions = []
    for ys in product(*tables):
        for nv in nums[0]:
            k,a,_,_ = cells[0]
            alpha = (F(nv,2**a)-ys[1]+F(3**k,2**a)*ys[0])/(pts[0]-pts[1])
            if alpha <= 0:
                continue
            betas = [y-alpha*x for y,x in zip(ys,pts)]
            if not smooth(alpha.denominator) or not all(smooth(b.denominator) for b in betas):
                continue
            count += 1
            edges = []
            for i,j in product(range(3),repeat=2):
                k,a,n,_ = cells[i]
                nt = alpha*n+2**a*betas[j]-3**k*betas[i]
                if nt not in nums[i]:
                    break
                edges.append(nums[i][nt])
            else:
                require(all(max(w) <= 2 for w in edges), 'all complete graph edges binary')
                solutions.append((alpha,tuple(betas)))
    require(count == 20, 'complete smooth candidate count')
    require(set(solutions) == {(F(1),(F(0),)*3),(F(3,2),(F(1,2),)*3),
                               (F(4,3),(F(-1,3),)*3)}, 'only identity and two shifts')
    # Full rational five-admission failure, including repeated presentations.
    for q in (1,2,3):
        _,_,n,d = data((1,1,2,2,2,2)*q)
        x = F(n,d)
        require(x == F(221,59) and x.numerator*pow(x.denominator,-1,5)%5 == 4,
                'rational source fails one mod five admission')


def contractions():
    rows = json.loads((Path(__file__).parent/'assets'/'contractions.json').read_text())
    require(len(rows) == 61, 'four base and fifty-seven fixed-anchor tests')
    for row in rows:
        actual = contract(tuple(row['source']),F(row['anchor']))
        require(actual == {k:row[k] for k in actual}, 'complete fixed-anchor candidate and target replay')
    w = A*2+B*25+B2
    xs = values(w)
    j = xs.index(min(xs))
    w = w[j:]+w[:j]
    count = 0
    for length in range(1,len(w)+1):
        k,a,n,_ = data(w[-length:])
        h = F(n-5*3**k,2**a)
        row = contract(w,h)
        count += row['admissible_candidates']
        require(not row['solutions'], 'all source-suffix anchor contractions fail')
    require(len(w) == 141 and count == 6794, 'complete original-turn transported-anchor domain')


def compression():
    rows = json.loads((Path(__file__).parent/'assets'/'compression.json').read_text())
    variable = json.loads((Path(__file__).parent/'assets'/'variable_defect.json').read_text())
    require((variable['A_cluster'],variable['B2_defect']) == (3,True), 'declared variable-defect first test')
    for row in rows['families']+rows['identity_probes']+[variable]:
        u,v = tuple(row['U']),tuple(row['V'])
        ku,au,nu,du = data(u)
        kv,av,nv,dv = data(v)
        r = dv*nu-nv*du
        left,right,n = 2**au,3**ku,0
        while left <= right:
            left,right,n = left*2**av,right*3**kv,n+1
        require((r,n,left-right) == (row['R'],row['first_positive_n'],row['first_positive_D']),
                'independent first-positive family data')
        candidate_rows = []
        while r and left-right <= abs(r):
            _,_,num,d = data(u+v*n)
            candidate_rows.append({'n':n,'D':d,'divides_R':r%d==0,'ordinary':num%d==0,'G':gcd(num,d)})
            left,right,n = left*2**av,right*3**kv,n+1
        require(candidate_rows == row['finite_candidates'], 'complete finite remainder')
        if row['all_positive_excluded']:
            require(r != 0 and not any(c['ordinary'] for c in candidate_rows), 'whole positive family excluded')
        for n in (row['first_positive_n'],row['first_positive_n']+1,row['first_positive_n']+7):
            _,_,num,d = data(u+v*n)
            h = gcd(d,dv)
            require(dv*num-nv*d == 3**(kv*n)*r, 'entire determinant identity')
            require(h == gcd(du,dv) and gcd(d,r) == h*gcd(d//h,num), 'full exceptional-prime gcd transport')
    for row in rows['original_source_witnesses']:
        w = tuple(row['source'])
        k,a,n,d = data(w)
        require((k,a,n,d) == tuple(row[z] for z in ('K','A','N','D')), 'original full source retained')
        require(d>row['R']>0 and gcd(n,d)==row['G']==1, 'original source ordinary exclusion')


def controls():
    controls = ((3,1,1,(2,)),(3,1,1,(2,2)),(3,-1,1,(1,)),(3,-1,5,(1,2)),
                (3,-1,17,(1,1,1,2,1,1,4)),(3,1,-1,(1,)),(3,1,-5,(1,2)),
                (3,1,-17,(1,1,1,2,1,1,4)),(5,1,13,(1,1,5)),(5,1,17,(1,3,3)))
    for m,c,start,w in controls:
        x = start
        for e in w:
            x,rem = divmod(m*x+c,2**e)
            require(rem == 0 and x%2, 'native exact odd valuation')
        require(x == start, 'native cycle retained')
        _,_,n,d = data(w,m,c)
        _,_,nu,du = data(w[:-1],m,c)
        kv,_,nv,dv = data(w[-1:],m,c)
        r = dv*nu-nv*du
        require(F(n,d) == start and dv*n-nv*d == m**kv*r and r%d == 0, 'native full divisor retained')
        if d>0 and r:
            require(d <= abs(r), 'strict exclusion inapplicable to native cycle')
    require(F(20,7)**2 > 8, 'anchor classification exact product bound')
    w,t = A+(2,)*7+C*2, (1,1,3,1,1)+(2,1,1)+(2,)*5+(1,1,4)
    require(81*data(t,5)[2] != 61*data(w,5)[2]-100*data(w,5)[3], 'unit-three identity fails for five')


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker = Checker()
    for label, run in (('literal suppliers and actual minimum rank',suppliers),
                       ('complete three-type context restriction',contexts),
                       ('specified normalized intermediate-anchor representation',check_normalized),
                       ('fixed and transported whole-source anchors',contractions),
                       ('whole-divisor compression and finite remainders',compression),
                       ('native signed and multiplier-five controls',controls)):
        print('Checking:',label,flush=True)
        try:
            run()
        except Exception as exc:
            checker.check(label,False,repr(exc))
        else:
            checker.check(label,True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
