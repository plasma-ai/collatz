"""Reconstruct the retained complete-word constructions and their exact limits.

No generated search result is used as a premise.  All source inputs come
from the complete corpus fixture; candidate words are generated afresh.
"""
from fractions import Fraction as F
from math import comb,gcd,lcm
import json

from global_block_probe import (HERE,OWNER,full_target,initial_pair,need,numerator,
    literal_word,period,rational_source,signed_num)
from coupled_word_transport import transport
from dense_transport_completion import GEN_A,GEN_B,NEG_A,NEG_B,make,signed_dp


def reverse_counts(word,H,q):
    # Independent backward recursion in z=J/2^prefix, rather than in J.
    states={(0,0):1}
    inv3=pow(3,-1,q)
    for a in reversed(word):
        nxt={}
        for (r,count),number in states.items():
            for sign in ([1,-1] if a>H else [1]):
                old=(sign*pow(2,a,q)*r+1)*inv3%q
                key=old,count+(sign<0)
                nxt[key]=nxt.get(key,0)+number
        states=nxt
    return {count:number for (r,count),number in states.items() if r==0}


def physical_check(H,a,b,flags,f):
    w=literal_word(H,a+b,flags)
    x=F(f*numerator(w),(1 << sum(w))-3**len(w))
    need(x.denominator==1 and x.numerator>0 and x.numerator%2,
         'independent literal fixed-point formula')
    states=[]; z=x.numerator
    for e in w:
        states.append(z)
        nz,rem=divmod(3*z+f,1 << e)
        need(rem==0 and nz%2 and nz>0,'all exact physical valuations')
        z=nz
    need(z==x,'literal complete closure')
    out=full_target(H,a,b,{j for j in flags if j<len(a)},
                    {j-len(a) for j in flags if j>=len(a)},f)
    need(out is not None and max(states)==out['maximum'] and
         min(states)==out['minimum'] and period(w)==out['period'],
         'paired inverse grid agrees with independent physical reconstruction')
    return out


def controls():
    def loop(p,f,states,exponents):
        for j,e in enumerate(exponents):
            need(p*states[j]+f==(1 << e)*states[(j+1)%len(states)],
                 'literal sign/multiplier control')
    minus5=[5,7]; ex5=[1,2]
    minus17=[17,25,37,55,41,61,91]; ex17=[1,1,1,2,1,1,4]
    for states,ex in [(minus5,ex5),(minus17,ex17)]:
        loop(3,-1,states,ex);loop(3,1,[-x for x in states],ex)
    loop(5,1,[13,33,83],[1,1,5])
    loop(5,1,[17,43,27],[1,3,3])
    need(3*213+1==(1 << 7)*5 and 3*35+1==2*53,'local unequal-valuation transition')
    # Natural multiplier-five word version, using its two ordinary cycles
    # to supply the minus-collision generator.
    a,b=[2,3,4,3,1,2],[3,7,1,2,1,1]
    ta,tb=[1,1,5],[1,3,3]
    need(numerator(b,5)-numerator(a,5)==4*((1 << 15)+5**6),
         'multiplier-five plus collision')
    need(numerator(tb,5)-numerator(ta,5)==4*((1 << 7)-5**3),
         '13 and 17 supply multiplier-five minus collision')
    for _ in range(4):
        a+=ta;b+=tb
        need(numerator(b,5)-numerator(a,5)==4*((1 << sum(a))+5**len(a)),
             'natural multiplier-five concatenation identity')
    return dict(literal_cycles=6,local_transition=True,p5_transports=4)


def run():
    item=next(x for x in json.loads((OWNER/'assets/complete_sources.json').read_text())
              if x['name']=='active_sum_and_difference')
    H,f=item['H'],item['forcing']
    need(H == 4 and len(str(f)) == 463, 'exact retained forcing and height')
    _,_,reference_ell,reference_sigma = initial_pair(H,item['gamma']*2,set(item['flags']))
    need(f == lcm(reference_ell.denominator,reference_sigma.denominator),
         'reference forcing rederived as the exact minimum odd denominator')
    old_order=[]
    for j in range(24):old_order+=['G']+['N']*(3 if j%3==0 else 4)
    olda,oldb=make(old_order)
    _,oldflags=signed_dp(olda+oldb,H,5,21)
    need(tuple(oldflags) == (2,76,90,102,116,130,142,156,170,182,196,210,
         222,236,250,262,276,290,302,316,326), 'retained primitive-source flags')
    old=physical_check(H,olda,oldb,set(oldflags),f)
    original = physical_check(H,item['gamma'],item['gamma'],set(item['flags']),f)
    first = physical_check(H,olda,oldb,{2},f)
    need(original['period'] == first['period'] == 1304 and
         original['maximum']//f == 469044 and first['maximum']//f == 95103 and
         first['minimum']//f == 47 and first['maximum'] < original['maximum'],
         'complete first descent from the retained repeated source')
    basea=[1,1,1,1,1,3,2,2,1,3]
    baseb=[3,1,1,3,1,1,2,1,1,2]
    need((numerator(basea),numerator(baseb))==(90473,339643),'complete new base numerators')
    order=[]
    for j in range(27):order+=['G']+['N']*(2 if j in [0,7,14,21] else 3)
    order=order[17:]+order[:17]
    a,b=basea[:],baseb[:]
    for s in order:
        a,b=transport(a,b,GEN_A if s=='G' else NEG_A,
                      GEN_B if s=='G' else NEG_B,2)
    X,Y,B=1 << 517,3**326,1 << H
    D,M=X*X-Y*Y,X*X+Y*Y
    need(((X-Y)//gcd(X-Y,f*(B+1)), (X+Y)//gcd(X+Y,f*(B+1)),
          M//gcd(M,f*(B-1))) == (7,X+Y,5), 'full original residual moduli')
    need(numerator(b)-numerator(a)==2*(X+Y),'complete cyclotomic factor cancellation')
    need((numerator(a)+2*X)%7==0,'complete residual sum cancellation')
    number,flags=signed_dp(a+b,H,5,21)
    need(tuple(flags) == (88,100,112,124,134,146,158,170,182,194,206,
         216,228,240,252,264,276,286,298,310,322), 'retained target flags')
    target=physical_check(H,a,b,set(flags),f)
    need(number==comb(27,21)==296010,'every 21-flag choice has signed cancellation')
    backward=reverse_counts(a+b,H,5)
    for r in range(1,28,2):
        need(backward.get(r,0)==comb(27,r),'independent backward flag count')
    # Each generator fixes z=2 on the left modulo five, even if its
    # admissible high letter is flagged.  On the right G is the identity
    # and N multiplies z by three.  The base has z_left=z_right=2.
    for fs in [set(),{4}]:
        eps=(-1)**len(fs)
        out=(eps*3**6*2+signed_num(GEN_A,fs))*pow(2,-10,5)%5
        need(out==2,'G fixes the signed residue with either flag option')
    need((3**2*2+signed_num(NEG_A,set()))*pow(2,-3,5)%5==2,
         'N fixes the left residue')
    for z in range(5):
        need((3**6*z+signed_num(GEN_B,set()))*pow(2,-10,5)%5==z,'G right identity')
        need((3**2*z+signed_num(NEG_B,set()))*pow(2,-3,5)%5==3*z%5,'N right multiplier')
    need((-numerator(basea)*pow(2,-16,5))%5==2 and
         (-numerator(baseb)*pow(2,-16,5))%5==2,'base residues')
    need((Y*pow(X,-1,5)*2+2*pow(3,77,5))%5==0,'whole signed conductor')
    pairs,sums,diffs=rational_source(H,a+b,set(flags),f=f)
    theta=F((B-1)*D,(B+1)*M)
    lower=min(sums)*(1-theta)/(2*B)
    need(lower>67*f and max(sums)<63478*f<old['maximum'],
         'uniform positive lower and rank upper bounds for every odd twist')
    need(period(a+b)==period(olda+oldb)==652 and old['period']==target['period']==1304,
         'both source and target have primitive normalized sums and literal words')
    need(F(sums[0],B+1).denominator==17,'target does not fold at the same forcing')
    # The new signed shortcut is genuinely confined to a small residual.
    unflagged_defect=7*((1 << 10)-3**6)+numerator(GEN_A)
    flagged_defect=7*((1 << 10)+3**6)-signed_num(GEN_A,{4})
    need((unflagged_defect,flagged_defect)==(3210,12150),'exact fixed-residue defects')
    q=gcd(unflagged_defect,flagged_defect)
    while q%2==0:q//=2
    while q%3==0:q//=3
    need(q==5,'common fixed-residue shortcut requires q dividing five')
    q1minus=(X-Y)//gcd(X-Y,B+1)
    q1signed=M//gcd(M,B-1)
    need((numerator(a)+2*X)%q1minus!=0,'full forcing-one sum is not supplied')
    need(signed_num(a+b,set(flags))%q1signed!=0,'full forcing-one difference is not supplied')
    # A unit commutator does not imply finite-clock residue coverage.
    r1=numerator(GEN_A+NEG_A);r2=numerator(NEG_A+GEN_A)
    need((r1,r2,r1-r2)==(17473,14263,3210) and gcd(3210,7)==1,
         'exact commutator')
    need({r1%7,r2%7}=={1,4} and ((1 << 13)-3**8)%7==0,
         'finite-clock support countercontrol')
    out=dict(controls=controls(),source_max_floor=old['maximum']//f,
        target_max_floor=target['maximum']//f,target_min_floor=target['minimum']//f,
        uniform_min_floor=int(lower//f),max_sum_floor=int(max(sums)//f),
        source_period=old['period'],target_period=target['period'],primitive_sum_period=652,
        actual_difference_bits=F(signed_num(a+b,set(flags)),M).denominator.bit_length(),
        total_odd_flag_options=2**26,twists_at_least_19=sum(comb(27,r) for r in range(19,28,2)),
        twenty_one_flag_options=number,mod_five_proof=True,
        forcing_one_residual_bits=[q1minus.bit_length(),q1signed.bit_length()],
        forcing_one_sum_denominator_bits=F(numerator(a)+2*X,X-Y).denominator.bit_length(),
        fixed_residue_limit=q,unit_commutator_support=[1,4],
        first_descent_max_floor=first['maximum']//f)
    (HERE/'press_validation.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
    return out


if __name__=='__main__':run()
