---
name: research/models_computation/tao_power_rate/overlap_continuation
title: Continuation beyond overlapping long triangles
desc: An exact central-fiber restart retains an exponentially growing quotient core; finite counts locate later white marks but leave uniform decay open.
tags: []
sources: []
created: '2026-10-25T00:07:03Z'
updated: 2026-10-25T02:14:24Z
---

# Continuation beyond overlapping long triangles

***

The [[research/models_computation/tao_power_rate/fixed_height_fourier|global marked-tail route]]
survives the failure of a local exponential overlap charge. This note
continues the actual counterexample family, retaining the common frequency
and conditional word law. Its identities and conditional implications are
author-recorded without independent review. No uniform mixing estimate or
power-density bound is established here.

## Conditional block law and inherited frequency

Use the family in
[[theory/models_computation/tao_power_rate/L1179_polynomial_overlap_entry/_index|L1179, which supplies the actual overlap event]]
with epsilon=2^(-E), E>=7 fixed and M sufficiently large. Put
sigma=log_2(3), g=E+3, n=8M, d1=4M and j2=M+2, and set

    N2=6M-2, q2=3^N2,
    D=floor(8 sigma M)-4M-E-5,
    d2=D-g, l1=4M+3, e2=l1+g,
    r2=least odd positive integer prime to three at least q2/2^D,
    r1=2^D r2-q2, xi=r1 2^(l1-1) mod 3^n.

Write b_j=a_(2j-1)+a_(2j) for the pair sums. The event E_M imposes
b_1=3, sum_(j=2)^M b_j=4M-3, b_(M+1)=g and b_(M+2)=3.
Condition on E_M and A_n=2n.
The word splits into five independent uniform positive-composition blocks:

| Block | Number of letters | Total height |
|---|---:|---:|
| First marked pair | 2 | 3 |
| Middle | 2M-2 | 4M-3 |
| Unmarked jump | 2 | g |
| Second marked pair | 2 | 3 |
| Tail | L=6M-4 | H=12M-E-6 |

This follows by counting: every positive n-composition of 2n has the
same weight, and these five prescribed block sums are exactly the event.
The number of completions is a product of the five composition counts.
In particular H=2L+(2-E), so the tail remains in a central height fiber.

For concatenated words the offset after a prefix with a letters and total
height h is multiplied by 3^a 2^(-h). Therefore the tail's primitive
frequency at conductor L is

    eta = xi 2^(-e2) mod 3^L
        = 2^(d2-1) r2 mod 3^L.                         (P1)

The second equality follows by reducing the entry identity at conductor
N2=L+2 and dividing by two. It is important to remove two conductor
digits, not to keep N2 for the tail. Its pair colors agree exactly:

    xi 2^(1-e2-y) / 3^(n-2(j2+j)+2)
       = eta 2^(1-y) / 3^(L-2j+2) mod 1.

Let f_(L,H) be the fixed-height coefficient from
[[theory/models_computation/tao_power_rate/L1178_fixed_height_fourier_window/_index|the fixed-height Fourier interface]]. The
conditional characteristic expectation on E_M factors into five complex
block factors; the first four are head factors at their actual, larger
conductors, each of modulus at most one. Hence

    |E[e(xi X_n/3^n) | A_n=2n, E_M]|
       <= |f_(L,H)(eta)|.                              (P2)

This is an exact bound on the actual complex conditional expectation.
It is not an upper bound on the positive marked-white majorant.
Nor does controlling this single event bound the complementary words.

## The ordinary core grows exponentially

The arithmetic construction gives, with no asymptotic approximation,

    0 < r2-q2/2^D < 4,
    2^(g+1) [2^(d2-1)r2] = q2+r1.

Since D-N2 sigma tends to minus infinity, r1/q2 tends to zero.
The positive integer eta0=2^(d2-1)r2 is already a centered representative
modulo 3^L for large M; indeed

    eta0/3^L = (9/2^(E+4))(1+r1/q2) < 1/2.

Writing k=d2-1 and u=r2, the exact asymptotic parameters are

    k/L -> a=(4 sigma-2)/3 = 1.4466166676...,
    log_2(u)/L -> b=(2-sigma)/3 = 0.1383458331...,
    a+b=sigma.

Thus u grows exponentially, despite the limiting normalized real
coordinate eta0/3^L being the simple dyadic rational 9/2^(E+4).
Discarding that growing core would remove the information in the actual
common frequency. A proof for a fixed finite list of odd cores cannot be
substituted at this restart.

The height remaining after the second top is exactly

    H-d2=16M-floor(8 sigma M)+E+2
         =(2-sigma)n+O_E(1).                           (P3)

This locates the part of the path from which a successful whole-chain
argument must recover its cost. P3 alone does not force any white mark:
new black entries remain possible there.

## Conditional decay supplier

Here is a more specific replacement test than an unspecified cost for
overlap. Suppose for this quotient-core sequence u=u_M, all 1<=r<=L_M,
and all real tau there were a constant C independent of M,r,tau with

    |Phi_r(u_M,tau)| <= C u_M^kappa rho^r,             (QC)

where 0<rho<1 and kappa>=0. The
[[theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/_proof|first-crossing identity with its size twist retained]], with
the original frequency eta0=2^k u, gives

    |Phi_L(eta0,tau)|
       <= (1+C u^kappa) rho^L
                    ((1+rho)/(2rho))^k.              (P4)

For the cold term use P(Bin(k,1/2)>=L) <=
rho^L E[rho^(-Bin(k,1/2))]. For the warm terms use the same binomial
generating function; all remaining depths lie between 1 and L, exactly
the range in QC. Thus the sufficient strict inequality is

    log rho + a log((1+rho)/(2rho)) + kappa b log 2 < 0.  (P5)

As an algebraic example, rho=1/2 and kappa=1 satisfy P5: its left side
is (log 2)(4 sigma^2-7 sigma+1)/3. The elementary integer inequality
3^17<2^27 gives 1<sigma<27/17. The quadratic is increasing above 1,
and at 27/17 it equals -8/289, so the exponent is strictly negative.
This example verifies the implication; QC at those parameters is not
asserted and has not been derived from Tao's polynomial theorem.

Finally Fourier inversion in height gives
p_(L,H)|f_(L,H)(eta)| <= sup_tau |Phi_L(eta,tau)|.
Since H=2L+O_E(1), L1178's explicit mode bound makes 1/p_(L,H)
polynomial in L. Hence QC satisfying P5 would give an exponential bound
in P2, even though E_M itself costs only a polynomial probability.

QC is a family-specific open supplier, not an unconditional new mixing
theorem, not a bound for the positive majorant, and not the full power
win. It replaces the false local path-price step with an actual complex
coefficient question. The all-core supplier of L1161 remains necessary
for that particular general reduction; this restricted version only
addresses the present counterexample family.

## Finite continuation counts

The [[research/models_computation/tao_power_rate/evidence/overlap_continuation/_index|exact block-count evidence]]
computes the conditional distribution of marked whites on the overlap event,
using integer colors and composition counts. It independently enumerates
1,736 small words and checks the equality of original and restarted
coordinates. The formulas and full input ranges are retained with the entry
point; no external data is needed.

For E=7 let W_late count only marked whites strictly above the second top.
The table conditions on E_M and A_n=2n and uses cutoff
max(1,floor(n/100)). Probabilities and logs below are floating presentations
of exact integer ratios, not certified asymptotic estimates.

| n | cutoff | Probability W_late is at most cutoff | Minus log probability divided by n |
|---:|---:|---:|---:|
| 64 | 1 | 0.2342626219 | 0.0226767575 |
| 128 | 1 | 0.0613056588 | 0.0218115869 |
| 256 | 2 | 0.0146480277 | 0.0164978499 |
| 512 | 5 | 0.0036491419 | 0.0109634048 |
| 1024 | 10 | 0.0000850301 | 0.0091528368 |

At n=1024 the conditional total-W lower-tail probability is approximately
0.00007986225, and its zero-white probability is approximately 2.7822e-13.
The overlap event itself has probability approximately 1.1170e-5.
Thus cheap entry does not give cheap avoidance of whites in these finite
instances. Nearly all the observed low-white cost remains when only points
beyond the second top are charged. No rate is extrapolated from the table.

## Remaining input and controls

The [[theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart/_index|fixed-height cut-set restart]]
keeps the endpoint and reduces the conditional complex question to one
remaining-height band. Its
[[research/models_computation/tao_power_rate/quotient_core_bounds|actual-core bounds and phase analysis]]
give finite certified tests, not a uniform estimate. The
[[theory/models_computation/tao_power_rate/L1180_shadow_return_counterexample/_index|shadow-return counterexample]]
also rules out charging every local shadow excursion at an exponential
probability cost; it is a different core family and leaves this one open.

The positive continuation question is whether, for some w,c>0,

    P_(L,H,eta)(W_late<=w n) <= C exp(-c n)

uniformly over this family. It remains open. QC is a separate complex
coefficient supplier. Even proving either restricted estimate would only
address this family; the global route needs all primitive frequencies and
a fixed height window. Treating the bounded limiting real coordinate as a
bounded integer core loses essential frequency information.

Negation conjugates coefficients and preserves all counts, consistently
with 3x-1. The unused height margin relies on 2-log_2(3)>0 and is negative
for base five. The words are finite positive integer compositions with one
primitive integer frequency. Positive-integer orbit information enters
through L1150, not through these finite word identities.
