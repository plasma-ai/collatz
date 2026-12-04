"""Fixed-cohort original-square resonance bank: exact paths, float totals.

Tests the telescoping identity, full affine source labels, and weighted
control cycles. Finite cohort completion is not an asymptotic supplier.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from word_transfers import path, v2, require

OUT=Path(__file__).resolve().parent / "output"
OUT.mkdir(exist_ok=True)


def source_bank(n):
    xs,aa=path(n)
    if not aa:
        return {"source":n,"odd_steps":0,"bank_float":0.0,"rows":[]}
    fuel=[v2((3-2**a)*x+1) for x,a in zip(xs,aa)]
    A,B,Q=1,0,1
    signed,positive=0,0
    bank=0.0
    L=float(n)
    rows=[]
    for i,a in enumerate(aa):
        A,B,Q=3*A,3*B+Q,Q*2**a
        require(Q*xs[i+1] == A*n+B,"fixed original affine identity")
        L *= 1+1/(3*xs[i])
        if i+1 == len(aa):
            break  # Absorption into 1; its zero centered numerator is not valued.
        recharge=fuel[i+1]-fuel[i]+a
        signed+=recharge
        positive+=max(0,recharge)
        require(signed == sum(aa[:i+1])-fuel[0]+fuel[i+1],"signed recharge telescoping")
        require(positive >= sum(aa[:i+1])-fuel[0]+fuel[i+1],"positive charge lower bound")
        term=max(0,recharge)/L**2
        bank+=term
        if term or i in (0,7,15,31,63,127):
            rows.append({"odd_time":i+1,"x":xs[i+1],"a":a,"F":fuel[i],
                         "next_F":fuel[i+1],"signed_recharge":recharge,
                         "term_float":term,"bank_float":bank})
    return {"source":n,"odd_steps":len(aa),"initial_fuel":fuel[0],
            "total_positive_recharge":positive,"bank_float":bank,"rows":rows}


def cycles():
    result=[]
    for m,c,xx in ((3,-1,(5,7)),(5,1,(1,3))):
        aa=[v2(m*x+c) for x in xx]
        fuel=[v2((m-2**a)*x+c) for x,a in zip(xx,aa)]
        clock=F(1)
        subtotal=F(0)
        for i,(x,a) in enumerate(zip(xx,aa)):
            target=(m*x+c)//2**a
            require(target == xx[(i+1)%len(xx)],"actual control cycle")
            clock*=F(m,2**a)
            R=fuel[(i+1)%len(xx)]-fuel[i]+a
            subtotal+=max(0,R)*(clock/target)**2
        ratio=clock**2
        require((ratio>1) == (c<0),"source-boundary signs preserved")
        result.append({"multiplier":m,"sign":c,"cycle":xx,"fuel":fuel,
                       "one_period_bank":str(subtotal),"period_weight_ratio":str(ratio),
                       "all_periods_bank":str(subtotal/(1-ratio)) if ratio<1 else "infinite"})
    return result


if __name__ == "__main__":
    sizes=(31,127,511,2047,4095)
    checkpoints=(4,8,16,32,64,128,256)
    totals={Y:{k:0.0 for k in checkpoints} for Y in sizes}
    detailed=[]
    top=[]
    max_steps=0
    for n in range(1,4096,2):
        row=source_bank(n)
        top.append((row["bank_float"],n))
        max_steps=max(max_steps,row["odd_steps"])
        for Y in sizes:
            if n>Y:
                continue
            for k in checkpoints:
                totals[Y][k]+=sum(r["term_float"] for r in row["rows"] if r["odd_time"]<=k)
        if n in (1,27,31,41,327,703,871,3711):
            detailed.append(row)
    for n in (77671,63728127):
        detailed.append(source_bank(n))
    result={"source_max":4095,"max_odd_steps_to_one":max_steps,
            "finite_cohort_partial_banks_float":totals,"top_source_banks_float":sorted(top,reverse=True)[:12],
            "detailed_sources":detailed,"cycles":cycles()}
    (OUT/"bank_tests.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k != "detailed_sources"},indent=2))
