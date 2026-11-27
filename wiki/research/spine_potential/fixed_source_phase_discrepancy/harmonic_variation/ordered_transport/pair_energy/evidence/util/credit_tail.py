"""Certify positive credited debt with an analytic complete-companion tail."""
import json
from .energy import F, M, kap, root_interval, endpoints, check
from .cuts import row_energy, isum, compact

def upper_string(value):
    return str(F((value*10**16).__ceil__(),10**16))

def lower_string(value):
    return str(F((value*10**16).__floor__(),10**16))

def main():
    SOURCE_COUNT = 2**15
    L = 3*SOURCE_COUNT-1
    cut = 47
    bounds = {}
    for n in (22,26,28,55):
        check(L < 3*2**n, "every truncated companion has been born")
        rows = endpoints(range(2,L+1,3), n)
        weights = {m:root_interval(o,n) for m,x,o in rows}
        # row_energy subtracts the COMPLETE terminal mass kappa**n, even
        # though potentials here contain only the explicitly enumerated sources.
        energies = row_energy(rows,n,weights)
        partial = isum(e for m,e in energies.items() if m<=cut)
        wcut = (sum(F(w[0],M) for m,w in weights.items() if m<=cut),
                sum(F(w[1],M) for m,w in weights.items() if m<=cut))
        a_n = F(root_interval(n,n)[1],M)
        # Integral comparison along j=L+3,L+6,... bounds its inverse-square
        # sum by 1/(3L); w_j<=a**n and theta_j>=j for ALL missing sources.
        tail = F(3,2)*wcut[1]*a_n/L
        enclosure = (partial[0],partial[1]+tail)
        strip = F(15,2)*kap[1]**(n+4)*wcut[1]/2**n
        bounds[n] = (enclosure,strip)
        print(json.dumps(dict(n=n,first_cut=cut,companion_cut=L,
              energy=compact(enclosure),positive_missing_tail_upper=upper_string(tail),
              strip_upper=upper_string(strip),explicit_sources=SOURCE_COUNT,
              full_companion_count=2**n)),flush=True)

    # Rhat = E_next-E-I+L_leak; omit the nonnegative leakage only here.
    lower = bounds[28][0][0]-bounds[26][0][1]-bounds[26][1]
    check(lower > F(1,200), "credited instantaneous cut debt exceeds 1/200")
    print(json.dumps(dict(n=26,cut=47,credited_debt_lower=lower_string(lower),
          certified_gt="1/200",scope="entire depth-26 and depth-28 companion laws",
          exact_terminal_mass_retained=True)),flush=True)

    # Future boundary: after every first-copy source is born, W_(n+2j)<=a**(2j) W_n.
    # kappa<1 and a**2=sqrt(3/2)<5/4 make the strip majorants contract by
    # less than 5/16 on each parity, independently of future orbit behavior.
    check(F(3,2)<F(5,4)**2,'a squared is below 5/4')
    check(cut<3*2**26,'the whole first-copy cut is born')
    future_credit=F(16,11)*bounds[26][1]
    check(future_credit<F(1,10**6),'all unused boundary credit is below 10^-6')
    monotonicity_defect=bounds[28][0][0]-bounds[26][0][1]-future_credit
    check(monotonicity_defect>F(1,200),'future-boundary-only monotonicity fails')
    print(json.dumps(dict(future_boundary_credit_upper=upper_string(future_credit),
          corrected_potential_growth_lower=lower_string(monotonicity_defect),
          scope='any correction 0<=P_26<=future_credit and P_28>=0',
          certified_growth_gt='1/200')),flush=True)
