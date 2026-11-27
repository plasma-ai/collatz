"""Source-qualified all-weight check for the fixed-modulus transfer test.

Use --full to rerun the finite remainders as well as the infinite-tail
reductions and complete fixed-modulus four-sum minima. Published logarithm
theorems retain L1057's qualifications. No cached output is an input.
"""

from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import importlib.util
import argparse
import json

from transfer import WORD_PATH, require, tables, local_residue


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true')
    parser.add_argument('--swap',nargs=2,type=int,default=[195,264])
    parser.add_argument('--extra-swap',nargs=2,type=int,action='append',default=[])
    parser.add_argument('--spread-bits',type=int,default=20)
    parser.add_argument('--pair-only',action='store_true',
                        help='check the all-weight pair claim without the unrelated four-sum comparison')
    parser.add_argument('--moduli',nargs='+',type=int,default=[34992,62208])
    args=parser.parse_args()
    source=WORD_PATH.parent.parent/'main.py'
    spec=importlib.util.spec_from_file_location('l1057_exact_helpers',source)
    lib=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lib)
    w=json.loads(WORD_PATH.read_text())
    i_swap,j_swap=args.swap
    w[i_swap],w[j_swap]=w[j_swap],w[i_swap]
    for i_swap,j_swap in args.extra_swap:
        w[i_swap],w[j_swap]=w[j_swap],w[i_swap]
    rs,d=lib.rotations(w)
    require(20<=args.spread_bits<=64,'spread range keeps the axis thresholds valid')
    require(min(rs)>d and max(rs)<2**args.spread_bits*min(rs) and max(rs)<2**512,
            'all source-application input bounds')
    require(len(set(rs))==len(rs) and all(r%2 and r%3 for r in rs),
            'distinct local units')
    if args.full:
        lib.finite_remainder(rs,d)
        if args.spread_bits>20:
            ordered=sorted((r,i) for i,r in enumerate(rs))
            for a in range(1,args.spread_bits+1):
                for b in range(1,args.spread_bits+1):
                    n,_=lib.closest_scaled(ordered,1,2**a*3**b)
                    require(n is not None and n>=d,'enlarged same-sign mixed rectangle')
    order3,order2=2*3**79,2**94
    logs3=[lib.dlog_two_three_power(r,80) for r in rs]
    logs2=[lib.dlog_three_two_power(r,96) for r in rs]
    least2,least3=order3,order2
    for i,j,sgn in product(range(len(rs)),range(len(rs)),(1,-1)):
        exponent=(logs3[i]-logs3[j]+(0 if sgn==1 else order3//2))%order3
        if exponent:least2=min(least2,exponent)
        require(not 129<=exponent<10**12,'no 2-axis tail residue')
        if logs2[i][0]!=sgn*logs2[j][0]:continue
        exponent=(logs2[i][1]-logs2[j][1])%order2
        if exponent:least3=min(least3,exponent)
        require(not 65<=exponent<10**12,'no 3-axis tail residue')
    p,q=3864812267597295609689840565,2438425051595107335801557824
    theta=lib.log2(3)
    error=max(abs(q*t-p) for t in theta)
    logs=[lib.log2(r) for r in rs]
    eta=Fraction(1)
    worst=None
    for i,j in combinations(range(len(rs)),2):
        lo,hi=q*(logs[i][0]-logs[j][1]),q*(logs[i][1]-logs[j][0])
        margin=lib.integer_distance_lower(lo,hi)-10**20*error
        if margin<eta:eta,worst=margin,(i,j)
    require(eta>0,'positive simultaneous real-logarithm margin')
    bound=0
    while 3**bound*eta<=3*q:bound+=1
    require(bound<=80,'mixed tail begins within checked finite remainder')
    eta_floor=Fraction(eta.numerator*10**12//eta.denominator,10**12)
    require(eta>eta_floor and 3**bound*eta_floor>3*q,
            'displayed strict eta lower bound already proves the tail inequality')
    # The sole changed real-logarithm estimate is |a-t*log2(3)|<s+1,
    # hence a<2*t+s+1.  Heights and published-source constants are unchanged.
    require(lib.ln(2*10**20+args.spread_bits+1)[1]<62*lib.PREC,
            'same Matveev cutoff after enlarging the spread')
    if args.full:
        if args.spread_bits==20:
            lib.mixed_remainder(rs,d,bound)
        else:
            ordered=sorted((r,i) for i,r in enumerate(rs))
            best=None
            where=None
            for t in range(1,bound):
                for a in range(1,2*t+args.spread_bits+2):
                    n,pair=lib.closest_scaled(ordered,3**t,2**a)
                    require(n is not None and n>=d,'enlarged opposite-sign mixed remainder')
                    if best is None or n<best:best,where=n,(*pair,a,-t)
            print('Enlarged opposite-sign mixed remainder:',Fraction(best,d),where)
    if args.pair_only:
        print(json.dumps({'swap':args.swap,'extra_swaps':args.extra_swap,
                          'spread_bits':args.spread_bits,
                          'tail_least_exponents':[least2,least3],
                          'mixed_cutoff':bound,'eta_lower':str(eta_floor),
                          'worst_pair':worst,'finite_remainders_rerun':args.full,
                          'standing':'Conditional on the published logarithm bounds as in L1057; author check only.'},indent=2))
        return
    fixed={}
    for modulus in args.moduli:
        tab=tables(rs,d,modulus)
        best=min((left[0]+tab[-r%modulus][0],tuple(sorted(left[1:]+tab[-r%modulus][1:])))
                 for r,left in tab.items() if -r%modulus in tab)
        fixed[modulus]={"minimum_sum_over_M":str(Fraction(best[0],modulus*d)),
                        "indices":best[1],"certificate":best[0]<modulus*d,
                        "pair_support":len(tab)}
    require(not fixed[args.moduli[0]]['certificate'],'fixed M has no strict complementary match')
    require(any(fixed[m]['certificate'] for m in args.moduli[1:]),
            'variable M restores a certificate')
    before=json.loads(WORD_PATH.read_text())
    indices=fixed[args.moduli[0]]['indices']
    original_residues=[local_residue(before,i,4,7)[0] for i in indices]
    new_residues=[local_residue(w,i,4,7)[0] for i in indices]
    if args.spread_bits==20:
        require(original_residues==new_residues,'preserved local congruence pattern')
    print(json.dumps({"swap":args.swap,"extra_swaps":args.extra_swap,"spread_bits":args.spread_bits,"tail_least_exponents":[least2,least3],
                      "mixed_cutoff":bound,"eta_lower":str(eta_floor),
                      "worst_pair":worst,"fixed_moduli":fixed,
                      "preserved_local_residues":new_residues,
                      "finite_remainders_rerun":args.full,
                      "standing":"Conditional on the published logarithm bounds as in L1057; author check only."},indent=2))


if __name__=='__main__':
    main()
