"""Exact 15/16 filter, all-r proof ingredients and the r=1 boundary."""
from fractions import Fraction as F
from pathlib import Path
import json
from carry_checks import ev, require

HERE = Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(exist_ok=True)
A, B = F(15, 16), F(-1, 4)


def state_replay(sizes):
    word = ''.join(ev.w(r) for r in sizes)+ev.I*3
    n = ev.completed_original(word)
    y0 = F(15*n-5, 16)
    require(y0.denominator == 1 and y0 > 0, 'original integer source')
    require(ev.price(int(y0)) < ev.price(n), 'original J9 payment')
    x, y, a, b = n, int(y0), A, B
    rows = []
    for size in sizes:
        xx, inp = ev.word_run(x, 3*size+1)
        yy, out = ev.word_run(y, 3*size+1)
        a, b = ev.affine_tile((a, b), inp, out)
        x, y = xx, yy
        require(y+1 == a*(x+1)+b, 'same original at every boundary')
        rows.append(dict(size=size, output=out, a=str(a), b=str(b),
                         q=str(b-4*a-1), return_to_H=(a,b)==(A,B)))
    return dict(sizes=sizes, n=str(n), m=str(y0), input_D=ev.full_depth(n), rows=rows)


def excursion_tests():
    rows=[]
    for label, excursion in (('third_even','00'), ('depth3','1110'),
                             ('depth5','111110'), ('333','1110'*3),
                             ('twenty_extra_evens','0'*20)):
        head = ev.I*6+excursion
        word = head+ev.I*20+'0'+ev.I*3
        n = ev.completed_original(word)
        m = (15*n-5)//16
        require(16*m == 15*n-5 and ev.price(m)<ev.price(n), 'original excursion source paid')
        x,y,a,b=n,m,A,B
        returned=[]
        first=None
        output_prefix=''
        for t in range(len(head)+60):
            ex,ey=x%2,y%2
            if t<len(head):
                output_prefix+=str(ey)
            an=a*F(3)**(ey-ex)
            b=(3**ey*b+1-ey-an*(1-ex))/2
            a,x,y=an,ev.step(x),ev.step(y)
            require(y+1 == a*(x+1)+b, 'excursion carries exact')
            if t+1 == len(head):
                first=dict(a=str(a),b=str(b),q=str(b-4*a-1))
            if t+1>=len(head) and (t+1-len(head))%3==0 and (a,b)==(A,B):
                returned.append(t+1)
        rows.append(dict(label=label,input_D=ev.full_depth(n),first=first,
                         input_head=head,output_head=output_prefix,
                         final=dict(a=str(a),b=str(b),q=str(b-4*a-1)),
                         return_clocks=returned))
    return rows


def main():
    other = (F(45,16), F(-9,4))
    require(ev.affine_tile(other, '1100', '1001') == other, 'short-gap state loop')
    require(ev.affine_tile(other, '1100', '1000') == (A,B), 'short-gap state exit')
    require(ev.affine_tile((A,B), ev.I, ev.I) == (A,B), 'unbounded I stretch')
    require(ev.affine_tile((F(45,16),F(-7,4)), ev.I, '010') == (A,B),
            'third-even excursion return')
    tiles = []
    for size in (2, 3, 6, 16, 32, 100, 1000):
        inp, out = ev.w(size), ev.I*(size-2)+'1111000'
        require(ev.affine_tile((A, B), inp, out) == (A, B), 'exact uniform tile')
        n = ev.completed_original(inp+ev.w(2)+ev.I*3)
        m = (15*n-5)//16
        xx, iw = ev.word_run(n, len(inp))
        yy, ow = ev.word_run(m, len(inp))
        require(iw == inp and ow == out, 'actual word and complete lookahead')
        require(ev.price(m) < ev.price(n), 'original price')
        require(F(15*xx-5, 16) == yy, 'exact uniform return')
        require(ev.affine_tile((A,B), inp, ev.I*(size-2)+'1111001') == other,
                'entry into the short-gap state')
        tiles.append(dict(r=size, input_length=len(inp), output_length=len(out)))
    require(ev.seed(ev.w(1)) == 3, 'r=1 source guard differs')
    require(F(15*3-5,16).denominator != 1, 'initial r=1 fails integrality')
    boundary = [state_replay([r,1,s]) for r,s in ((2,2),(2,6),(3,2),(6,6),(16,32))]
    long_runs = []
    for count in (2,3,10,100):
        run = state_replay([6]+[1]*count+[6])
        require(run['rows'][0]['a'] == str(other[0]), 'entry remains the same original')
        require(all((row['a'], row['b']) == tuple(map(str, other))
                    for row in run['rows'][1:count]), 'every short-gap loop')
        require(run['rows'][count]['return_to_H'], 'arbitrarily many short-gap exits')
        long_runs.append(dict(count=count, full_input_D=run['input_D']))
    # Every initial 1100 cylinder has the separately paid half-source join.
    for u in range(100):
        n, m = 16*u+3, 8*u+1
        xn, iw = ev.word_run(n,4)
        ym, ow = ev.word_run(m,3)
        require(iw == '1100' and ow == '101' and xn == ym, 'initial half-source join')
        require(2*ev.price(m) == ev.price(n), 'exact initial half-source price')
    mixed = []
    for r in range(2,11):
        for s in range(2,11):
            row = state_replay([r,1,s])
            mixed.append(dict(r=r,s=s,final_a=row['rows'][-1]['a'],
                              final_b=row['rows'][-1]['b'],
                              returned=row['rows'][-1]['return_to_H']))
    # The same unmodified ternary formulas fail on each native control.
    controls = {f'{p},{sigma}': ev.affine_tile((A,B), ev.w(2), '1111000', p, sigma) != (A,B)
                for p,sigma in ((3,-1),(5,1))}
    require(all(controls.values()), 'no substituted control table')
    excursions=excursion_tests()
    e_state=(F(5,144),F(41,36))
    require(excursions[1]['first']['a']==str(e_state[0])
            and excursions[1]['first']['b']==str(e_state[1]), 'actual depth-three entrance')
    require(ev.affine_tile((A,B),excursions[1]['input_head'],
                           excursions[1]['output_head']) == e_state, 'depth-three word identity')
    e_excess=e_state[1]+7-e_state[0]*ev.C6
    require(e_excess>0, 'three actual output evens force positive excess')
    result = dict(tiles=tiles, boundary=boundary, mixed=mixed, long_short_gap_runs=long_runs,
                  excursions=excursions,
                  depth3_future_sparse_gap_excess=str(e_excess),
                  initial_half_joins=100, controls=controls)
    (HERE/'attack_depth_two_filter.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(tiles=tiles,
        boundary=[dict(sizes=r['sizes'], input_D=r['input_D'], rows=r['rows']) for r in boundary],
        mixed_returns=sum(r['returned'] for r in mixed), mixed_total=len(mixed),
        long_short_gap_runs=long_runs, initial_half_joins=100,
        excursions=excursions,depth3_future_sparse_gap_excess=str(e_excess),
        controls=controls),indent=2))


if __name__ == '__main__':
    main()
