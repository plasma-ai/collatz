---
name: theory/g0_cycles/L2547_cubic_correction_reach/_proof
desc: "The unit source edge makes the quadratic numerator coprime to the phase gap, so a simultaneous integer correction reaches every numerator."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2547_cubic_correction_reach/_proof

***

Put A=P/q, C=n0^2 and B=n1-n0. These are integers and B is nonzero.
Since gcd(C,q)=1, choose alpha0 with

    alpha0*C = -A (mod q),  a0=(A+alpha0*C)/q.

For q=1 choose alpha0=0. Suppose a prime divides C and B. It then
divides n0 and n1, hence divides b*q by the source edge. This
contradicts gcd(n0,q)=1 and b=+1 or -1. Thus gcd(C,B)=1.

Given any integer u, choose an integer t solving

    t*C = u-a0 (mod |B|),

and set beta=(u-a0-t*C)/B and alpha=alpha0+q*t. Then beta is integral
and direct evaluation gives

    P/q^3+alpha*n0^2/q^2+beta*(n1-n0)/q
      = (a0+t*C+beta*B)/q = u/q.

The sign of B is immaterial. The initial condition q divides P is
essential to this two-stage correction: both added terms have numerator
divisible by q when expressed over q^3. The proof does not require P
to have a particular algebraic degree.

For a cubic phase-product difference, the added quadratic and linear
terms do not change a nonzero formal cubic coefficient. Nevertheless
the evaluated numerator is unrestricted. Formal nonlinearity therefore
does not itself supply a literal return. At an ordinary source q=1,
the family reaches every positive odd seed below any prescribed bound;
deciding which of them returns remains a separate dynamic problem.
