"""Exact annular valuation identities and counterexamples.

All obligations are finite and run by default, including under -O. The
infinite periodic-control formulas rest on the checked period and the written
algebra; no fixed-annulus all-time upper bound is certified.
"""
import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser
from util import floors, packets, seed_lattice, trie

HERE = Path(__file__).resolve().parent


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def residuals():
    tested = 0
    for z in range(1, 10001):
        v, c = divmod(z, 4)
        x, y, d = z, 9*z+2, -2
        mismatches = 0
        for _ in range(2):
            change = (x & 1)-(y & 1)
            d += change
            mismatches += change*change
            x, y = step(x), step(y)
        rows = ((v,27*v+2,-3),(3*v+1,81*v+26,-3),
                (3*v+2,9*v+5,-1),(9*v+8,27*v+22,-1))
        require((x,y,d)==rows[c] and mismatches==1, ('residual row',z))
        tested += 1
    for n in range(2, 4097, 2):
        a = floors.val(n//2+1)
        u = (n//2+1)//(1<<a)
        x,y,d=n,n+1,0
        for _ in range(a+3):
            d += (x&1)-(y&1)
            x,y=step(x),step(y)
        if (3**a*u)%4==3:
            require(x==y and d==0, ('merge',n))
        else:
            z=(3**a*u-1)//4
            require((x,y,d)==(z,9*z+2,-2), ('first residual',n))
            epsilon=1 if a%2==0 else 3
            c=(1<<(a+1))*epsilon-2
            j=(n-c)//(1<<(a+3))
            require(n==c+(1<<(a+3))*j and z==3**a*j+(3**a*epsilon-1)//4,
                    ('original cylinder',n))
        tested += 1
    return {'literal_transitions':tested}


def exact_floors():
    counts=0
    for k in range(11):
        n=1<<k
        for h in range(21):
            _,_,tested=floors.annulus(n,h)
            counts += tested
    return {'annulus_time_pairs':231,'count_and_coincident_checks':counts}


def phi(n,h):
    rows=[floors.trace(x,h) for x in range(n,2*n+1)]
    total=F(0)
    for (X,A),(Y,B) in zip(rows,rows[1:]):
        d=A-B; r=floors.val(X+1)-floors.val(Y+1)
        hsep=floors.val((X+1)-3**d*(Y+1)) if d>=0 else floors.val(3**(-d)*(X+1)-(Y+1))
        G=F(0) if hsep is None else F(12,1<<hsep)
        total+=(d+r)**2+r*r-G
    return total/n


def collected_witnesses():
    short=trie.collect(16,3)
    late=trie.collect(16,33)
    for key,value in {'S':'9/4','Q':'81/8','G':'45/8','Lambda':'9/4',
                      'exact_terminal_tail':'-77/32'}.items():
        require(short[key]==value, ('short witness',key))
    for key,value in {'S':'191/8','Q':'709/16','G':'6','Lambda':'75/4',
                      'sum_p':'231/16','twice_sum_Gamma':'41/8',
                      'exact_terminal_tail':'-267/64',
                      'raw_positive_charge':'721/8','raw_negative_charge':'-265/4',
                      'collected_positive_charge':'459/8','collected_negative_charge':'-67/2'}.items():
        require(late[key]==value, ('late witness',key))
    require(phi(16,3)==F(9,2)>3, 'centered unit-slope failure')
    require(phi(8,2)-phi(8,0)==F(9,4)>2, 'initial-centered failure')
    require(phi(4,6)-phi(4,4)==F(53,16)>2, 'two-step centered failure')
    require([floors.trace(n,3)[0] for n in range(16,33)]==
            [2,20,7,22,8,8,26,80,3,29,10,31,11,11,35,107,4], 'printed endpoints')
    require([floors.trace(n,3)[1] for n in range(16,33)]==
            [0,2,1,2,1,1,2,3,0,2,1,2,1,1,2,3,0], 'printed odd counts')
    return {'short':short,'late':late}


def pole_packets():
    for c in (1,5):
        for n in range(1,65):
            left,right=packets.trajectory(n,40,c),packets.trajectory(n+1,40,c)
            r0=left[0]['a']-right[0]['a']
            W=0; self_term=0; cross=0; prior_w=None
            for H in range(1,41):
                w=left[H-1]['reset']-right[H-1]['reset']
                cross+=2*W*w; W+=w; self_term+=w*w
                if prior_w is not None:
                    require(prior_w*w<=0, ('adjacent reset sign',n,H,c))
                prior_w=w
                d=left[H]['A']-right[H]['A']; r=left[H]['a']-right[H]['a']
                require((d+r)**2+r*r-2*r0*r0==
                        2*r0*W+self_term+cross+r*r-r0*r0,
                        ('packet identity',n,H,c))
    left,right=packets.trajectory(18,3),packets.trajectory(19,3)
    require([left[t]['reset']-right[t]['reset'] for t in range(3)]==[1,0,3],
            'ordinary same-sign cross-run witness')
    left,right=packets.trajectory(2,35,5),packets.trajectory(3,35,5)
    for t in range(5,21):
        require((left[t]['x'],right[t]['x'])==(left[t+15]['x'],right[t+15]['x']),
                ('periodic pair',t))
    period=[left[t]['reset']-right[t]['reset'] for t in range(5,20)]
    require(period==[0,1,0,0,-2,0,0,1,0,-3,1,0,0,1,-3], 'period word')
    require(sum(period)==-4 and sum(w*w for w in period)==26, 'period sums')
    for m in range(25):
        H=5+15*m
        left,right=packets.trajectory(2,H,5),packets.trajectory(3,H,5)
        w=[left[t]['reset']-right[t]['reset'] for t in range(H)]
        d=left[H]['A']-right[H]['A']; r=left[H]['a']-right[H]['a']
        require((d,r,sum(w),sum(v*v for v in w),sum(w)**2-sum(v*v for v in w),
                 (d+r)**2+r*r)==
                (-4*m-2,-3,-4*m-2,26*m+10,16*m*m-10*m-6,(4*m+5)**2+9),
                ('periodic closed formulas',m))
    return {'period':period,'formulas_checked_at':25,'annular_quadratic_lower_limit':'8/225'}


def main():
    evidence_parser(__doc__).parse_args()
    checker=Checker()
    data={}
    for name,operation in [('residuals',residuals),('floor identities',exact_floors),
                           ('collected counterexamples',collected_witnesses),
                           ('pole and packet controls',pole_packets),
                           ('fixed seed and ideal powers',seed_lattice.certificates)]:
        try:
            data[name]=operation()
            checker.check(name,True)
        except (ArithmeticError,RuntimeError,ValueError) as error:
            checker.check(name,False,str(error))
    output=HERE/'output'
    output.mkdir(exist_ok=True)
    (output/'results.json').write_text(json.dumps(data,indent=2)+'\n')
    print('Finite checks only. The original-annulus all-time estimate remains open.')
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
