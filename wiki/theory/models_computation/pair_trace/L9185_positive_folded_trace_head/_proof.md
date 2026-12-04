---
name: theory/models_computation/pair_trace/L9185_positive_folded_trace_head/_proof
desc: "Complete argument and precise scope for L9185."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9185_positive_folded_trace_head/_proof

***

Let S(y)=(3y+1)/2^v2(3y+1) on positive odd integers. After k odd
steps put c_k(y)=3^k/2^(sum a_i), L_k(y)=S^k(y)/c_k(y), and q=3^k.
Keep the squared law of L9184, including its entropy obstruction. Do
not require mixing. Let a_r be the unique positive odd integer in [1,2q]
congruent to r modulo q (q is odd). Then the density identity of L9184 gives the exact trace

    H_k^+ = sum_(y positive odd) [c_k(y)/S^k(y)]^2
          = q sum_(r mod q) nu_k(r)
                sum_(j>=0) (a_r+2qj)^(-2).            (6.1)

This keeps the positive physical lift a_r. Replacing it by Haar integration,
by an absolute Fourier norm, or by the signed least residue would change
the assertion. Every summand on the first line is one original positive
integer. The second line is exact summation of its full-conductor words,
not a probabilistic substitute for the fixed initial measure.

Positive carry bounds the source tail by 1/Y, uniformly in k. At L6000's
retained scope, dominated convergence gives

    lim_k H_k^+ = sum_(y odd and divergent) L(y)^(-2).  (6.2)

Positive cycles contract their clock, as in L7552. Every even source is
uniquely 2^r y with y odd, and on a divergent class
L(2^r y)=2^r L(y). Thus the full original-source boundary in L7552 is
exactly (4/3) times (6.2). The fixed initial weights have not changed;
the dyadic classes have been summed exactly. This does not authorize
dropping either birth tail in a finite paid-cut calculation.

### An explicit finite moving head

For k>=1 put

    q=3^k,   A_k=ceil(sqrt(kq)),
    J_k=q sum_(1<=x<=A_k, x odd) nu_k(x modq)/x^2.

Then

    0 <= H_k^+ - J_k <= 1/k + 1/(2q).                 (6.3)

Proof: A_k<=q. In the first odd period, the omitted representatives
exceed A_k, so their contribution is at most q/A_k^2<=1/k. In all
later periods use a_r+2qj>=2qj and sum nu_k=1. Their total is at most
zeta(2)/(4q)<=1/(2q). This proves (6.3) without a time cutoff, an
orbit maximum assumption, or a replaced source law.

Every fixed positive odd source is retained in this head eventually.
Indeed S(x)+1<=(3/2)(x+1), and hence

    S^k(y)/A_k <= (y+1)(sqrt(3)/2)^k/sqrt(k) -> 0.     (6.4)

This assertion is unconditional. In particular (6.3) does not discard
the phase-zero atom as a logarithmic physical-horizon truncation would.
This moving boundary retains each fixed original integer without a horizon cutoff.

Combining (6.1)-(6.4):

    J_k -> 0  iff  L529.                              (6.5)

The equivalence is a characterization, not an established limit. It is
not a strictly weaker intermediate statement. The operation it makes available is the explicit
finite recursion with the exponent probabilities in L9184, tested against the positive inverse-square
kernel, with a vanishing analytic remainder. The naive Fourier norm
does not control that operation, as L9184 and L9187 show.

### A concrete analytic form for the next attack

Write P_k(t)=sum_r nu_k(r)t^(a_r). For 0<t<1, Tonelli gives

    H_k^+ = q integral_0^1
                 (-log t) P_k(t)/[t(1-t^(2q))] dt.    (6.6)

The coefficients are obtained by the exact chronological recursion
nu_(k+1)=sum_a (3/4^a) (z -> (3z+1)/2^a)_* nu_k. The required
new estimate is a bound on (6.6), or directly on J_k, that tends to
zero while retaining a_r and the source phase. This positive-real
polynomial integral, rather than uniform Fourier smoothing, is a
concrete positive-kernel construction. No inequality that supplies
its vanishing has been proved here.

The first direct analytic closure was also tested. The integrand in (6.6)
tends to zero at each fixed t<1: write it as

    (-log t)/t * sum_(x odd) x^2 mu_k(x) t^x,

where mu_k(x)=q nu_k(x modq)/x^2. Each fixed endpoint mass tends to
zero, and the remaining sum is bounded by
H_0^+ sup_(x>X) x^2 t^x, which tends to zero as X grows. But the
available uniform majorant is

    H_0^+ (-log t)/t * sup_(x>=1) x^2 t^x,

of order 1/(1-t) near one, hence not integrable. Dominated convergence
does not close (6.6). The exact missing input is uniform integrability
of this positive boundary layer, or equivalently the vanishing weighted
head J_k. A divergent fixed source would put persistent mass in that
layer, so neither pointwise convergence nor strict loss pays it. The
next estimate has to use the arithmetic recurrence of the positive
representatives; no generic analytic interchange is left implicit.

### First test, including the sign distinction

The code computes the finite laws through k=10 and sums 64 physical
periods in (6.1). The omitted-period bound is exactly
1/[4q(64-1)]. Independently, it follows all odd original sources through
65536 for k odd steps, bounding the missing source mass by 1/65536.
These enclosures overlap in every tested case. Law evaluation and sums
at the larger depths are floating diagnostics, with the separate exact
geometric-exponent tail at most k*4^(-80); roundoff is not certified.

| k | A_k | J_k, numerical | H_k^+, 64-period subtotal | negative-odd fold subtotal |
| --- | --- | --- | --- | --- |
| 1 | 2 | 0.600000 | 0.764671 | 2.52259 |
| 4 | 18 | 0.182573 | 0.192775 | 27.5264 |
| 7 | 124 | 0.0471789 | 0.0509762 | 312.021 |
| 10 | 769 | 0.0162655 | 0.0167272 | 3552.03 |

For k=10 the exact omitted-period bound is 1/14880348. The numerical
decrease does not establish decay, a rate, or a future upper bound.

The negative fold cannot be treated as an error to be discarded: its
source -1 is a fixed point of the signed extension of 3x+1 and contributes
(9/4)^k. Negation identifies that fold with the positive 3x-1 calculation.
Thus the placement of the positive representatives is a genuine sign-sensitive
part of the consumer. It passes the minus control by retaining, rather than
averaging away, its growing normalized cycle mass.

## Verification and scope

This argument is author-recorded. The [[research/spine_potential/reachable_pair_potential/trace_laws/evidence/_index|shared evidence recomputes the exact finite witnesses and labels floating diagnostics]]. Neither an asymptotic positive-head estimate nor independent verification is claimed.
