---
name: research/spine_potential/g1_tower_kill_l527/residue_lifts/packet_arithmetic
title: "The complete-chain arithmetic gap"
desc: "Exact pd-packet surplus, intermediate-bank charges, adaptive grouping failure, and the corrected uniformity quantifiers."
tags: []
sources: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# The complete-chain arithmetic gap

***

Take successive sufficiently late pd anchors c_i of a hypothetical positive
integer H1 orbit. Let d_i be their depths, G_i the time from the exit of
the first odd run to c_(i+1), and o_i the odd count in that gap. Put

    a_i=d_i+o_i,  b_i=G_i+d_(i+1),
    2^b_i m_(i+1)=3^a_i m_i+tau_i.

The first anchor c_0 is fixed once. Its bank M=m_0 is one finite positive
integer, affinely determined by the initial seed and that fixed prefix.
Removing a finite prefix preserves H1. This permits a single initial
restart; it does not permit replacing M by a new bank at every row without
the joining costs computed below.

The gap starts and ends even. In y=x+1 coordinates, its affine numerator
tau_i at y=0 is positive and odd: the first even source is odd and every
later source is even. Starting at zero and applying the two clock branches
also gives tau_i<=2^G_i(3/2)^o_i. These are the packet estimates of
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]].
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 identifies the next pd anchor as the exit's future maximum]],
giving Q_i=3d_(i+1)-2G_i>0.

With alpha=log2(3), delta=(5-3alpha)/2>0, and
sigma_i=b_i-log2(tau_i), it follows that

    sigma_i >= d_(i+1)-(alpha-1)o_i > delta*d_(i+1).

H1 supplies tending depths and clearances. The sign of delta is exactly
27<32; replacing 3 by 5 makes this constant negative. Positive tolls are
an independent sign assumption.

One cannot improve the leading constant merely by retaining all internal
pd restrictions. [[theory/g1_tower/residue_lifts/L3235_positional_packet_surplus_sharpness/_index|L3235 constructs a formal H1 word attaining delta asymptotically]],
with all intermediate anchors dominated and forward multiplier tending to
infinity. That result does not assert any integer realization.

## The complete row and the failed induction

Let A_n=sum_(i<n)a_i and B_n=sum_(i<n)b_i. With the same M=m_0 throughout,

    2^B_n m_n = 3^A_n M
       +sum_(i<n)3^(A_n-A_(i+1))2^B_i tau_i.

[[theory/g1_tower/residue_lifts/L3231_proper_packet_subsum_valuations/_index|L3231 proves exact first-missing-carry valuations for every proper subsum]].
This is stronger than nonvanishing. It still does not bound the full sum.
Its initial segment through i<j is

    3^(A_n-A_j)2^B_j m_j,

and thus contains the full intermediate integer bank m_j.

For epsilon>0 define

    D_n(epsilon)=B_n-log2(M)-sum_(i<n)log2(tau_i)
                    -epsilon*log2(2^B_n m_n).

Define D_i^loc by the same expression for one row, starting at m_i.
Expanding the definitions gives the exact identity

    D_n(epsilon)=sum_(i<n)D_i^loc(epsilon)
                     +(1+epsilon)sum_(1<=i<n)log2(m_i).

The missing joining-bank term is positive and not an endpoint correction.
At epsilon=0 the checked rational identity is

    2^B_n/(M product_i tau_i)
      =product_i[2^b_i/(m_i tau_i)] * product_(1<=i<n)m_i.

The cofactor identity gcd(m_i,m_(i+1)) divides tau_i follows by subtracting
the two sides of a row. When every toll is 1, adjacent banks are coprime.
Coprimality does not bound their ordinary sizes or remove them from the
displayed product. No amortization estimate for that product is supplied.
The proper-subsum test succeeds; the proposed induction stops at the bank
height, not at degeneracy.

## Positive grouping and slow-depth repairs

On g=1 the rows have a_i=d_i, b_i=d_(i+1)+1, and tau_i=1. For any
partition into positive consecutive groups, the first summand of each
grouped toll is already large.
[[theory/g1_tower/residue_lifts/L3232_positive_packet_grouping_loss/_index|L3232 bounds every adaptive partition]]:
with k groups, start set J, and S_n=sum_(i<n)d_i,

    retained surplus <= -(alpha-1)S_n+(d_n-d_0)+n
                           +alpha sum_(s in J)d_s.

Linear ramps need asymptotic group fraction at least 1-1/sqrt(alpha) to
retain nonnegative surplus. Logarithmic ramps need at least
(alpha-1)/alpha. In particular o(n) positive groups do not support a
fixed-dimensional repair. Signed forms and nonseparable estimates are
outside that obstruction, but no useful such form is constructed here.

A generic superlinear dimension-only error is also insufficient for all
formal H1 words. If E(n)>=0 and E(n)/n is unbounded, choose increasing n_j
with E(n_j)>=j^2*n_j. Choose nondecreasing depths on long plateaus, increasing
by one between them, with d_i<=j+2 up to n_j, and g_i=1. All anchor
scores decrease; Q_i=3d_(i+1)-2 tends to infinity. This is formal H1, but

    F_(n_j)=sum_(i<n_j)d_(i+1)<=(j+3)n_j,
    E(n_j)/F_(n_j)>=j^2/(j+3).

So an error merely o(n^2) does not give o(F_n) on all tending schedules.
This is not a counterexample to a bound restricted to actual integer chains.

## Correct supplier and conditional conclusion

The literal all-chain assertion D_n(epsilon)=o(F_n) is false. On the actual
1--2 cycle, M=m_i=1, a_i=1, b_i=2, tau_i=1, F_n=n, and

    D_n(epsilon)=2(1-epsilon)n.

For an actual H1 chain, on the other hand, the packet surplus gives
B_n-sum log2(tau_i)>delta F_n. The clock bound y_(t+1)<=(3/2)y_t gives

    log2(2^B_n m_n)<=alpha(B_n+d_0)+log2(M),
    B_n<(5/2)F_n.

Therefore

    D_n(epsilon) > [delta-(5alpha/2)epsilon]F_n
                    -(1+epsilon)log2(M)-alpha*epsilon*d_0.

For epsilon=1/100 the coefficient is positive: 3^5<2^8 gives alpha<8/5,
so that coefficient is greater than 3/50. An H1-restricted o(F_n)
upper bound would contradict this and prove L527. Its converse follows
vacuously from L527, so that formulation is target-equivalent.

An alternative sufficient supplier, not asserted, is the all-chain bound

    D_n(epsilon)<=C(epsilon,M,d_0)n+K(epsilon,M,d_0).

It respects cycles if C is large enough. H1 gives F_n/n tending to infinity,
so it closes the same contradiction. Whether L527 implies this stronger
all-chain statement is unknown. Generic positive S-unit obstructions do not
refute it on the compatible-chain domain; one must retain those hypotheses.

**Exact failure point.** No complete-chain bound of either required strength
has been proved. Finite windows, proper subsums, adjacent gcds, positive
grouping, and stronger positional toll estimates do not supply it. A new
construction must keep the one original M and control the total arithmetic
height without the accumulating intermediate-bank term.
