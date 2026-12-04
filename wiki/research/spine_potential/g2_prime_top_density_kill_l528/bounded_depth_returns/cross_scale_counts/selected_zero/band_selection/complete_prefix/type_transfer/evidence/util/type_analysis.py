"""One variance budget for count-conditioned complete past forests.

This test changes the marginal term together with the covariance. All selected
future coefficients, empty cells, and cross-label terms remain present.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
import json
from math import isqrt

from straightening_check import HERE, need
from interior_analysis import psi


def conditioning(n2,n3,last,mode):
    return () if mode=="none" else ((n2,n3) if mode=="counts" else (n2,n3,last))


def matrix_parts(w):
    row={r:sum(w[r,d] for d in (2,3)) for r in (8,12)}
    col={d:sum(w[r,d] for r in (8,12)) for d in (2,3)}
    total=sum(row.values())
    det=w[8,2]*w[12,3]-w[8,3]*w[12,2]
    c=Q(det,total) if total else Q(0)
    v=Q(det*det,total*col[2]*col[3]) if col[2]*col[3] else Q(0)
    return row,col,total,c,v


def analyze_profile(profile,mode):
    cells=defaultdict(Counter)
    coefficients={}
    for code,r,d,*a in profile["coefficients"]:
        coefficients[code,r,d]=a
    for code,n2,n3,last,r,d,w in profile["rows"]:
        if r in (8,12):cells[code,conditioning(n2,n3,last,mode)][r,d]+=w
    counts=[0]*4
    rank=corr=square=variance=Q(0)
    prefix=defaultdict(lambda:dict(rank=Q(0),correction=Q(0),unweighted=Q(0)))
    for (code,typ),w in cells.items():
        row,col,total,c,v=matrix_parts(w)
        aa={key:coefficients[code,*key] for key in ((8,2),(8,3),(12,2),(12,3))}
        for h in range(4):counts[h]+=sum(w[key]*aa[key][h] for key in aa)
        mixed=aa[8,2][3]-aa[8,3][3]-aa[12,2][3]+aa[12,3][3]
        rvalue=sum(Q(row[r]*col[d],total)*aa[r,d][3] for r,d in aa)
        cvalue=c*mixed
        need(rvalue+cvalue==sum(w[key]*aa[key][3] for key in aa),"type-conditioned exact correction")
        rank+=rvalue;corr+=cvalue;variance+=v
        square+=Q(col[2]*col[3],total)*mixed*mixed
        prefix[code]["rank"]+=rvalue
        prefix[code]["correction"]+=cvalue
        prefix[code]["unweighted"]+=c
    need(rank+corr==counts[3],"summed type-conditioned count")
    need(corr*corr<=variance*square,"type forest Cauchy bound")
    return dict(counts=counts,R=rank,C=corr,Q=square,V=variance,prefix=dict(prefix))


def root_budget(profile,mode):
    types=defaultdict(Counter)
    for code,n2,n3,last,r,d,w in profile["rows"]:
        need(code==1,"root conditioning")
        if r in (8,12):types[conditioning(n2,n3,last,mode)][r]+=w
    return sum((Q(rr[8]*rr[12],rr[8]+rr[12]) for rr in types.values()),Q(0))


def full_tree_test(histories,mode):
    nodes=defaultdict(Counter)
    roots=defaultdict(Counter)
    leaves=defaultdict(Counter)
    for p,word in histories:
        r=p%16
        if r not in (8,12):continue
        typ=conditioning(word.count(2),word.count(3),word[-1],mode)
        roots[typ][r]+=1
        code=1
        for d in word:
            nodes[typ,code][r,d]+=1
            code=2*code+d-2
        leaves[typ,code][r]+=1
    for rr in leaves.values():need(len(rr)==1 and sum(rr.values())==1,"ordinary pure leaf")
    energy=sum((matrix_parts(w)[4] for w in nodes.values()),Q(0))
    budget=sum((Q(rr[8]*rr[12],sum(rr.values())) for rr in roots.values()),Q(0))
    need(energy==budget,"whole conditioned forest variance identity")
    return dict(roots=len(roots),internal_nodes=len(nodes),leaves=len(leaves),energy=energy,budget=budget)


def sqrt_upper(x):
    need(x>=0,"nonnegative square")
    den=2**160
    num=isqrt(x.numerator*den*den//x.denominator)
    if num*num*x.denominator<x.numerator*den*den:num+=1
    return Q(num,den)


def main():
    full={b:json.loads((HERE/f"type_{b}.json").read_text()) for b in (60,91)}
    previous=json.loads((HERE/"interior_analysis_result.json").read_text())
    labels=[12,18,27,40,60,91]
    results={}
    decomp_witness=None
    for mode in ("none","counts","counts_terminal"):
        budgets={b:Q(0) for b in labels}
        for b in (60,91):budgets[b]=root_budget(full[b]["profiles"][0],mode)
        tree=full_tree_test(full[60]["histories"],mode)
        need(tree["budget"]==budgets[60],"independent root budget")
        rows=[]
        aggregate_variance=Counter()
        for ell in range(12):
            parts={b:analyze_profile(full[b]["profiles"][ell],mode) for b in (60,91)}
            old=previous["profiles"][ell]["counts"]
            for b in (60,91):need(parts[b]["counts"]==old[str(b)],"unchanged all-future selected counts")
            for b in (60,91):
                # V from exact-cost nodes only; overshoot D=0 but raw V repeats.
                exact=Q(0)
                cells=defaultdict(Counter)
                for code,n2,n3,last,r,d,w in full[b]["profiles"][ell]["rows"]:
                    bits=bin(code)[3:]
                    if sum(int(v)+2 for v in bits)==ell and r in (8,12):
                        cells[code,conditioning(n2,n3,last,mode)][r,d]+=w
                exact=sum((matrix_parts(w)[4] for w in cells.values()),Q(0))
                aggregate_variance[b]+=exact
                need(aggregate_variance[b]<=budgets[b],"no repeated covariance budget")
            rr={b:(Q(old[str(b)][3]) if b not in (60,91) else parts[b]["R"]) for b in labels}
            qq={b:(Q(0) if b not in (60,91) else parts[b]["Q"]) for b in labels}
            marginal=psi(list(rr.values()))-Q(psi([old[str(b)][0] for b in labels]),27)
            actual=Q(psi([old[str(b)][3] for b in labels]))-Q(psi([old[str(b)][0] for b in labels]),27)
            rows.append(dict(ell=ell,R=rr,Q=qq,marginal=marginal,actual=actual,
                             corrections={b:parts[b]["C"] for b in (60,91)}))
            if mode!="none":
                for b in (60,91):
                    basic=analyze_profile(full[b]["profiles"][ell],"none")
                    for code,a in parts[b]["prefix"].items():
                        z=basic["prefix"][code]
                        need(a["rank"]+a["correction"]==z["rank"]+z["correction"],"between-type term retained in marginal")
                        if decomp_witness is None and a["correction"]!=z["correction"]:
                            decomp_witness=dict(b=b,ell=ell,prefix=code,mode=mode,old=z,new=a)
        path=[dict(row,weight=Q(1,27**((51-row["ell"])//3))) for row in rows if row["ell"]%3==0]
        linear=quadratic=Q(0)
        for i in labels:
            for j in labels:
                if i!=j:linear+=2*sqrt_upper(budgets[j]*sum(s["weight"]**2*s["R"][i]**2*s["Q"][j] for s in path))
                if i<j:quadratic+=2*sqrt_upper(budgets[i]*budgets[j]*max(s["weight"]**2*s["Q"][i]*s["Q"][j] for s in path))
        marginal_error=sum(s["weight"]*max(0,s["marginal"]) for s in path)
        actual_error=sum(s["weight"]*max(0,s["actual"]) for s in path)
        upper=linear+quadratic+marginal_error
        need(actual_error<=upper,"conditioned weighted path certificate")
        results[mode]=dict(budgets=budgets,tree60=tree,partial_exact_cost_variance=aggregate_variance,
                           rows=rows,marginal_error=marginal_error,actual_error=actual_error,
                           linear_upper=linear,quadratic_upper=quadratic,total_upper=upper,total_upper_float=float(upper))
    need(results["counts"]["budgets"][60]<=results["none"]["budgets"][60],"conditioning reduces root variance")
    need(results["counts_terminal"]["budgets"][91]<=results["counts"]["budgets"][91],"terminal conditioning reduces root variance")
    out=dict(results=results,marginal_transfer_witness=decomp_witness,
             standing="Exact conditional forest and finite full-weight tests; uniform arithmetic estimate open.")
    (HERE/"type_analysis_result.json").write_text(json.dumps(out,indent=2,default=str)+"\n")
    for mode,row in results.items():
        print(json.dumps(dict(mode=mode,budgets=row["budgets"],tree60=row["tree60"],
                              marginal_error=row["marginal_error"],actual_error=row["actual_error"],
                              total_upper_float=row["total_upper_float"]),default=str))
    print(json.dumps(dict(marginal_transfer_witness=decomp_witness),default=str))


if __name__=="__main__":main()
