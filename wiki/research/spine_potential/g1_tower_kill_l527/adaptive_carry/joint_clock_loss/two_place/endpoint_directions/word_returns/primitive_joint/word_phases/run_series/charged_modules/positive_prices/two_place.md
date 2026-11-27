---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/two_place
desc: "Exact real-lift and ternary-location identities retain one original source; their direct consumers still require a paid growing-window estimate."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/two_place

***

Put a=log2(3), sigma_l=sum_(h<=l)r_h, Y=2^r_0 M=X+1, and c_l=2^(l+sigma_l)/3^sigma_l on one tending toll-one history with

    2^(r_(j+1)+1)m_(j+1)=3^r_j m_j+1.

Write S_(J-1)=sum_(l<J)c_l and sigma_(-1)=0. The exact restart identity is

    2^(J+sigma_J)m_J=3^sigma_(J-1)(Y+sum_(l<J)c_l).

The real series converges since c_(l+1)/c_l=2(2/3)^r_(l+1) tends to zero. None of these identities supplies a growing-support estimate.

**Real lift.** Put Z_0=Y+S_infinity, where
S_infinity=sum_l c_l is the real sum (convergent on TO-H1, since
c_(l+1)/c_l=2(2/3)^r_(l+1) tends to zero). For J>=0 put
Y_J=2^r_J m_J, Z_J=(3/2)^sigma_(J-1) 2^(-J) Z_0 (sigma_(-1)=0) and
eps_J=sum_(l>=J) 2^(l-J)(2/3)^(sigma_l-sigma_(J-1)). Then

    Z_J = Y_J + eps_J,   eps_J=(2/3)^r_J (1+2 eps_(J+1)),
    Z_(J+1)=Z_J 3^r_J/2^(r_J+1).

*Proof.* The restart identity gives Y_J=2^(-J)(3/2)^sigma_(J-1)(Y+S_(J-1)); subtract
from Z_J. The recursion for eps follows by splitting off the l=J term,
and agrees with the displayed toll-one recurrence. QED.

So the real number Z_0 times the S-unit q_J=3^sigma_(J-1)/2^(sigma_J+J)
lies within 3^(-r_J)(1+2eps_(J+1)) above the odd integer m_J, for every
J, with the same Z_0 throughout.

**Ternary location.** Each bank with index at least one
is coprime to six, m_(J+1)==2^(-(r_(J+1)+1)) mod 3^r_J, and more
generally

    m_J = Phi_J + 3^sigma_(J-1) Y/2^(J+sigma_J),
    Phi_J = sum_(l<J) 2^(l+sigma_l-J-sigma_J) 3^(sigma_(J-1)-sigma_l),

so m_J==Phi_J mod 3^sigma_(J-1) in Z[1/2], and m_J is the least positive
such residue once 2^(J+sigma_J)>Y+S_infinity.

*Proof.* Reduce the toll-one recurrence mod 3^r_J and expand the restart identity. QED.

The portable `lemmas_zt.py` probe checks the restart and ternary
identities in exact rational arithmetic on the maximal toll-one prefix
of each of 200,000 deterministic random draws below 2^60. It retains
12,518 prefixes having at least three resets, with maximum length 16.
These are finite consistency checks of the identities, not evidence
for a cofinal estimate.

## Sparse source set

The set of binary-adic sums Psi(w)=sum c_l for words whose runs tend to
infinity has Hausdorff dimension zero. Here is the counting argument
with its finite factors retained. First require every run to be at
least d>=2. The valuation k_l=l+sigma_l has successive gaps at least
d+1. Modulo 2^K, only k_l<K matters, and the increasing list of these
valuations determines every contributing term, since sigma_l=k_l-l.
There are at most

    sum_(0<=j<=K/(d+1)+1) binom(K,j)

such lists. Its base-two logarithm is at most
K H_2(1/(d+1))+o(K), where H_2 is binary entropy. Thus the dimension
is at most H_2(1/(d+1)). A fixed finite prefix changes a tail sum by a
translation and nonzero rational scaling, which preserves dimension.
Taking the countable union over finite prefixes gives the same bound
for eventually-d-large runs. A tending-run word belongs to this set
for every d, and H_2(1/(d+1)) tends to zero.

This conclusion does not exclude any specified integer or rational.
No statement that every density or measure method must fail follows
from it.

## Direct consumers and their exact gaps

The real lift suggests seeking small integer combinations of nearby
banks. Their coefficient heights must pay the maximum bank height;
the displayed restart formula charges the accumulated depth again.
The present construction supplies no uniformly short window or
cofinal source-location estimate. A relation among a window of banks
alone does not exclude the original source.

The ternary residue formulation expands into the same growing positive
sum. Applying the fixed-dimensional theorem to it still leaves an
uncontrolled dependence on the number of terms. No general
nonexistence theorem for improved effective bounds is asserted.

A per-step multiplicative estimate that pays log m_J also pays the
restart height. It cannot be treated as a bound involving only the
fixed original M. No effective theorem for a growing additive sum is
invoked here.

A sparse-gap attempt splits the exact sum into a prefix and a tail.
Their binary valuations tie because of the toll-one identity. A size
comparison closes only when the next run dominates the accumulated
height, of the scale r_(j+1)>(a-1)sigma_j+O(log Y) in the displayed
normalization. This does not cover slowly irregular tending runs;
there is no imported gap theorem with stronger paid hypotheses.

Finally, geometric repetition of the terms requires
c_(l+p)/c_l=2^p(2/3)^(r_(l+1)+...+r_(l+p)) to be constant across the
stretch, hence r_(l+p+1)=r_(l+1). Repetition merely in depth increments
does not give that property. The repeated-run construction retains
its existing scope; other auxiliary series may still supply different
arithmetic information.

These failures locate missing inputs for the specified consumers.
They do not rule out all two-place, sparse, or functional-equation
methods. The bivariate recursion and the signed integer-only test in
this collection are explicit objects outside those immediate reductions.
