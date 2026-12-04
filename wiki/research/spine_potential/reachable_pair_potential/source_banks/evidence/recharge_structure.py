"""Exact single-branch recharge, Abel balance, and prime-conversion tests.

All trajectories retain the actual original positive integer.  This is a
finite interface check, not an asymptotic orbit estimate.
"""
from fractions import Fraction as Q
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent / "output"
HERE.mkdir(exist_ok=True)
from word_transfers import path, v2, require, follow


def vp(n, p):
    require(n != 0, "nonzero prime valuation")
    n = abs(n)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def coordinates(m):
    f, g = v2(m), vp(m, 3)
    u = abs(m) // (2**f * 3**g)
    require(u % 2 and u % 3, "coprime remainder")
    return f, g, u


def inspect_source(y, rational=False):
    xs, aa = path(y)
    if not aa:
        return {"source": y, "steps": 0, "switches": 0}
    ff = [v2((3-2**a)*x+1) for x, a in zip(xs, aa)]
    changes = 0
    for i in range(len(aa)-1):
        a, b = aa[i:i+2]
        r = ff[i+1]-ff[i]+a
        old_center = Q(1,2**a-3)
        new_center = Q(1,2**b-3)
        ki = abs(xs[i]-old_center)/2**ff[i]
        kn = abs(xs[i+1]-new_center)/2**ff[i+1]
        gamma = abs((xs[i+1]-new_center)/(xs[i+1]-old_center))
        require(kn/ki == Q(3,2**r)*gamma, "exact centered-cofactor balance")
        bound = Q(xs[i+1]+1,xs[i+1]-1)
        require(1/bound <= gamma <= bound, "physical guard bounds center correction")
        if a == b:
            require(r == 0, "equal valuation has zero recharge")
        else:
            require(ff[i] == a+min(a,b), "forced resonance at every change")
            require(r >= b+1-min(a,b) > 0, "every change has positive recharge")
            changes += 1
    runs = []
    i = 0
    while i < len(aa):
        j = i+1
        while j < len(aa) and aa[j] == aa[i]:
            j += 1
        a = aa[i]
        next_a = aa[j] if j < len(aa) else 2
        require(ff[i] == (j-i)*a+min(a,next_a), "run fuel including terminal cycle branch")
        # Exact completion increase on a whole run, including absorption.
        ratio = Q(xs[j] * 2**(a*(j-i)), xs[i]*3**(j-i))
        require(1 <= ratio <= Q(3,2), "constant-run completion ratio at most 3/2")
        runs.append({"start": i, "end": j, "a": a, "fuel": ff[i],
                     "completion_ratio": str(ratio)})
        i = j
    out = {"source": y, "steps": len(aa), "switches": changes,
           "constant_runs": len(runs)}
    if not rational:
        return out
    clock = Q(1)
    ww = [Q(1,y*y)]
    for i,a in enumerate(aa):
        clock *= Q(3,2**a)
        ww.append((clock/xs[i+1])**2)
    bank = Q(0)
    occupation = Q(0)
    correction = Q(0)
    for i in range(len(aa)-1):
        r = ff[i+1]-ff[i]+aa[i]
        bank += ww[i+1]*r
        occupation += ww[i+1]*aa[i]
        correction += (ww[i]-ww[i+1])*ff[i]
        require(bank == occupation + ww[i+1]*ff[i+1]-ww[0]*ff[0]+correction,
                "exact weighted Abel identity")
        require(bank >= occupation-ww[0]*ff[0], "occupation lower comparison")
    total_occupation = occupation+ww[-1]*aa[-1]
    require(bank <= Q(9,2)*total_occupation, "whole-path upper comparison")
    out.update({"bank_exact": str(bank), "occupation_exact": str(total_occupation),
                "correction_exact": str(correction), "runs": runs})
    return out


def conversion_families():
    into_two = []
    for m in (1,2,4,8,16,32,64):
        h = 6*m+2
        y = (2**(h+1)+1)//3
        z = 2**h+1
        require(follow(y,(1,2)) == [y,z,(3*z+1)//4], "actual 1-to-2 switch")
        old = coordinates(z+1)
        new = coordinates(1-z)
        require(old == (1,1,(2**(h-1)+1)//3), "bounded old two and three fuels")
        require(new == (h,0,1), "other-prime cofactor converted into two fuel")
        into_two.append({"h":h,"source":y,"endpoint":z,"old":old,"new":new})
    out_of_three = []
    for m in (1,2,4,8,16,32,64):
        r = 2*m+1
        y = 1+2**(2*r+1)
        z = 1+2*3**r
        xx = follow(y,(2,)*r+(1,))
        require(xx[-2] == z, "actual maximal two-run then one")
        old = coordinates(1-z)
        new = coordinates(z+1)
        require(old == (1,r,1), "accumulated three fuel")
        require(new == (3,0,(1+3**r)//4), "three fuel released into other-prime cofactor")
        out_of_three.append({"r":r,"source":y,"endpoint":z,"old":old,"new":new})
    return {"other_to_two":into_two,"three_to_other":out_of_three}


def two_run_descent():
    result=[]
    for m in (0,1,2,4,8,16,32,64):
        h=8*m+3
        y=(2**(h+2)-5)//3
        start=2**h-1
        peak=2*3**(h-1)-1
        end=(3**h-1)//2
        xx=follow(y,(2,)+(1,)*(h-1)+(2,))
        require(xx[1] == start and xx[-2:] == [peak,end], "actual two-run endpoints")
        require(v2(1-y) == 3 and v2(start+1) == h, "large growing-run recharge")
        require(v2(1-peak) == 4 and v2(3*end+1) == 3,
                "exactly one following valuation-two step")
        require(end>y, "the two-run return does not descend")
        growth=Q(end,y)
        # All states after the initial step exceed 3y/4.
        require(min(xx) >= Q(3*y,4), "complete physical lower guard")
        result.append({"h":h,"source":y,"run_start":start,"peak":peak,
                       "return":end,"height_ratio":str(growth),
                       "next_valuation":3,"reciprocal_sum_upper":str(Q(4*(h+1),3*y))})
    return result


def controls():
    result = []
    for m,c,xx in ((3,-1,(5,7)),(5,1,(1,3))):
        aa = [v2(m*x+c) for x in xx]
        ff = [v2((m-2**a)*x+c) for x,a in zip(xx,aa)]
        rr = []
        for i in range(2):
            a,b = aa[i],aa[1-i]
            require((m*xx[i]+c)//2**a == xx[1-i], "ordinary control cycle")
            require(ff[i] == a+min(a,b), "automatic control resonance")
            rr.append(ff[1-i]-ff[i]+a)
            require(rr[-1] > 0, "control recharge positive")
        result.append({"m":m,"c":c,"cycle":xx,"a":aa,"fuel":ff,"recharge":rr})
    return result


if __name__ == "__main__":
    scanned = [inspect_source(y) for y in range(1,4096,2)]
    require(sum(max(0,row["steps"]-1) for row in scanned) == 54251,
            "complete stated adjacent-pair coverage")
    require(sum(row["switches"] for row in scanned) == 35567,
            "complete stated valuation-switch coverage")
    detailed = [inspect_source(y,True) for y in (3,7,9,27,703,77671)]
    result = {"source_max":4095,"trajectories":len(scanned),
              "checked_adjacent_pairs":sum(max(0,row["steps"]-1) for row in scanned),
              "positive_recharges":sum(row["switches"] for row in scanned),
              "detailed":detailed,"conversions":conversion_families(),
              "two_run_descent_failure":two_run_descent(),"controls":controls()}
    (HERE/"recharge_structure.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in
                     ("detailed","conversions","two_run_descent_failure")},indent=2))
