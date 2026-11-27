---
name: theory/g1_tower/L3811_phase_funded_fixed_bank_windows/_proof
desc: Each fixed departure window after a recurrent fixed bank is negligible relative to its preceding arrival clock.
tags: []
sources: []
created: 2026-10-28T17:03:10Z
updated: 2026-10-28T17:03:10Z
---

# theory/g1_tower/L3811_phase_funded_fixed_bank_windows/_proof

***

Put a=log2(3), rho=49/1000 and phi=951/1000. Assume a positive
integer normalized path 2^K_i m_(i+1)=3^D_i m_i+C_i with all banks and
tolls prime to six, positive integer exponents, K_i tending to infinity,
and C_i<=2^(phi K_i). Assume the actual-word phase identities and bounds
of [[theory/g1_tower/L3810_actual_word_phase_windows/_index|L3810, which pays each incoming phase with the preceding clock]].
Suppose m_e=b at an unbounded sequence of indices e, for one fixed b.
All limits below are along those visits.

## Fixed-dimensional input

The external premise is [[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984), Theorem 2, whose fixed-dimensional inequality supplies this estimate]].
Use its display (14) over Q, S=T={infinity,2,3}. For any fixed number
of positive summands x_i with sum Z, divide their common gcd g. If
some summand is odd and another prime to three, g is prime to six and
the finite-place maxima of the divided tuple are one. The archimedean
maximum is at least Z/(g*number_of_summands). The theorem therefore
bounds Z/g by a constant times the (1+epsilon)-power of the product of
the outside parts of all divided summands and their sum. This follows
by choosing its epsilon to be epsilon/(1+epsilon). The factor g has
a nonpositive exponent after rearranging, so dropping it only weakens
the resulting upper bound. Every nonempty subsum is positive.

For a departure from b, the summands are 3^D b,C and Z=2^K m'. Thus

    2^K m' <= c_epsilon (b C m')^(1+epsilon).

For K>=21, the floor gives 2C<2^K; hence C<=3^D b, as the reverse
would imply m'<1. Substitute m'<=2*3^D b/2^K to obtain

    rho(1+epsilon)K <= c_epsilon+(1+2epsilon)log2 b+epsilon*aD.    (1)

For an arrival at b apply the same theorem to (2^K b,-C), whose three
nonempty subsums are nonzero. The maxima at 2 and 3 are again one
after division by the prime-to-six gcd; the archimedean maximum is at
least 3^D m. It gives 3^D m<=c_epsilon(b C m)^(1+epsilon).
Using log2 m<=K+log2 b-aD yields

    aD <= (phi+epsilon)K+(1+epsilon)log2 b+c'_epsilon.            (2)

These constants depend on epsilon and fixed dimension. The additive
constants remain present when b=1. No moving-target theorem is invoked.

## Phase-funded visits

L3810 gives D_e<=K_(e-1)+K_e-3. In (1), fix a sufficiently small
epsilon, divide by K_(e-1), then let the visits tend to infinity.
Rearrangement bounds limsup K_e/K_(e-1) by a quantity tending to zero
with epsilon. Consequently K_e/K_(e-1) tends to zero. The same phase
bounds give

    liminf a*zeta_e/K_(e-1)>=rho,
    D_e>=zeta_e-K_e+2.

Since log2 m_(e+1)>=aD_e-K_e+log2 b, it follows that

    liminf log2 m_(e+1)/K_(e-1)>=rho.                            (3)

On arrival, 3^D m=2^K b-C>=2^(K-1)b for large K. Combine this with
(2), divide by K, then let epsilon tend to zero:

    liminf log2 m_(e-1)/K_(e-1)>=rho.                            (4)

## Every fixed departure window is small

Fix r>=1. Put L=sum_(i=e..e+r-1)K_i and T=sum D_i. Complete
elimination expresses 2^L m_(e+r) as r+1 positive integer terms,
whose outside-part product is b product C_i. A first term is odd and
a last term prime to three. The same fixed-dimensional argument gives

    2^L m_(e+r)<=c_(r,epsilon)(b product C_i m_(e+r))^(1+epsilon).

For each edge C_i/(2^K_i m_(i+1))<=2^(-rho K_i). Multiplying the
r identities shows 2^L m_(e+r)/3^T<=2b eventually, because r is fixed
and every involved K_i tends to infinity. Substitution and a harmless
reparametrization of epsilon give

    rho L <= (1+epsilon)log2 b+epsilon*aT+c_(r,epsilon).          (5)

Phase conservation telescopes to T<=zeta_e+L<=K_(e-1)+L. Fix r and
epsilon, let e tend to infinity, then let epsilon tend to zero in (5):

    L/K_(e-1) -> 0 for each FIXED r.                            (6)

Positivity on the subsequent edges gives
log2 m_(e+r)>=log2 m_(e+1)-sum_(i=e+1..e+r-1)K_i. Therefore (3) and
(6) also imply liminf log2 m_(e+r)/K_(e-1)>=rho for every fixed r.

The order of quantifiers is essential. There is no bound on c_(r,epsilon)
as r grows. A return to b can require an unbounded number of edges;
PC_h(b), the arbitrary-length fixed-bank cycle bound, remains open.
The result does not exclude growing banks or slow regular clocks.
Positive subsums and one fixed ordinary bank are the relevant integrality
inputs. Signed controls need their own nondegeneracy and sign analysis.

**Verification scope.** Author-recorded specialization of the published
fixed-dimensional theorem. No independent verification, formal proof,
growing-dimensional estimate or solution of L527 is claimed.
