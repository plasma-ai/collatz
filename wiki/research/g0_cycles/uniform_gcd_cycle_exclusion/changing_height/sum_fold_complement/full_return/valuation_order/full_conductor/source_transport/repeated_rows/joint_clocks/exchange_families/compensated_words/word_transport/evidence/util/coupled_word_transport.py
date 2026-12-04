"""Word-realized plus-conductor collisions, with complete source tests.

All completions keep the original forcing.  No collision alone is accepted
as an ordinary source, and no changed-forcing source is called E_min.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
import json

from global_block_probe import (HERE, full_target, initial_pair, literal_word,
    need, numerator, ordinary_source, period, rational_source, signed_num)


def flags_of(word, H, parity):
    hi = [j for j, a in enumerate(word) if a > H]
    for size in range(len(hi)+1):
        if (-1)**size == parity:
            for chosen in combinations(hi, size):
                yield set(chosen)


def transport(left, right, ta, tb, k):
    """Append two actual words preserving P(right)-P(left)=k*(X+Y)."""
    need(len(left)==len(right) and sum(left)==sum(right), 'same block clocks')
    need(len(ta)==len(tb) and sum(ta)==sum(tb), 'same tail clocks')
    X, Y = 1 << sum(left), 3**len(left)
    U, V = 1 << sum(ta), 3**len(ta)
    need(numerator(right)-numerator(left)==k*(X+Y), 'input plus collision')
    need(numerator(tb)-numerator(ta)==k*(U-V), 'tail minus collision')
    a, b = left+ta, right+tb
    need(numerator(b)-numerator(a)==k*(X*U+Y*V), 'transported plus collision')
    return a, b


def signed_residual(H, left, right, flags1, flags2, f):
    X, Y, B = 1 << sum(left), 3**len(left), 1 << H
    q = (X*X+Y*Y)//gcd(X*X+Y*Y,f*(B-1))
    J1, J2 = signed_num(left,flags1), signed_num(right,flags2)
    K = (-1)**len(flags2)*Y*J1+X*J2
    return q, K%q


def run():
    left0, right0 = [1,1,5,1,3,3], [6,3,1,1,1,2]
    k = 2
    left, right = left0, right0
    records, total_sources, joint, descents = [], 0, 0, 0
    best = None
    for r in range(27):
        if r:
            left, right = transport(left,right,[2,1],[1,2],k)
        n,b = len(left),sum(left)
        X,Y = 1 << b,3**n
        need(X>Y,'positive sum gain for retained range')
        per = dict(r=r,n=n,b=b,sources=0,unsigned=0,signed=0,lower=0,
                   above_forcing=0,both_actual_height=0,residuals=[],best=None)
        for H in [2,3,4]:
            B = 1 << H
            for side, gamma in enumerate([left,right]):
                # Old source has repeated sum; candidate sum consists of
                # the two explicitly different complete blocks.
                for eps2 in [-1,1]:
                    for old1 in flags_of(gamma,H,-eps2):
                        for old2 in flags_of(gamma,H,eps2):
                            oldflags = old1 | {n+j for j in old2}
                            old = ordinary_source(H,gamma,oldflags)
                            f = old['f']
                            qm = (X-Y)//gcd(X-Y,f*(B+1))
                            qp = (X+Y)//gcd(X+Y,f*(B+1))
                            qM = (X*X+Y*Y)//gcd(X*X+Y*Y,f*(B-1))
                            per['sources'] += 1
                            per['above_forcing'] += old['minimum']>f
                            per['residuals'].append([qm,qM])
                            actual_d = F(signed_num(gamma*2,oldflags),X*X+Y*Y).denominator
                            per['both_actual_height'] += (B-1)%actual_d==0
                            good_u = (numerator(left)+numerator(right))%qm==0
                            need((numerator(left)-numerator(right))%qp==0,
                                 'transport keeps full plus conductor')
                            # Since old numerator is divisible by qm, the
                            # complete remaining unsigned condition is qm|k.
                            need(good_u == (k%qm==0),'exact residual-minus obstruction')
                            per['unsigned'] += good_u
                            if not good_u:
                                continue
                            for fs1 in flags_of(left,H,-eps2):
                                for fs2 in flags_of(right,H,eps2):
                                    q,rem=signed_residual(H,left,right,fs1,fs2,f)
                                    need(q==qM,'unchanged signed residual')
                                    if rem:
                                        continue
                                    target=full_target(H,left,right,fs1,fs2,f)
                                    need(target is not None,'both conductors suffice only for actual words')
                                    per['signed']+=1
                                    lower=(target['period'],target['maximum']) < (old['period'],old['maximum'])
                                    per['lower']+=lower
                                    if lower:
                                        row=dict(H=H,r=r,old_side=side,forcing=f,
                                            old_flags=sorted(oldflags),left=left,right=right,
                                            flags1=sorted(fs1),flags2=sorted(fs2),
                                            source_rank=[old['period'],old['maximum']],
                                            source_min=old['minimum'],target=target,
                                            residuals=[qm,qp,qM],actual_difference_d=actual_d)
                                        if per['best'] is None or target['maximum']<per['best']['target']['maximum']:
                                            per['best']=row
                                        if r==26 and (best is None or target['maximum']<best['target']['maximum']):
                                            best=row
        per['residuals']=sorted(set(tuple(x) for x in per['residuals']))
        total_sources+=per['sources']; joint+=per['signed']; descents+=per['lower']
        records.append(per)
        print(json.dumps({k:v for k,v in per.items() if k not in ['best','residuals']}),flush=True)
    # The next extension has negative unsigned denominator, so it is not
    # a positive source and must not be accepted by a periodic padding claim.
    need((1 << (14+3*26))>3**(6+2*26),'last positive clock')
    need((1 << (14+3*27))<3**(6+2*27),'next clock is negative')
    out=dict(k=k,tail_left=[2,1],tail_right=[1,2],records=records,
             sources=total_sources,joint=joint,descents=descents,last_best=best)
    (HERE/'coupled_word_transport.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(sources=total_sources,joint=joint,descents=descents,
                         last_best=best),indent=2))


if __name__=='__main__':
    run()
