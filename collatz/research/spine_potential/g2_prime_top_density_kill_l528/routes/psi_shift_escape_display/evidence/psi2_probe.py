#!/usr/bin/env python3
"""Exact finite psi2 display and H2_2-intersection check."""
import argparse, json, math, pathlib, time
from fractions import Fraction
from itertools import product

A,B,C=(2,1),(3,1),(4,2)

def p2(exp):
    return Fraction(1<<exp) if exp>=0 else Fraction(1,1<<(-exp))

def band_word(c_param,nblocks):
    lg3=math.log2(3)
    f=lambda j:(j+c_param*math.log2(j+2))/(lg3-1)
    blocks=[]; prev=math.ceil(f(0))
    for j in range(1,nblocks+1):
        cur=math.ceil(f(j)); blocks.append((max(1,cur-prev),1)); prev=cur
    return blocks

def separator_word(bits):
    return [token for bit in bits for token in (C,B if bit else A)]

def thue_morse(n): return tuple(bin(i).count('1')&1 for i in range(n))

def check_word(blocks, stats, V=2):
    D=N=c=cflip=0
    states=[]
    for d,g in blocks:
        # state after the current block, also retaining sign-flipped carry
        oldN=N
        c=3**d*c+(1<<oldN)*(3**d-2**d)
        cflip=3**d*cflip-(1<<oldN)*(3**d-2**d)
        D+=d; N+=d+g
        states.append((D,N,c,cflip,g))
    for idx,(D,N,c,cflip,gcur) in enumerate(states[:-1],start=1):
        dnext=blocks[idx][0]
        q=3**D; M=1<<N; Md=M<<dnext
        n=(-c*pow(q,-1,M))%M or M
        endpoint=(q*n+c)//M
        nplus=(-(c+M)*pow(q,-1,Md))%Md or Md
        assert nplus>=n and (nplus-n)%M==0
        t=(nplus-n)//M
        assert 0<=t<(1<<dnext)
        assert t==(-(endpoint+1)*pow(q,-1,1<<dnext))%(1<<dnext)
        num=q*nplus+c+M
        assert num%Md==0
        G=num//Md
        Z=Fraction(G*M,q)
        Gamma=Fraction(c,q); Phi=n+Gamma; eps=Fraction(M,q)
        lhs=(1<<dnext)*Z; rhs=Phi+t*M+eps
        assert lhs==rhs and Z>0 and Phi>0 and eps>0
        stats['prefixes']+=1
        stats['t_nonzero']+=int(t!=0)
        h2=(3*dnext<=2*gcur+5*V)
        stats['h2']+=int(h2)
        stats['intersection']+=int(h2 and t!=0)
        stats['nonzero_outside_h2']+=int((not h2) and t!=0)
        if h2 and t!=0:
            # First lower bound from D3/H2, then the two exponent comparisons.
            assert Z>=p2(N-dnext)
            exponent=3*N-2*gcur-5*V
            assert Z**3>=p2(exponent)
            assert 3*N-(2*gcur+5*V)>=N-5*V
            assert N-5*V>=2*idx-5*V
            stats['display_checks']+=1
        # Mutation teeth target the exact D3 display.
        if lhs!=Phi+t*M: stats['mutation_rejections']['drop_epsilon']+=1
        phi_flip=Fraction(n)+Fraction(cflip,q)
        if lhs!=phi_flip+t*M+eps: stats['mutation_rejections']['flip_deposit']+=1
        if (1<<(dnext-1))*Z!=rhs: stats['mutation_rejections']['halve_scale']+=1

def empty_stats():
    return {'words':0,'prefixes':0,'h2':0,'t_nonzero':0,'intersection':0,
            'nonzero_outside_h2':0,'display_checks':0,
            'mutation_rejections':{'drop_epsilon':0,'flip_deposit':0,'halve_scale':0}}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--V',type=int,default=2)
    ap.add_argument('--max-all-length',type=int,default=5)
    ap.add_argument('--max-separator-macros',type=int,default=8)
    ap.add_argument('--max-seconds',type=float,default=300)
    a=ap.parse_args(); assert (a.V,a.max_all_length,a.max_separator_macros)==(2,5,8)
    start=time.monotonic(); ensembles={}

    s=empty_stats(); alphabet=[(d,g) for d in (1,2,3,4) for g in (1,2)]
    for L in range(1,a.max_all_length+1):
        for word in product(alphabet,repeat=L):
            check_word(list(word),s,a.V); s['words']+=1
    ensembles['all_blocks_d1to4_g1to2_len1to5']=s

    s=empty_stats()
    for m in range(1,a.max_separator_macros+1):
        for bits in product((0,1),repeat=m):
            check_word(separator_word(bits),s,a.V); s['words']+=1
    ensembles['separator_codes_macros1to8']=s

    s=empty_stats()
    for bits in ((0,)*40,(1,)*40,thue_morse(40)):
        check_word(separator_word(bits),s,a.V); s['words']+=1
    ensembles['separator_deep_40macros_three_words']=s

    s=empty_stats()
    for cpar in (2.0,1.5):
        check_word(band_word(cpar,60),s,a.V); s['words']+=1
    ensembles['greedy_bands_c2_c1p5_60blocks']=s

    total=empty_stats()
    for s in ensembles.values():
        for key in ('words','prefixes','h2','t_nonzero','intersection','nonzero_outside_h2','display_checks'):
            total[key]+=s[key]
        for k,v in s['mutation_rejections'].items(): total['mutation_rejections'][k]+=v
        s['nonzero_h2_fraction']=s['intersection']/s['t_nonzero'] if s['t_nonzero'] else None
    for k,v in total['mutation_rejections'].items(): assert v>0,(k,v)
    assert total['display_checks']==total['intersection']
    total['nonzero_h2_fraction']=total['intersection']/total['t_nonzero']
    elapsed=time.monotonic()-start
    if elapsed>a.max_seconds: raise TimeoutError('internal bound reached')
    result={'item':'D','driver_assertions':'PASS','outcome':'survived-probe','V':a.V,
            'ensembles':ensembles,'total':total,'elapsed_seconds':elapsed,
            'scope':'Exact finite e4 ensemble species; no inference about the infinite tail condition.'}
    here=pathlib.Path(__file__).resolve().parent
    (here/'verdict.json').write_text(json.dumps(result,indent=2)+'\n')
    with (here/'intersection_table.txt').open('w') as f:
        f.write('ensemble words prefixes h2 t_nonzero intersection nonzero_outside_h2 fraction\n')
        for name,s in ensembles.items():
            f.write(f"{name} {s['words']} {s['prefixes']} {s['h2']} {s['t_nonzero']} "
                    f"{s['intersection']} {s['nonzero_outside_h2']} {s['nonzero_h2_fraction']:.9f}\n")
        f.write('mutations '+json.dumps(total['mutation_rejections'],sort_keys=True)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
