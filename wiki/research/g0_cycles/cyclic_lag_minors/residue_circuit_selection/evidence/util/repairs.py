"""Restricted floor bounds and exact first tests of the induced {1,2} map."""
from checks import require
import circuit_paths
import json
import math
from fractions import Fraction as F
from pathlib import Path
from audit import source, ASSET

HERE = circuit_paths.OUTPUT


def log_interval(x, terms=180):
    x2=x*x
    power=x
    total=F(0)
    for j in range(terms):
        total+=2*power/(2*j+1)
        power*=x2
    return total,total+2*power/((2*terms+1)*(1-x2))


def explicit_fb():
    A,K=325919355854421968365,205632218873398596256
    lo2,hi2=log_interval(F(1,3))
    lo32,hi32=log_interval(F(1,5))
    lo3,hi3=lo2+lo32,hi2+hi32
    lo,hi=A*lo2-K*hi3,A*hi2-K*lo3
    require(0 < lo < hi < 1, 'repairs.py: 0 < lo < hi < 1')
    require((1 - F(1, 2 ** 200)) * (1 - hi) / hi > 2 ** 73, 'repairs.py: (1 - F(1, 2 ** 200)) * (1 - hi) / hi > 2 ** 73')
    require(1 / lo < 2 ** 74, 'repairs.py: 1 / lo < 2 ** 74')
    require((1 - hi / K) * K / (3 * hi) > 2 ** 139, 'repairs.py: (1 - hi / K) * K / (3 * hi) > 2 ** 139')
    require(K / (3 * lo) < 2 ** 140, 'repairs.py: K / (3 * lo) < 2 ** 140')
    require(math.gcd(A, K) == 1 and K > 400, 'repairs.py: math.gcd(A, K) == 1 and K > 400')
    # H > 2^18431 already for K>=1, so C<H follows from the previous line.
    return {'A':A,'K':K,'Y_bounds_bits':[73,74],'C_bounds_bits':[139,140],
            'exact_log_terms':180,'ones':2*K-A,'twos':A-K}


def induced(w,mu=3,c=1):
    require(mu == 3 and set(w) <= {1, 2}, 'repairs.py: mu == 3 and set(w) <= {1, 2}')
    require(all((not w[i] == w[i - 1] == 1 for i in range(len(w)))), 'repairs.py: all((not w[i] == w[i - 1] == 1 for i in range(len(w))))')
    # Begin at a boundary after an exponent two.
    start=next((i+1)%len(w) for i,a in enumerate(w) if a==2)
    ww=w[start:]+w[:start]
    D,ns=source(ww,mu,c)
    xs=[F(n,D) for n in ns]
    i=0; blocks=[]; coordinates=[]
    while i<len(ww):
        u=(xs[i]-c)/6
        if ww[i]==1:
            require(ww[i + 1] == 2, 'repairs.py: ww[i + 1] == 2')
            j=i+2
            nxt=(9*u+c)/8
            blocks.append('E')
        else:
            j=i+1
            nxt=3*u/4
            blocks.append('C')
        require(nxt == (xs[j % len(ww)] - c) / 6, 'repairs.py: nxt == (xs[j % len(ww)] - c) / 6')
        coordinates.append(u)
        i=j
    require(coordinates, 'repairs.py: coordinates')
    return {'blocks':''.join(blocks),'coordinate_min':str(min(coordinates)),
            'all_integral':all(u.denominator==1 for u in coordinates),
            'ordinary_domain_C_mod4':[int(u)%4 for u,b in zip(coordinates,blocks) if b=='C' and u.denominator==1],
            'ordinary_domain_E_mod8':[int(u)%8 for u,b in zip(coordinates,blocks) if b=='E' and u.denominator==1]}


def repetition(w):
    """The E=(1,2) repetition floor exceeds the specified one-run floor class."""
    D,ns=source(w)
    L=0
    while 2*L+1<len(w) and w[2*L:2*L+2]==[1,2]:
        L+=1
    require(L > 0, 'repairs.py: L > 0')
    u=F(ns[0],D)+5
    require(9 * u / 8 - 5 == F(ns[2], D), 'repairs.py: 9 * u / 8 - 5 == F(ns[2], D)')
    required=1 << (3*L+1)
    return {'word_totals':[sum(w),len(w)],'E_repetitions':L,
            'single_one_run_floor_holds':all(F(n,D)+1>=4 for n,a in zip(ns,w) if a==1),
            'new_floor_fails':u<required,'log2_repetition_deficit':3*L+1-(math.log2(u.numerator)-math.log2(u.denominator)),
            'induced':induced(w)}


def circuit_coordinates(w,c=1):
    D,ns=source(w,c=c)
    K=len(w);checked=0
    for j in range(K):
        if w[j-1]<2:continue
        L=0
        while w[(j+L)%K]==1:L+=1
        a=w[(j+L)%K];end=(j+L+1)%K;Lp=0
        while w[(end+Lp)%K]==1:Lp+=1
        u0=ns[j]+c*D;u1=ns[end]+c*D
        lhs=u1*2**(L+1+a+Lp)
        rhs=(3**(L+1)*u0+c*D*(2**(a-1)-1)*2**(L+1))*2**(Lp+1)
        require(lhs == rhs, 'repairs.py: lhs == rhs')
        checked+=1
    return checked


def main():
    fb=explicit_fb()
    # Y>=X_V does not imply the strict premise m>X_V on the trivial odd word.
    D,ns=source([2]); require(D == 1 and ns == [1], 'repairs.py: D == 1 and ns == [1]')
    boundary={'word':[2],'Y':1,'minimum':1,'X_V':1,
              'violates_strict_V':True,'repair':'Require Y>X_V, or separately m>X_V.'}
    # At ordinary positive nontrivial boundary labels x=6u+1, u>0 integer.
    # The E map is not a two-odd standard unit Collatz word: at exponent sum 3,
    # the two candidate words have affine numerators 5 and 7, never 1.
    numerators=[]
    for a in [1,2]:
        S=3+(1<<a)
        numerators.append(S)
    require(numerators == [5, 7], 'repairs.py: numerators == [5, 7]')
    examples=[]
    for A,K in [(27,17),(46,29),(65,41),(485,306)]:
        countE=2*K-A; countC=2*A-3*K
        require(countE > 0 and countC > 0, 'repairs.py: countE > 0 and countC > 0')
        examples.append(repetition([1,2]*countE+[2]*countC))
    native=induced([1,2],c=-1)
    require(native['coordinate_min'] == '1' and native['all_integral'], "repairs.py: native['coordinate_min'] == '1' and native['all_integral']")
    asset=json.loads(ASSET.read_text())
    circuit_checks=[]
    for name,w,mu,c in asset['sources']:
        if mu==3:
            circuit_checks.append({'name':name,'c':c,'blocks':circuit_coordinates(w,c)})
    for rec in asset['long']:
        circuit_checks.append({'name':'long trial '+str(rec['trial']),'c':1,
                               'blocks':circuit_coordinates(rec['word'])})
    # Actual ordinary prefix: 27 --(1,2)--> 31, then four one-exponents.
    require(F(27 + 1, 2 ** 2) == 7 and F(31 + 1, 2 ** 5) == 1, 'repairs.py: F(27 + 1, 2 ** 2) == 7 and F(31 + 1, 2 ** 5) == 1')
    require(F(9 * 7 + 1, 2 ** 6) == 1, 'repairs.py: F(9 * 7 + 1, 2 ** 6) == 1')
    data={'FB_endpoint_counterexample':boundary,'certified_HI':fb,
          'renormalized_branches':{'C':'3u/4','E':'(9u+c)/8','coordinate':'(x-c)/6'},
          'standard_unit_two_odd_numerators_at_A3':numerators,
          'native_3x_minus1_at5':native,'E_repetition_controls':examples,
          'circuit_coordinate_formula':'u_next=(3^(L+1)u+c(2^(a-1)-1))/2^(a+L_next)',
          'circuit_coordinate_checks':circuit_checks,
          'ordinary_prefix_circuit_test':{'n':27,'n_next':31,'L':1,'a':2,'L_next':4,'u':7,'u_next':1}}
    (HERE/'repairs.json').write_text(json.dumps(data,indent=2))
    print(json.dumps(data,indent=2))


if __name__=='__main__':
    main()
