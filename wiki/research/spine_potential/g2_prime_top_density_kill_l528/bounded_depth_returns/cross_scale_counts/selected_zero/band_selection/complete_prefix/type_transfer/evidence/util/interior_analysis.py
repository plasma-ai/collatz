"""First selected-phase test after exact endpoint straightening."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
import json
from math import isqrt
import sys

from straightening_check import HERE, PRIOR, ROOT, inside_core, kb, replay, state, core_bounds, need, ceildiv


sys.path.insert(0, str(ROOT / "wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/evidence/util"))
from arithmetic import future_set, past_set


def psi(counts):
    return sum(counts)**2 - sum(v*v for v in counts)


def components(profile):
    cells = defaultdict(dict)
    for code, r, d, w, *a in profile["phase_rows"]:
        if r in (8, 12):
            cells[code][r, d] = (w, a)
    result = {}
    for code, c in cells.items():
        if not any(w*a[0] for w,a in c.values()):
            continue
        need(set(c) == {(8,2), (8,3), (12,2), (12,3)}, "full four-state support in finite test")
        rows = {r: sum(c[r,d][0] for d in (2,3)) for r in (8,12)}
        cols = {d: sum(c[r,d][0] for r in (8,12)) for d in (2,3)}
        total = sum(rows.values())
        det = c[8,2][0]*c[12,3][0] - c[8,3][0]*c[12,2][0]
        a = [sum(w*aa[h] for w,aa in c.values()) for h in range(4)]
        rank = sum(Q(rows[r]*cols[d], total)*c[r,d][1][3] for r in (8,12) for d in (2,3))
        mixed = c[8,2][1][3] - c[8,3][1][3] - c[12,2][1][3] + c[12,3][1][3]
        corr = Q(det, total)*mixed
        need(rank + corr == a[3], "exact signed determinant correction")
        square = Q(cols[2]*cols[3],total)*mixed*mixed
        result[code] = dict(counts=a, rank=rank, correction=corr, mixed=mixed, det=det, square=square,
                            weights=[[c[r,d][0] for d in (2,3)] for r in (8,12)])
    return result


def telescoping_test():
    labels = [12*3**j // 2**j for j in range(400)]
    for j in range(1, len(labels)):
        b = labels[j]
        need(labels[j-1] <= ceildiv(19*b,20)+1, "all lower pair labels resolved")
        if j >= 2:
            need(labels[j-2] <= ceildiv(3*b,5)+1, "all but two triple labels resolved")
    cases = 0
    for r in (2,3):
        for qs in ((9,9), (9,27,9), (27,27,9,27)):
            for values in ([7]*(len(qs)+1), list(range(len(qs),-1,-1)), [13,1]+[0]*(len(qs)-1)):
                delta = [Q(values[s+1]) - Q(values[s], q**(r-1)) for s,q in enumerate(qs)]
                weights = [Q(1)]*len(qs)
                for s in reversed(range(len(qs)-1)):
                    weights[s] = weights[s+1] / qs[s+1]**(r-1)
                eta = weights[0] / qs[0]**(r-1)
                lhs = sum(w*max(d,0) for w,d in zip(weights,delta))
                rhs = values[-1] - eta*values[0] + sum(w*max(-d,0) for w,d in zip(weights,delta))
                need(lhs == rhs, "exact positive-part telescoping")
                cases += 1
    return dict(exact_label_cases=400, signed_identities=cases)


def main():
    objects = {b: json.loads((HERE / f"interior_{b}.json").read_text()) for b in (60,91)}
    small = {}
    sizes = {}
    for b in (12,18,27,40):
        f = sorted(z for z in future_set(b)[0] if 17*2**b <= 16*z <= 31*2**b)
        fullp = past_set(b)[0]
        p = []
        for z in fullp:
            w,y = replay(z,kb(b))
            if inside_core(z,w,y,b):
                p.append(z)
        small[b] = (f,p)
        sizes[b] = [len(f), len(p)]
    for b in (60,91):
        sizes[b] = [objects[b]["F"], objects[b]["P"]]
    rows = []
    path_rows = []
    correction_signs = Counter()
    first_correction = {}
    prefix_pairs = 0
    prefix_failures = [0,0]
    marginals = []
    for ell in range(12):
        counts = {}
        for b,(ff,pp) in small.items():
            aa = []
            for h in range(4):
                mod = 16*3**(ell+h)
                hist = Counter(z % mod for z in ff)
                aa.append(sum(hist[z % mod] for z in pp))
            counts[b] = aa
        comps = {}
        for b in (60,91):
            profile = objects[b]["profiles"][ell]
            counts[b] = [sum(c[h] for _,c in profile["groups"]) for h in range(4)]
            comps[b] = components(profile)
            need(counts[b] == [sum(c["counts"][h] for c in comps[b].values()) for h in range(4)], "all prefix contributions retained")
            for code,c in comps[b].items():
                sign = (c["correction"] > 0) - (c["correction"] < 0)
                correction_signs[sign] += 1
                if sign and sign not in first_correction:
                    first_correction[sign] = dict(b=b,ell=ell,prefix=code,**c)
        for left in comps[60].values():
            for right in comps[91].values():
                prefix_pairs += 1
                for t,h in enumerate((2,3)):
                    prefix_failures[t] += 3**h*left["counts"][h]*right["counts"][h] > left["counts"][0]*right["counts"][0]
        base = psi([v[0] for v in counts.values()])
        defects = [3**h*psi([v[h] for v in counts.values()]) - base for h in (2,3)]
        ranks = {b: sum(c["rank"] for c in comps[b].values()) for b in (60,91)}
        cs = {b: sum(c["correction"] for c in comps[b].values()) for b in (60,91)}
        rd = [Q(counts[b][3]) if b in small else ranks[b] for b in counts]
        marginal = 27*psi(rd) - base
        actual = 27*psi([v[3] for v in counts.values()]) - base
        correction = actual - marginal
        marginals.append(dict(ell=ell,marginal=marginal,correction=correction,actual=actual))
        rows.append(dict(ell=ell,counts=counts,common_scaled_defects=defects))
        if ell % 3 == 0:
            path_rows.append(dict(ell=ell,weight=Q(1,27**((51-ell)//3)),
                R={b: Q(counts[b][3]) if b in small else ranks[b] for b in counts},
                Q={b: Q(0) if b in small else sum(c["square"] for c in comps[b].values()) for b in counts},
                marginal=marginal/27,actual=Q(actual,27)))
    # All smaller labels have exactly zero selected counts at ell12. They stay
    # zero; all remaining pair terms vanish without resolving band91 itself.
    need(all(v[3]==0 for b,v in rows[9]["counts"].items() if b!=91), "zero smaller bands after ell12")
    need(4*3**54 >= 2**87, "complete 18-block pair path reaches the original cut")
    budgets={b:Q(0) for b in small}
    for b in (60,91):
        rr=Counter()
        for code,r,d,w,*aa in objects[b]["profiles"][0]["phase_rows"]:
            need(code==1,"root prefix")
            if r in (8,12): rr[r]+=w
        budgets[b]=Q(rr[8]*rr[12],rr[8]+rr[12])
    def sqrt_upper(x):
        need(x>=0,"nonnegative square")
        den=2**160
        scaled=x.numerator*den*den
        top=isqrt(scaled//x.denominator)
        if top*top*x.denominator < scaled: top+=1
        return Q(top,den)
    linear=Q(0)
    quadratic=Q(0)
    labels=sorted(sizes)
    for i in labels:
        for j in labels:
            if i!=j:
                linear += 2*sqrt_upper(budgets[j]*sum(s["weight"]**2*s["R"][i]**2*s["Q"][j] for s in path_rows))
            if i<j:
                quadratic += 2*sqrt_upper(budgets[i]*budgets[j]*max(s["weight"]**2*s["Q"][i]*s["Q"][j] for s in path_rows))
    marginal_error=sum(s["weight"]*max(0,s["marginal"]) for s in path_rows)
    actual_error=sum(s["weight"]*max(0,s["actual"]) for s in path_rows)
    upper=marginal_error+linear+quadratic
    need(actual_error<=upper,"shared-budget path bound")
    path=dict(blocks=18,terminal_ell=54,budgets=budgets,actual_error=actual_error,
              marginal_error=marginal_error,linear_upper=linear,quadratic_upper=quadratic,
              total_upper=upper,total_upper_float=float(upper),rows=path_rows)
    # The phase-packet obstacle after straightening: actual same-count adjacent
    # exchanges may have no ordinary lift, even in the common core interval.
    full = json.loads((PRIOR / "aggregate_60.json").read_text())
    ff = [z for z in full["F"] if 17*2**60 <= 16*z <= 31*2**60]
    need(len(ff) == sizes[60][0], "independent interior F60 count")
    prefix = (2,3,3)
    hist = Counter(z % (16*3**8) for z in ff)
    first_isolated = None
    isolated = active = 0
    for p in full["P"]:
        word,y = replay(p,kb(60))
        if word[:3] != prefix or not hist[p % (16*3**8)]:
            continue
        active += 1
        j,k,c = state(word)
        lo,hi = core_bounds(2**60,2**61,word.count(2),word.count(3))
        mod=2**(j+4)
        inv=pow(3**k,-1,mod)
        candidates=[]
        successes=0
        for index in range(len(prefix),len(word)-1):
            if word[index] == word[index+1]:
                continue
            changed = list(word)
            changed[index],changed[index+1] = changed[index+1],changed[index]
            jj,kk,cc = state(changed)
            need((jj,kk)==(j,k), "exchange preserves total counts")
            for r in (4,8,12):
                phase = ((2**j*r-cc)*inv) % mod
                yy = phase + mod*ceildiv(max(4,lo)-phase,mod)
                legal = yy <= hi and not (changed[-1]==2 and yy%3==0)
                if legal:
                    pp=(3**k*yy+cc)//2**j
                    ww,yy2=replay(pp,kb(60))
                    need(ww==tuple(changed) and yy==yy2,"exchanged exact history")
                    successes += 1
                candidates.append(dict(index=index,r=r,first_oldest=yy,in_common_interval=yy<=hi,canonical=legal))
        if candidates and not successes:
            isolated += 1
            if first_isolated is None:
                first_isolated=dict(p=p,oldest=y,word=word,common_interval=[lo,hi],modulus=mod,parent_coefficient=hist[p%(16*3**8)],candidates=candidates)
    need(first_isolated is not None, "nonvacuous phase-exchange failure located")
    out=dict(sizes=sizes,profiles=rows,prefix_pairs=prefix_pairs,prefix_failures_q9_q27=prefix_failures,
             corrections=dict(correction_signs),first_corrections=first_correction,marginals=marginals,
             exchange=dict(active=active,isolated=isolated,witness=first_isolated),
             shared_budget_path=path,
             telescoping=telescoping_test(),
             standing="Finite exact tests; no uniform signed estimate or H2 bridge.")
    def encode(v):
        if isinstance(v,Q): return str(v)
        raise TypeError(type(v).__name__)
    (HERE/"interior_analysis_result.json").write_text(json.dumps(out,indent=2,default=encode)+"\n")
    print(json.dumps({k:out[k] for k in ("sizes","prefix_pairs","prefix_failures_q9_q27","corrections","telescoping")},default=encode))
    print(json.dumps({"whole_sum_failures_q9":sum(r["common_scaled_defects"][0]>0 for r in rows),
                      "whole_sum_failures_q27":sum(r["common_scaled_defects"][1]>0 for r in rows),
                      "exchange_active":active,"exchange_isolated":isolated,
                      "isolated_p":first_isolated["p"]},default=encode))
    print(json.dumps({"path_actual_error":actual_error,"path_marginal_error":marginal_error,"path_shared_upper":str(upper),"path_shared_upper_approx":float(upper)},default=encode))


if __name__ == "__main__":
    main()
