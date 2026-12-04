"""All-count finite head certificates at actual late positive endpoints.

For K>1, an incoming head with clock >K into b must start at m<b/K,
since b=H*m+positive carry. Every such m is replayed to its first repeated
state; the program refuses a horizon escape. This is an exact finite
test of the pointwise residue-smallness repair, not a divergent-orbit test.
"""

from fractions import Fraction as F


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def T(x):
    return (3*x+1)//2 if x%2 else x//2


def atlas(B):
    ans={}
    for m in range(1,B+1):
        x=m; seen=set(); H=F(1); word=""
        while x not in seen:
            seen.add(x)
            if x not in ans or H>ans[x][0]:
                ans[x]=(H,m,word)
            bit=x%2; word+=str(bit); H*=F(3 if bit else 1,2); x=T(x)
            require(len(word)<10000,"source atlas not terminated")
        require(x in (1,2),"unexpected cycle; needs separate maximum check")
    return ans


def licensed(x):
    return x%64 in (43,59)


def test():
    records=[]
    for n in (27,31,47,251,703,1819,6171):
        x=n; A=F(1); O=0; t=0; tau=None; pts=[]
        while True:
            if licensed(x):
                b=(x-15)//4; K=A/4
                if K>1:
                    bound=F(b)/K
                    B=-(-bound.numerator//bound.denominator)-1
                    pts.append((t,x,O,A,b,K,B))
            bit=x%2; O+=bit; A*=F(3 if bit else 1,2); x=T(x); t+=1
            if x<n:
                tau=t; break
            require(t<10000,"finite original horizon")
        rows=atlas(max((p[-1] for p in pts),default=0))
        for t,x,O,A,b,K,B in pts:
            # Recompute a smaller atlas only when a head supplied by the
            # common one has its source outside the point's exact bound.
            hit=rows.get(b)
            if hit is not None and hit[1]>B:
                hit=atlas(B).get(b)
            success=hit is not None and hit[0]>K
            row=dict(n=n,t=t,first_descent=tau,x=x,O=O,b=b,K=str(K),
                     physical_source_bound=B,residue_ratio=str(F(x,3**O)),
                     head_exists=success)
            if hit is not None:
                row.update(best_head_clock=str(hit[0]),donor=hit[1],word=hit[2])
            records.append(row)
    nohits=[r for r in records if not r["head_exists"]]
    nohits.sort(key=lambda r:F(r["residue_ratio"]))
    # Exact complete E(b), using H>1 => source m<b. These small atlases
    # therefore cover every inverse length and count, not a truncated tree.
    controls=[]
    n,t,x,O=27,27,251,19
    original_clock=F(3**O,2**t)
    for p,q in ((F(1,4),F(-15,4)),(F(3,8),F(-41,8)),
                (F(11,16),F(-57,16)),(F(9,16),F(-115,16))):
        b=p*x+q
        require(b.denominator==1 and b>0,"four-shadow endpoint")
        b=int(b)
        hit=atlas(b).get(b)
        require(hit is not None and hit[0]>=1,"identity included")
        H,m,w=hit
        require(H<=p*original_clock,"all-count four-shadow counterexample")
        controls.append(dict(p=str(p),q=str(q),b=b,E=str(H),
                             best_donor=m,head=w,required=str(p*original_clock),
                             inverse_price=str(p*original_clock/H)))
    result=dict(points=len(records),hits=sum(r["head_exists"] for r in records),
                misses=len(nohits),smallest_residue_misses=nohits[:12],records=records)
    result["all_count_four_shadow_test_at_27_time_27"]=controls
    return result
