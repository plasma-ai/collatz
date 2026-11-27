"""Counterexamples for constant discount per source record, original source labels retained."""
from fractions import Fraction as F
from .record_clocks import first_hits, step, require


def certificate(Y=4096):
    qs = [F(1,4),F(4,9),F(1,2),F(2,3),F(3,4),F(7,8)]
    inputs = [3,5,7,11,17,23,27,31,47,53,71,103,155,161,283,3077]
    targets = set(inputs) | {step(x) for x in inputs}
    values = {q:{x:F(0) for x in targets} for q in qs}
    for y in range(1,Y+1):
        for x,h,O,R,peak,age in first_hits(y):
            if x in targets:
                b = h*h / (x*x)
                for q in qs:
                    values[q][x] += b*q**R
    rows=[]
    for q in qs:
        for x in inputs:
            z=step(x)
            g=F(3*x,3*x+1)
            gap=values[q][z]-g**8*values[q][x]
            lo=gap-g**8/Y
            hi=gap+F(1,Y)
            rows.append(dict(q=str(q),input=x,successor=z,
                             gap_approx=float(gap),
                             exact_all_source_lower=str(lo),
                             exact_all_source_upper=str(hi),
                             all_source_lower_approx=float(lo),
                             all_source_upper_approx=float(hi),
                             certified_failure=hi<0,
                             certified_success=lo>=0))
    out={'source_cutoff':Y,'rows':rows}
    witnesses=[r for r in rows if (r['q'],r['input']) in [('4/9',11),('7/8',161)]]
    require(all(r['certified_failure'] for r in witnesses),'full-source discount counterexamples')
    for r in witnesses:
        simple=F(-1,500) if r['q']=='4/9' else F(-1,10000)
        require(F(r['exact_all_source_upper'])<simple,'short exact negative bound')
    return out
