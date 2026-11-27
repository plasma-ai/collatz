"""Exact tests of asynchronous affine seams and determinant-factor folding.

These are author tests of a proposed supplier repair, not a uniform supplier.
Runs under Python optimization; every mathematical check raises on failure.
"""
import itertools
import json
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

from class_checks import check, cycle, primitive

HERE = Path(__file__).resolve().parents[1] / "output"
HERE.mkdir(exist_ok=True)


def carry(w, m=3):
    c, s = 0, 0
    for e in w:
        c, s = m*c+2**s, s+e
    return c


def localized(x, m):
    d = x.denominator
    for p in (2, m):
        while d % p == 0:
            d //= p
    return d == 1


def seam(name, w, v, lam, beta, m=3, forcing=1, closes=True):
    lam, beta = Q(lam), Q(beta)
    D, xs = cycle(w, m, forcing)
    E, ys = cycle(v, m, forcing)
    K, A, k, a = len(w), sum(w), len(v), sum(v)
    lend = lam*Q(m)**(k-K)*Q(2)**(A-a)
    bend = Q(m**k*beta+forcing*carry(v,m), 2**a)-lend*Q(forcing*carry(w,m), 2**A)
    # Equality of composed affine maps, not merely evaluation at the fixed point.
    check(lend*Q(m**K,2**A) == Q(m**k,2**a)*lam, "composite slope")
    check(lend*Q(forcing*carry(w,m),2**A)+bend ==
          Q(m**k*beta+forcing*carry(v,m),2**a), "composite offset")
    y0 = lam*xs[0]+beta
    defect = lend*xs[0]+bend-y0
    check(defect == Q(forcing*carry(v,m)-E*y0,2**a), "seam residual")
    check(localized(lam,m) and localized(beta,m) and
          localized(lend,m) and localized(bend,m), "localized states")
    if closes:
        check(defect == 0 and y0 == ys[0], "literal seam closure")
        check((ys[0]-beta)/lam == xs[0], "decorated base inverse")
        check(bend-beta == -(lend-lam)*xs[0], "vanishing seam relation")
    else:
        check(defect != 0 and y0 != ys[0], "retained failed seam")
        # Any gamma*(x-X0) reset leaves the evaluation defect unchanged.
        for gamma in (Q(-3), Q(1,2), Q(7,9)):
            check((lend+gamma)*xs[0]+bend-gamma*xs[0]-y0 == defect,
                  "value-preserving reset cannot repair closure")
    result = {"name":name,"multiplier":m,"forcing":forcing,"source":w,"target":v,
              "D":str(D),"Dprime":str(E),"source_base":str(xs[0]),
              "target_base":str(ys[0]),"proposed_base":str(y0),
              "initial_state":[str(lam),str(beta)],
              "end_state":[str(lend),str(bend)],"seam_slope":str(lend-lam),
              "defect":str(defect),"closes":closes,
              "primitive_periods":[primitive(w),primitive(v)],
              "source_denominator":str(xs[0].denominator),
              "target_denominator":str(ys[0].denominator),
              "source_maximum":str(max(xs)),"target_maximum":str(max(ys))}
    print(json.dumps(result),flush=True)
    return result


def compositions(n, total):
    for cuts in itertools.combinations(range(1,total),n-1):
        pts=(0,)+cuts+(total,)
        yield tuple(pts[i+1]-pts[i] for i in range(n))


def fold():
    u,v=(1,1,3),(1,3,1)
    w=u+v
    forcing=59
    D,xs=cycle(w,forcing=forcing)
    check(D==295 and primitive(w)==6, "primitive fold source")
    check(xs==list(map(Q,(301,481,751,289,463,181))), "literal source values")
    check(all(x.denominator==1 for x in xs), "integer changed-forcing source")
    cu,cv=carry(u),carry(v)
    check((cu,cv)==(19,31), "block carries")
    check(carry(w)==27*cu+32*cv==1505, "full source carry")
    check(carry(w)%5==0 and gcd(forcing,5)==1, "full target factor admitted")
    options=[(list(t),carry(t)) for t in compositions(3,5)]
    check(sorted(c for _,c in options)==[19,23,29,31,37,49], "complete target carry list")
    check(all(c%5!=0 for _,c in options), "no integral target of counts (3,5)")
    averaged=Q(cu+cv,2)
    y=Q(forcing*averaged,5)
    check(averaged==25 and y==295, "integral averaged block fixed point")
    check((27*y+forcing*averaged)/32==y, "formal averaged closure")
    check((3*y+forcing)/16==59 and (3*59+forcing)/4==59, "actual orbit loses proposed word")
    record={"source":w,"forcing":forcing,"source_values":[str(x) for x in xs],
            "full_carry":carry(w),"source_D":D,"target_D":5,
            "block_carries":[cu,cv],"averaged_carry":str(averaged),
            "averaged_fixed_point":str(y),"all_target_words_and_carries":options,
            "actual_average_orbit":[295,59,59],
            "scope":"changed forcing; target-factor admission and average integrality do not supply a literal half-word"}
    print(json.dumps(record),flush=True)
    return record


def full_factor_test():
    records=[]
    for k,a in ((3,5),(4,7),(5,8),(6,10),(7,12),(8,13),(9,15),(10,16)):
        words=list(compositions(k,a))
        by_c={carry(w):w for w in words}
        plus,minus=2**a+3**k,2**a-3**k
        width=(2**(a-k)-1)*(2*3**(k-1)-2**k)
        check(max(by_c)-min(by_c)==width, "exact carry width")
        pair=next(((c, c+2*plus) for c in sorted(by_c) if c+2*plus in by_c),None)
        row={"half_counts":[k,a],"carry_width":width,"twice_plus":2*plus,
             "width_forces_equal_halves":width<2*plus,"gap_pair":pair}
        if pair:
            cu,cv=pair
            u,v=by_c[cu],by_c[cv]
            w=u+v
            D=2**(2*a)-3**(2*k)
            forcing=D//gcd(D,carry(w))
            _,xs=cycle(w,forcing=forcing)
            check(all(x.denominator==1 for x in xs), "full-factor native control")
            check((cu-cv)%plus==0 and forcing%2==1, "plus cancellation")
            check(Q(cu+cv,2).denominator==1 and (cu+cv)//2%2==0, "mean carry even")
            check(abs(xs[0]-xs[k])==2*forcing, "normalized opposite phase gap two")
            row.update(source=w,forcing=forcing,source_primitive=primitive(w),
                       source_values=[str(x) for x in xs],mean_carry=(cu+cv)//2,
                       mean_value=str((xs[0]+xs[k])/2),full_source_carry=carry(w))
            if (k,a)==(7,12):
                check(xs[0]==485 and xs[k]==319 and forcing==83, "selected native source")
                check(3*201+83==2*343 and 3*343+83==8*139 and Q(139) in xs,
                      "oddpart mean merges into original period14 cycle")
        records.append(row)
        print(json.dumps(row),flush=True)
    return records


def rounded_mean_test(w,forcing):
    _,xs=cycle(w,forcing=forcing)
    K=primitive(w)
    check(K==len(w) and K%2==0, "original primitive balanced source")
    half=K//2
    check(sum(w[:half])==sum(w[half:]), "balanced halves")
    mean=(xs[0]+xs[half])/2
    check(mean.denominator==1, "integer source mean")
    mean=int(mean)
    oddpart=mean
    while oddpart%2==0:
        oddpart//=2
    seeds=sorted({oddpart, mean if mean%2 else mean-1, mean if mean%2 else mean+1})
    results=[]
    for seed in seeds:
        seen,values,exps={},[],[]
        x=seed
        for _ in range(2*K):
            if x in seen:
                break
            seen[x]=len(values)
            values.append(x)
            n,e=3*x+forcing,0
            while n%2==0:
                n//=2
                e+=1
            check(n>0 and n%2 and e>0, "literal rounded seed edge")
            exps.append(e)
            x=n
        rec={"seed":seed,"closed_within_cap":x in seen}
        if x in seen:
            t=seen[x]
            target,word=values[t:],exps[t:]
            check(cycle(tuple(word),forcing=forcing)[1]==list(map(Q,target)), "target reconstruction")
            recovered_seed=Q(2**sum(exps[:t])*target[0]-forcing*carry(exps[:t]),3**t)
            check(recovered_seed==seed, "exact decorated transient inverse")
            if seed==oddpart:
                lift=mean//oddpart
                recovered_mean=lift*recovered_seed
                branch={"kind":"oddpart","lift":lift}
            else:
                offset=seed-mean
                recovered_mean=recovered_seed-offset
                branch={"kind":"nearest_odd","offset":offset}
            a=sum(w[:half])
            recovered_source=Q(2**(a+1)*recovered_mean-forcing*carry(w[:half]),2**a+3**half)
            check(recovered_source==xs[0], "whole source base inverse")
            strict=len(target)<K or (len(target)==K and max(target)<max(xs))
            rec.update(transient=values[:t],target=target,target_word=word,
                       transient_exponents=exps[:t],branch=branch,
                       recovered_source_base=str(recovered_source),
                       primitive_period=len(target),strict_original_rank=strict,
                       nonconstant=len(target)>1,accepted=strict and len(target)>1)
        results.append(rec)
    out={"source":w,"forcing":forcing,"original_period":K,"original_maximum":str(max(xs)),
         "mean":mean,"cap":2*K,"outputs":results}
    print(json.dumps(out),flush=True)
    return out


if __name__=="__main__":
    w17=(1,1,1,2,1,1,4)
    records=[
        seam("negative_unit17_to5",w17,(1,2),1,12),
        seam("minus17_to5",w17,(1,2),1,-12,forcing=-1),
        seam("multiplier5_13_to17",(1,1,5),(1,3,3),1,4,m=5),
        seam("multiplier5_17_to1",(1,3,3),(1,4),1,-16,m=5),
        seam("forcing295_period_drop",(1,1,2,2,1,3),(1,1,3),1,144,forcing=295),
        seam("prime186793_cancellation",(1,)*12+(2,3,7),(4,),186793,-1111954),
        seam("ordinary_reset_does_not_close",(2,),(3,),1,0,closes=False),
    ]
    (HERE/"seam_folding_results.json").write_text(json.dumps(
        {"seams":records,"fold":fold(),"full_factor":full_factor_test(),
         "rounded_means":[rounded_mean_test((1,1,3,1,3,1),59),
             rounded_mean_test((1,1,2,1,1,3,3,4,1,2,1,1,1,2),83)]},indent=2)+"\n")
