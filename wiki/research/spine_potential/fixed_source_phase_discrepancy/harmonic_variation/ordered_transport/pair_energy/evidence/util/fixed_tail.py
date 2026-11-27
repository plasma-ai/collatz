"""All-horizon complete-companion tail test for the fixed original cut M=47.

Only the 16 fixed first-copy trajectories are enumerated. The second-copy
law at every depth is bounded analytically by the summable source kernel.
"""
from .energy import F,kap,check
import json

def main():
    cut=47
    rows=[(m,m,0) for m in range(2,cut+1,3)]
    trajectory=[rows]
    n=0
    while not all(x in (1,2) for m,x,o in rows):
        rows=[(m,(3*x+1)//2 if x%2 else x//2,o+x%2) for m,x,o in rows]
        n+=1;trajectory.append(rows)
        check(n<=68, "declared cycle entry bound")
    burn=n
    check(burn==68, "exact common cycle entry time")
    check(rows == [(2,2,34),(5,1,33),(8,2,33),(11,1,33),
                   (14,1,33),(17,2,33),(20,1,32),(23,2,33),
                   (26,1,32),(29,2,33),(32,2,32),(35,1,32),
                   (38,2,33),(41,2,40),(44,1,32),(47,1,39)],
          'literal cycle data in L10435')
    for _ in range(3):
        rows=[(m,(3*x+1)//2 if x%2 else x//2,o+x%2) for m,x,o in rows]
        n+=1;trajectory.append(rows)
    for r in (0,1):
        for (m,x,o),(mm,xx,oo) in zip(trajectory[burn+r],trajectory[burn+r+2]):
            check((m,x)==(mm,xx) and oo-o==1,('literal two-cycle certificate',m,r))

    alpha=F(9,8);tau=F(243,256);rho=F(487,500)
    check(alpha**4>F(3,2),'a=(3/2)^(1/4) < 9/8')
    check(tau==F(3,4)*alpha**2 and tau<1,'mixed kernel two-cycle ratio')
    check(kap[1]<rho<1,'certified fair decay upper bound')
    C=[]
    for j,rows in enumerate(trajectory):
        value=F(45,2)*alpha**j*sum(F(3**o,2**j) for m,x,o in rows)
        C.append(value)
    for r in (0,1):
        check(C[burn+r+2]==tau*C[burn+r],'geometric complete-companion envelope')
    initial=sum(C[2:burn],F(0))
    cycle=(C[burn]+C[burn+1])/(1-tau)
    leak=F(15,2)*rho**4/(1-rho**2)
    budget=initial+cycle+leak
    integer_budget=budget.__ceil__()
    check(budget < 4730649 and integer_budget == 4730649, 'strict stated STP constant')
    print(json.dumps(dict(fixed_cut=cut,original_sources=list(range(2,cut+1,3)),
        first_all_cycle_time=burn,cycle_rows=trajectory[burn],
        first_parity_envelopes=[str(C[burn]),str(C[burn+1])],
        exact_two_step_ratio=str(tau),sum_positive_debt_upper=str(budget),
        integer_STP_constant=integer_budget,complete_companion_depth='all n; analytic envelope',
        universal_STP='OPEN')),flush=True)
