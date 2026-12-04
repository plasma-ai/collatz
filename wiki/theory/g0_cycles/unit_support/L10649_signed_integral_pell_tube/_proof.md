---
name: theory/g0_cycles/unit_support/L10649_signed_integral_pell_tube/_proof
desc: |
  With the integer divisibility guards, sharp signed approximation inequalities are equivalent to the two original Pell defects being one.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L10649_signed_integral_pell_tube/_proof

***

**Verification record.** Author-recorded, tier 0.

Suppose the two Pell equations hold. They imply

    u^2=alpha^2 t^2+delta1, v^2=beta^2 t^2-delta2.

Because t>=max(Gs,Gr), the first equation also gives u<=t and the
second v>=t. Rationalization yields

    u-alpha t=delta1/(u+alpha t),
    beta t-v=delta2/(beta t+v).

The first denominator is strictly greater than 2alpha t, and the
second is at least (1+beta)t. This proves the two signed inequalities.
It also gives the narrower ranges

    delta1/(1+alpha)<=t(u-alpha t)<delta1/(2alpha),
    delta2/(2beta)<t(beta t-v)<=delta2/(1+beta).

Conversely assume the two signed inequalities, and put e1=u-alpha t,
e2=beta t-v. The positive integers

    N1=CR^2-3g t^2=(C/Gs^2)e1(2alpha t+e1),
    N2=cg t^2-DS^2=(D/Gr^2)e2(2beta t-e2)

satisfy

    0<N1<1+delta1/(4alpha^2 t^2)=1+1/(12g t^2)<2,
    0<N2<2beta/(1+beta)<2.

They must therefore both be one. Positivity of N2 also follows directly
from v>0 and beta t>v. This proof uses the integrality of the actual
defects; a rational or modular point does not suffice.

The native junction imposes further conditions: c is a power of two,
g is odd and prime to three, 3|(cg^r-1), t,R,S are odd, the full indices
are prime to three, the retained-prime laws hold, and both rows belong
to one closed ordinary source. None is inferred from this equivalence.
The theorem itself needs only the stated positive coefficients and
integer divisibility. It is a reformulation, not a separation theorem.

## Why the coarser tube is insufficient

For g=7,s=r=1, take an outgoing solution of odd full index j>1 prime
to three to 22R^2-21t^2=1. Choose c=2^a>t^2 with a even, and put S=t.
Then the coarser bounds |R-alpha t|,|S-beta t|<1/(gt) hold, but
cg t^2-(cg-1)S^2=t^2!=1. For example j=5 gives

    t=7481, R=7309, c=2^26, S=7481.

The outgoing full indices are certified by the least unit
43+2sqrt(462), since 462 is squarefree, 463 is not a square, and
43^2-462*2^2=1. Increasing j by two uses
(R,t)->(43R+42t,44R+43t). There are arbitrarily large such t as c varies.
For matched parameters kappa2=beta-1, so the sharp incoming inequality
rejects S=t whenever t>1. These false candidates fail the incoming
conic and its full-index requirements; they do not refute a theorem
restricted to actual junctions or a stronger starting-height cutoff.

The exact evidence checks the signed equivalence on 39990,5704,39990
triples for (g,c,s,r)=(7,16,1,1),(7,16,3,1),(11,2,1,1), respectively,
with guarded odd t<=5000 and nearby positive coordinates. These are
first tests, not bounded classifications. The non-native point
(t,R,S)=(41,29,43) on 2R^2-t^2=1,11t^2-10S^2=1 illustrates why generic
quadratic norm estimates alone cannot be a native separation argument.
