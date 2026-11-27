"""First test of the safe refund including the entire certified dyadic slack.

The local cap is C_z=4/3+3*(1-(3x/(3x+1))^6), z=(3x+1)/2.
It is safely paid because F(x)>=4/3.  For x>=7 it is uniformly less
than 9/4, so a comparison with the unaged kernel born after source 8
retains a positive fraction of every such source's record mass.
"""
from fractions import Fraction as F
from .clipped_records import forest, require



def certificate():
    N = 8192
    edges = forest(N)
    arrivals = [F(0) for _ in range(N+1)]
    W = [F(1) for _ in range(N+1)]
    Utail = [F(int(z>8)) for z in range(N+1)]
    caps = {}
    Cstar = F(4, 3)+3*(1-F(21, 22)**6)
    alpha = 1-F(4, 9)*Cstar
    require(0 < alpha < 1, 'strictly subcritical eventual cap')
    reset_records = []
    for z in range(1, N+1):
        if z % 3 == 2:
            x = (2*z-1)//3
            cap = F(4, 3)+3*(1-F(3*x, 3*x+1)**6)
            caps[z] = cap
            W[z] = 1+max(F(0), arrivals[z]-cap)
            if arrivals[z] <= cap:
                reset_records.append([x,z])
            if x>=7:
                require(cap <= Cstar, 'decreasing safe own-slack cap')
        else:
            require(arrivals[z] == 0, 'no incoming record edge')
        require(W[z] >= alpha*Utail[z]+(1-alpha),
                'unaged tail survives the additional certified slack')
        if edges[z] and edges[z][0] <= N:
            v,o,m,b = edges[z]
            factor = F(3**(2*o), 1 << (2*m))
            arrivals[v] += factor*W[z]
            Utail[v] += factor*Utail[z]
    out = {'N': N, 'Cstar': str(Cstar), 'Cstar_decimal': float(Cstar),
           'alpha': str(alpha), 'alpha_decimal': float(alpha),
           'reset_records': reset_records,
           'cap_samples': {str(z): str(caps[z]) for z in (2,5,8,11,41)}}
    return out
