"""Counterexample search for the record bound on fixed positive sources.

The proof is analytic. This checks its rational consequence theta^9 <=
81*m^9*X, using e^4<81, on every new record before first repeat of the
specified original trajectories. No density or unchecked continuation is used.
"""
from .energy import F, check
import json
def main():
    starts=sorted(set([1,2,3,27,31,41,47,149,703,10087,63728127]+list(range(17,33))))
    count=0
    for m in starts:
        x=m;o=0;n=0;seen=set();X=0;records=0
        while x not in seen:
            if n and x>X:
                if (x*2**n)**9>81*m**9*X*3**(9*o):
                    raise AssertionError(('record consumer bound',m,n,x,o,X))
                if x<n+1:raise AssertionError(('distinct-state record size',m,n))
                records+=1;count+=1
            seen.add(x);X=max(X,x)
            bit=x%2;x=(x*(1+2*bit)+bit)//2;o+=bit;n+=1
            if n>10000:raise AssertionError(('declared finite source did not repeat',m))
        print(json.dumps(dict(source=m,checked_record_times=records,first_repeat=n,max_state=X)))
    # This six-cell check proves the counting inequality for every integer t,
    # after removing the common 2*k count in t=6*k+r. Between integers A is
    # constant while the right side increases.
    for r in range(6):
        local=sum(1 for j in (1,5) if j<=r)
        if F(local)>F(r,3)+F(2,3):raise AssertionError(('residue-count bound',r))
    print(json.dumps(dict(record_times=count,source_count=len(starts),residue_cells=6)))

    check(count == 129 and len(starts) == 25, "declared record coverage")
