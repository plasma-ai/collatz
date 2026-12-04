"""Exact internal-floor source windows; author-recorded."""
from fractions import Fraction
from pathlib import Path
import argparse
import json
import sys

sys.set_int_max_str_digits(0)

OUT = Path(__file__).resolve().parents[1]/'output'/'construction'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def chain(x, J, d=3, c=1):
    n, A, T, C, minimum = x, 0, 0, 0, x
    rows = []
    for j in range(1, J + 1):
        K, local_A = n.bit_length(), 0
        while n != 1 and local_A < K:
            minimum = min(minimum, n)
            m = d * n + c
            a = (m & -m).bit_length() - 1
            C = d * C + c * (1 << A)
            A += a
            local_A += a
            T += 1
            n = m >> a
        require((n << A) == d**T * x + C, 'cumulative native identity')
        R = -(-x // minimum)
        row = dict(j=j, n=n, T=T, A=A, minimum=minimum, R=R,
                   carry_num=C, carry_den=d**T)
        if c > 0 and R*T < d*x:
            G = Fraction(R*T*x, d*x-R*T)
            require(0 <= Fraction(C, d**T) <= G, 'positive rational bound')
            row['bound'] = [G.numerator, G.denominator]
        elif c < 0:
            G = Fraction(R*T, d)
            require(0 <= Fraction(-C, d**T) <= G, 'negative bound')
            row['bound'] = [G.numerator, G.denominator]
        else:
            G = x*((1+Fraction(R,d*x))**T-1)
            require(0 <= Fraction(C,d**T) <= G, 'positive geometric bound')
            row['geometric_bound']=[G.numerator,G.denominator]
        rows.append(row)
        if n < x:
            break
    return rows


def bound(h, T, R, d=3, c=1):
    X = 1 << h
    if c < 0:
        return Fraction(R*T, d)
    require(R*T < d*X, 'rational-bound domain')
    return Fraction(R*T*X, d*X-R*T)


def cover_cell(z, h, T, A, R, U=None, d=3, c=1):
    """Necessary source interval at EXACT T,A and internal floor n_i>=x/R."""
    G = bound(h, T, R, d, c)
    D, N = d**T, z << A
    if c > 0:
        lo = -(-(N*G.denominator-D*G.numerator)//(D*G.denominator))
        hi = (N-1)//D
    else:
        lo = N//D+1
        hi = (N*G.denominator+D*G.numerator)//(D*G.denominator)
    lo = max(lo, 3, (1 << h)+1)
    hi = min(hi, (1 << (h+1))-1, z, z if U is None else U)
    lo += (1-lo) % 2
    hi -= (hi-1) % 2
    return lo, hi


def self_test(bits):
    counters = []
    for d,c in ((3,1),(3,-1),(5,1)):
        checked, small_cases, deep = 0, 0, 0
        for x in range(3, 1 << bits, 2):
            for r in chain(x, 5, d, c):
                if r['n'] < x:
                    continue
                R,T = r['R'],r['T']
                h=x.bit_length()-1
                if c>0 and R*T >= d*(1 << h):
                    exact=Fraction(r['carry_num'],r['carry_den'])
                    geometric=x*((1+Fraction(R,d*x))**T-1)
                    require(exact<=geometric,'omitted rational cell has geometric bound')
                    deep += 1
                    continue
                lo,hi=cover_cell(r['n'],h,T,r['A'],R,d=d,c=c)
                require(lo<=x<=hi, (d,c,x,r,lo,hi))
                q=Fraction(abs(r['carry_num']),r['carry_den'])
                require(q<=bound(h,T,R,d,c),'binade envelope')
                checked+=1
                if R==1: small_cases+=1
        counters.append(dict(d=d,c=c,bits=bits,checked=checked,
                             unit_floor=small_cases,domain_omitted=deep))
    return counters


def panel():
    originals=[1723519,1224961663,2081751768559,
               6852539645233079741799,7219136416377236271195,
               2**3000-1,4934522710657]
    witnesses=[493122600554790303,739683900832185455,986245201109580607,
               1479367801664370911,1972490402219161213]
    records=[180352746940718527,1236472189813512351,2602714556700227743,
             274133054632352106267,1378299700343633691495,
             1735519168865914451271,1765856170146672440559,2358909599867980429759]
    controls=[(5,3,-1),(17,3,-1),(13,5,1),(17,5,1),(27,5,1)]
    result={'sources':[]}
    for x,d,c in [(x,3,1) for x in originals+witnesses+records+[27]]+controls:
        rows=chain(x,16,d,c)
        unpaid=[r for r in rows if r['n']>=x]
        row=dict(x=x,d=d,c=c,first_boundary_descent=(rows[-1]['j'] if rows[-1]['n']<x else None),
                 unpaid_blocks=len(unpaid),max_R=max([r['R'] for r in unpaid],default=1),
                 max_T=max([r['T'] for r in unpaid],default=0),rows=rows)
        result['sources'].append(row)
        print('source',str(x) if x.bit_length()<100 else f'2^{x.bit_length()}-1',
              'map',d,c,'boundary',row['first_boundary_descent'],
              'R',row['max_R'],'T',row['max_T'],flush=True)
    return result['sources']
