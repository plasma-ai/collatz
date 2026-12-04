"""Exact changing-center tests; finite source and affine-law diagnostics.

All paths are literal positive-integer odd shortcut paths. Float summaries
are diagnostic only. No finite check asserts an asymptotic trace bound.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import numpy as np

OUT = Path(__file__).resolve().parent / "output"
OUT.mkdir(exist_ok=True)


def require(test, what):
    if not test:
        raise AssertionError(what)


def v2(x):
    require(x != 0, "nonzero valuation")
    return (abs(x) & -abs(x)).bit_length() - 1


def affine(word, multiplier=3, sign=1):
    a, b, q = 1, 0, 1
    for e in word:
        a, b, q = multiplier*a, multiplier*b+sign*q, q*2**e
    return a, b, q


def follow(x, word, multiplier=3, sign=1):
    states = [x]
    for e in word:
        t = multiplier*x+sign
        require(t > 0 and v2(t) == e, "complete actual valuation guard")
        x = t // 2**e
        states.append(x)
    a, b, q = affine(word, multiplier, sign)
    require(q*x == a*states[0]+b, "full affine identity")
    return states


def recharge_family():
    # Both blocks expand: U=(2,1) has center -7; V=(1,2) has center -5.
    rows = []
    u, v = (2, 1), (1, 2)
    au, bu, qu = affine(u)
    av, bv, qv = affine(v)
    du, dv = au-qu, av-qv
    delta = dv*bu-du*bv
    require((au,bu,qu,av,bv,qv,delta) == (9,7,8,9,5,8,2), "two expanding centers")
    for m in (0,1,2,4,8,16,32,64):
        h, r = 6*m+4, 2*m+1
        n = (2**(h+3)-47)//9
        require(9*n == 2**(h+3)-47 and n > 0, "positive integer source family")
        xs = follow(n, u+v*r)
        z, end = xs[2], xs[-1]
        require(z == 2**h-5 and end == 2*9**r-5, "recharge endpoints")
        require(v2(n+7) == 4 and v2(z+7) == 1 and v2(z+5) == h,
                "fixed incoming fuel and unbounded outgoing fuel")
        require(v2(end+5) == 1, "maximal V repetition")
        next_a = v2(3*end+1)
        require(next_a == 3, "V cannot repeat once more")
        harmonic = sum((F(1,x) for x in xs[:-1]), F(0))
        require(min(xs) >= n*F(3,4), "uniform physical lower guard")
        rows.append({"m":m,"h":h,"r":r,"source":n,"switch_endpoint":z,
                     "end":end,"delta":delta,"incoming_fuel":4,"outgoing_fuel":h,
                     "height_ratio":str(F(end,n)),"height_gain_log2_float":math.log2(end)-math.log2(n),
                     "reciprocal_sum":str(harmonic) if m <= 8 else None,
                     "reciprocal_sum_exact_upper":str(F(4*len(xs[:-1]),3*n)),
                     "reciprocal_sum_float":float(harmonic)})
    return rows


def path(source, cap=20000):
    x = source
    xs, vals = [x], []
    seen = set()
    while x not in seen:
        seen.add(x)
        if x == 1:
            return xs, vals
        a = v2(3*x+1)
        vals.append(a)
        x = (3*x+1)//2**a
        xs.append(x)
        require(len(vals) <= cap, "finite diagnostic path cap")
    raise AssertionError("unexpected cycle in chosen finite diagnostic")


def greedy_blocks(vals, max_word=8):
    # Deterministic convention: take longest repeated expanding coverage,
    # shortest word on ties; otherwise one actual valuation. Nonunique
    # decompositions cannot be treated as an invariant without this choice.
    i, result = 0, []
    while i < len(vals):
        choice = (1, 1, 1)
        for ell in range(1, min(max_word, (len(vals)-i)//2)+1):
            w = tuple(vals[i:i+ell])
            a,b,q = affine(w)
            if a <= q:
                continue
            r = 1
            while tuple(vals[i+r*ell:i+(r+1)*ell]) == w:
                r += 1
            if r >= 2 and (ell*r > choice[0] or (ell*r == choice[0] and ell < choice[1])):
                choice = (ell*r, ell, r)
        used, ell, r = choice
        result.append((i, tuple(vals[i:i+ell]), r))
        i += used
    return result


def selected_center_test():
    sources = (27,31,41,327,703,871,3711,6171,10087,35655,52527,
               77031,77671,837799,63728127,670617279)
    results = []
    for n in sources:
        xs, vals = path(n)
        blocks = greedy_blocks(vals)
        charge = 0.0
        max_growth, max_gain_after_charge = 0.0, -1e100
        switches = []
        for j,(i,w,r) in enumerate(blocks):
            a,b,q = affine(w)
            d = a-q
            numer = d*xs[i]+b
            require(numer != 0 and v2(numer) >= r*sum(w), "actual fixed-word fuel")
            endi = i+len(w)*r
            require(d*xs[endi]+b == F(a**r*numer,q**r), "fuel transport")
            if j:
                pi,pw,pr = blocks[j-1]
                pa,pb,pq = affine(pw)
                pd = pa-pq
                delta = d*pb-pd*b
                old = pd*xs[i]+pb
                new = d*xs[i]+b
                require(pd*new == d*old-delta, "center switch identity")
                if delta:
                    charge += math.log2(abs(delta))
                    switches.append({"at":i,"delta":delta,"old_fuel":v2(old),
                                     "new_fuel":v2(new),"delta_fuel":v2(delta)})
                else:
                    require(v2(old) == v2(new), "equal center gives no recharge")
            gain = math.log2(xs[endi]/n)
            max_growth = max(max_growth, gain)
            max_gain_after_charge = max(max_gain_after_charge, gain-charge)
        results.append({"source":n,"odd_steps_to_one":len(vals),"peak":max(xs),
                        "blocks":len(blocks),"nonzero_switches":len(switches),
                        "raw_switch_log_charge":charge,"max_boundary_growth_log2":max_growth,
                        "max_growth_minus_raw_switch_charge":max_gain_after_charge,
                        "largest_recharge":max(switches,key=lambda s:s["new_fuel"]-s["old_fuel"],default=None)})
    return results


def cycles_and_completions():
    rows = []
    for m,c,n,w in ((3,1,-1,(1,)),(3,1,-5,(1,2)),(3,1,-7,(2,1)),
                    (3,1,1,(2,)),(3,-1,1,(1,)),(3,-1,5,(1,2)),(5,1,1,(1,4))):
        a,b,q = affine(w,m,c)
        require(F(b,a-q) == -n, "common rational two-completion")
        if n > 0:
            require(follow(n,w,m,c)[-1] == n, "ordinary positive control cycle")
        rows.append({"multiplier":m,"sign":c,"source":n,"word":w,
                     "two_adic_sum":str(F(b,a-q)),"real_series_converges":q<a,
                     "clock":str(F(a,q))})
    return rows


def law_and_atoms(depth=13):
    p = math.log2(2.5)
    z = 3**(p-1)/1.5
    law = np.ones(1)
    rows = []
    y = np.arange(1,64,2,dtype=np.int64)
    x = y.copy()
    completions = y.astype(float)
    for k in range(1,depth+1):
        t = 3*x+1
        low = t & -t
        completions *= 1+1/(3*x.astype(float))
        x = t//low
        q = 3**k
        nxt = np.zeros(q)
        shifted = 3*np.arange(q//3,dtype=np.int64)+1
        inv = 1
        for a in range(1,101):
            inv = inv*pow(2,-1,q)%q
            nxt[(shifted*inv)%q] += law*1.5*2.5**(-a)
        require(abs(float(nxt.sum())-1) < 1e-12,"finite law mass diagnostic")
        residues = np.arange(q,dtype=np.int64)
        reps = residues+(residues%2==0)*q
        totals = []
        for shift in (0.0,1/3):
            subtotal = 0.0
            for j in range(8):
                subtotal += float(np.dot(nxt,(reps+2*q*j+shift)**(-p)))
            first = reps+16*q+shift
            lower = subtotal+float(np.dot(nxt,first**(1-p)))/(2*q*(p-1))
            upper = lower+float(np.dot(nxt,first**(-p)))
            totals.append((q*z**k*lower,q*z**k*upper))
        atom = float(np.sum(completions**(-p)))
        atom_next = float(np.sum((completions*(1+1/(3*x.astype(float))))**(-p)))
        tail = [t-atom for t in totals[0]]
        tail_next = [t-atom_next for t in totals[1]]
        rows.append({"k":k,"H_float_enclosure_no_roundoff":totals[0],
                     "H_next_float_enclosure_no_roundoff":totals[1],
                     "G_float_upper":totals[0][1]/z**k,
                     "removed_sources":len(y),"atom_mass":atom,
                     "tail_float_enclosure_no_roundoff":tail,
                     "tail_next_ratio_lower_float":tail_next[0]/tail[1],
                     "tail_G_upper_float":tail[1]/z**k})
        law = nxt
    return {"p":p,"Z":z,"source_cutoff":63,"depth":depth,
            "omitted_exponent_probability_per_step":2.5**(-100),"rows":rows}


if __name__ == "__main__":
    result = {"expanding_recharge_family":recharge_family(),
              "selected_centers":selected_center_test(),
              "periodic_completions_and_controls":cycles_and_completions(),
              "positive_law_atoms":law_and_atoms()}
    (OUT/"first_tests.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"recharge": [{k:r[k] for k in ("m","h","r","height_gain_log2_float","reciprocal_sum_float")}
                                    for r in result["expanding_recharge_family"]],
                      "selected_centers":result["selected_centers"],
                      "law_rows":result["positive_law_atoms"]["rows"]},indent=2))
