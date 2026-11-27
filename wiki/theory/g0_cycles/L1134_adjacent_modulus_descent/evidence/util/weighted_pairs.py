"""Source-qualified all-weight checks on two explicit swaps of the L1057 word.

The imported exact helpers do not prove their published logarithm premises.
Full finite remainders run by default; quick coverage is explicitly reduced.
"""

from fractions import Fraction
from itertools import combinations, product
import importlib.util
import json

from .transfer import WORD_PATH, require, tables, local_residue, envelope, upper_table


def verify(swap, moduli, *, full=True):
    source=WORD_PATH.parent.parent/'main.py'
    spec=importlib.util.spec_from_file_location('l1057_exact_helpers',source)
    lib=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lib)
    w=json.loads(WORD_PATH.read_text())
    i_swap,j_swap=swap
    w[i_swap],w[j_swap]=w[j_swap],w[i_swap]
    rs,d=lib.rotations(w)
    require(min(rs)>d and max(rs)<2**20*min(rs) and max(rs)<2**512,
            'all source-application input bounds')
    require(len(set(rs))==len(rs) and all(r%2 and r%3 for r in rs),
            'distinct local units')
    if full:lib.finite_remainder(rs,d)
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
    if full:lib.mixed_remainder(rs,d,bound)
    fixed={}
    for modulus in moduli:
        tab=tables(rs,d,modulus)
        best=min((left[0]+tab[-r%modulus][0],tuple(sorted(left[1:]+tab[-r%modulus][1:])))
                 for r,left in tab.items() if -r%modulus in tab)
        fixed[modulus]={"minimum_sum_over_M":str(Fraction(best[0],modulus*d)),
                        "indices":best[1],"certificate":best[0]<modulus*d,
                        "pair_support":len(tab)}
    require(not fixed[moduli[0]]['certificate'],'fixed M has no strict complementary match')
    require(any(fixed[m]['certificate'] for m in moduli[1:]),
            'variable M restores a certificate')
    before=json.loads(WORD_PATH.read_text())
    indices=fixed[moduli[0]]['indices']
    original_residues=[local_residue(before,i,4,7)[0] for i in indices]
    new_residues=[local_residue(w,i,4,7)[0] for i in indices]
    require(original_residues==new_residues,'preserved local congruence pattern')
    result = {"swap":swap,"tail_least_exponents":[least2,least3],
                      "mixed_cutoff":bound,"eta_lower":str(eta_floor),
                      "worst_pair":worst,"fixed_moduli":fixed,
                      "preserved_local_residues":new_residues,
                      "finite_remainders_rerun":full,
                      "standing":"Conditional on the published logarithm bounds as in L1057; author check only."}

    _, upper, _, _ = envelope(w)
    envelope_bounds = {}
    for modulus in moduli[1:]:
        rest, a, b = modulus, 0, 0
        while rest % 2 == 0:
            rest //= 2
            a += 1
        while rest % 3 == 0:
            rest //= 3
            b += 1
        require(rest == 1, "smooth modulus")
        residues = [local_residue(w, i, a, b)[0] for i in range(len(w))]
        matches = upper_table(residues, upper, modulus)
        require(bool(matches), "height envelope also supplies the repairing certificate")
        envelope_bounds[modulus] = min(-(-v.numerator // v.denominator) for v in matches.values())
    result["envelope_upper_bounds"] = envelope_bounds
    return result
