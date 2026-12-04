"""Exact first test of the GE_bin obligation on one original at a time.

This checks finite integral realizers and symbolic reserve identities. It
does not exclude an infinite positive-integer source.
"""
from fractions import Fraction as F
from itertools import product
import json
from falling_continuation import examine, need, v2

MACROS = ('1101110','1110110')
ODD = ((1,2,1,1,2),(1,1,2,1,2))
INTERCEPTS = (287,251)
ALPHA = F(128,243)


def macro_affine(word, multiplier=3, offset=1):
    a,b = F(1),F(0)
    for bit in word:
        if bit == '1':
            a,b = multiplier*a/2,(multiplier*b+offset)/2
        else:
            a,b = a/2,b/2
    return a,b


def source(ds):
    """One positive ordinary original with these macros and a next 11."""
    A,B,den = 1,0,1
    for d in ds:
        A,B,den = 243*A,243*B+INTERCEPTS[d]*den,128*den
    # Fix the terminal residue 3 mod 4, so every last native valuation is exact.
    mod = 4*den
    p = ((3*den-B)*pow(A,-1,mod))%mod
    if p == 0:
        p += mod
    need(p > 0 and p%2 == 1, 'ordinary positive odd original')
    need((A*p+B)//den%4 == 3 and (A*p+B)%den == 0, 'terminal next 11')
    return p


def replay(ds, p=None):
    if p is None:
        p = source(ds)
    n,x,E = p,F(1),F(0)
    W0 = F(p-1)
    positive = F(0)
    for h,d in enumerate(ds):
        boundary = n
        for a in ODD[d]:
            need(v2(3*n+1) == a, 'literal native macro on same original')
            oldW = x*(n-1)
            E += x/3
            n = (3*n+1)>>a
            x *= F(2**a,3)
            need(x*n == p+E, 'original anchor retained')
            diff = x*(n-1)-oldW
            need(diff >= 0, 'a=1,2 W increments nonnegative')
            positive += diff
            need(n > boundary, 'no odd first descent inside either macro')
        need(x == ALPHA**(h+1), 'block scale')
        need(n == (243*boundary+INTERCEPTS[d])//128, 'native block affine map')
        if h >= 1:
            need(boundary%36 == 31 and n%36 == 31, 'paired source coset')
            y,yp = (115*boundary+251)//36,(115*n+251)//36
            epsilon = 1-d
            need(y > 0 and y%115 == yp%115 == 106, 'positive integral y coset')
            need(y%128 == (127 if epsilon else 0), 'restricted U residues')
            need(128*yp == 243*y+115*epsilon and yp == (243*y+127)//128,
                 'exact U dictionary on the same original path')
        need(F(251,115)*(1-x) <= E <= F(287,115)*(1-x), 'geometric carry')
        need(x*(n+1) <= p+F(287,115), 'bounded boundary mass')
        need(positive == x*(n-1)-W0, 'positive W increments telescope')
        need(positive <= F(402,115)*(1-x), 'bounded cumulative positive increments')
    local = examine(p)
    need(local['exit_time'] == (6 if ds[0] == 0 else 4), 'first mixed exit')
    need(local['final_time'] <= 8, 'one-tail bank stops within eight odd steps')
    return {'p':p,'macros':len(ds),'macro_word':''.join(map(str,ds)),
            'endpoint':n,'positive_W':str(positive),'E':str(E),
            'mixed_exit':local['exit_time'],'priced_stop':local['final_time']}


def main():
    affine = [macro_affine(w) for w in MACROS]
    need(affine == [(F(243,128),F(b,128)) for b in INTERCEPTS], 'two affine formulas')
    rows = [replay(ds) for ds in product((0,1),repeat=8)]
    families = [replay((d,)*h) for d in (0,1) for h in (2,4,8,16,32,64)]
    # Existing finite fixture is chronological in epsilon=1 for our M0.
    fixture_bits = '111100000010110001'
    fixture = replay(tuple(0 if bit == '1' else 1 for bit in fixture_bits),
                     14038596381612258492094717403681371)
    # An additive original bank cancels from this fixed-coefficient joint
    # reserve's drift. Its second actual M0 block cannot even pay five units.
    joint_source = source((0,0))
    start = (243*joint_source+287)//128
    end = (243*start+287)//128
    joint_drop = F(2071,243)*ALPHA
    joint_cost = 5+8*((end.bit_length()-1)-(start.bit_length()-1))
    need(joint_source == 21083 and start == 40027 and end == 75991,
         'actual two-M0 affine-reserve failure')
    need(joint_drop < 5 <= joint_cost, 'joint affine drift fails on integral block')
    # The same literal parity formulas change on both required controls.
    controls = {str((a,b)):[list(map(str,macro_affine(w,a,b))) for w in MACROS]
                for a,b in ((3,-1),(5,1))}
    print(json.dumps({'affine':[list(map(str,pair)) for pair in affine],
                      'count':len(rows),'distinct_sources':len({r['p'] for r in rows}),
                      'max_paid_stop':max(r['priced_stop'] for r in rows),
                      'families':families,'retained_fixture':fixture,
                      'joint_affine_failure':{'p':joint_source,'block_start':start,
                                              'block_end':end,'drop':str(joint_drop),
                                              'cost':joint_cost},
                      'controls':controls},indent=2))


if __name__ == '__main__':
    main()
