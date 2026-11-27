---
name: research/g0_cycles/nonaffine_words/quotient_images/scope_limits
desc: "Exact failures of local scale continuation and broad count/congruence inferences, without a universal ban on non-affine selection."
tags: []
sources: []
created: 2026-10-27T18:26:12Z
updated: 2026-10-27T18:26:12Z
---

# research/g0_cycles/nonaffine_words/quotient_images/scope_limits

The [[research/g0_cycles/nonaffine_words/quotient_images/_index|changed-count sketch]]
keeps the uniform ordinary supplier open. The following failures concern
specified inferences, not every source-dependent operation.

## Global scale, not local persistence

For integer Q_i, the candidate coordinate is nearest(alpha Q_i)-z,
with the centered half-open convention. All changes occur at
alpha=(2n+1)/(2Q_i). The candidate graph is right-continuous and has no
isolated graph values. Every open scale cell contains dyadic scales.
For an odd determinant D>1, scales p/D^h with p odd are also dense.
Thus full-conductor odd moduli restrict rational domains but do not add
integer image graphs beyond unbounded dyadic scales. The modulus name
alone does not encode a new ordinary selection theorem.

On the 5x+1 source through 13, Q=(52,66,83), radius zero gives

    alpha=1023/1024: V=(52,66,83), odd image=(13,33,83), a source cycle;
    alpha=1017/1024: V=(52,66,82), odd image=(13,33,41), no graph cycle.

A component can disappear without a replacement. Continuity cannot supply
the required lower-rank component. The exact complete scan in 0<alpha<=1
has 202 cells for this source and 104 for the source through 17. Their
first period-two output regions at R=0 are [5/166,13/166) and
[5/86,13/86), respectively. The positive 3x-1 period-seven control has
476 cells and a first (5,7) region [1/14,3/26). These finite successes
support global selection as a question; they do not prove it.

## Arc identities do not prohibit arithmetic selection

For a source arc u with k odd steps and a halvings, from x_i to x_(i+k),
its fixed point is

    z=x_i+2^a*(x_(i+k)-x_i)/(2^a-m^k).

This is an exact endpoint-divisibility condition. It does not prohibit an
arithmetic rule for selecting the arc. On the negative unit period-seven
cycle, the (1,2) arc from -37 to -41 has determinant -1 and correction 32,
so its fixed point is -5. The literal target (-5,-7) has period two.

For the 3x+295 source (977,1613,2567,1999,1573,2507), retaining its first
(1,1) arc and final (3) arc gives target (1121,1829,2891). The seam
is 2567-2507=60, determinant five, and correction 4*3*60/5=144.
The target maximum rises but its actual period falls from six to three.

## Presented counts do not determine primitive period

If full affine source and target block maps F,G satisfy
G composed with Phi = Phi composed with F, where Phi has nonzero degree h,
comparison of leading coefficients forces target presented counts
(K',A')=(hK,hA). It says nothing by itself about primitive period.
For the preceding forcing-295 source F with word (1,1,2,2,1,3), let G
have word (1,1,3)^2 and Phi(x)=x+144. Both presented counts are (6,10)
and G composed with Phi = Phi composed with F, but primitive periods are
six and three. Dividing by 295 gives the unit-rational version
Phi(x)=x+144/295. This does not refute the presented-count identity.

The [[theory/g0_cycles/L2797_polynomial_denominator_bound/_index|degree-qualified denominator restriction]]
remains valid. It neither forbids the example nor forces every useful
non-affine operation into its polynomial hypotheses.

## Unrestricted congruences versus a word's fixed point

The implication D divides Dx implies D' divides lambda*Dx for every
integer x, with gcd(lambda,D')=1, forces D' divides D by setting x=1.
A fixed source word has x=C_w/D, not an unrestricted integer. Further
word identities or source constraints are outside this elementary lemma.
Even for prime D>4K, the determinant-divisor argument excludes only
smaller-K targets in that stated class, not same-K smaller maxima.
No uncertified probable-prime census is needed for the conditional fact.

## Phase-insensitive Fourier counting

For a nonempty finite multiset of words, let n_r be its integer residue
counts modulo D and S(h) their Fourier sums. Inversion at an occupied
residue and the triangle inequality give

    sum_h |S(h)|/D >= max_r n_r >= 1.

Consequently the phase-insensitive upper bound
n_0<=N/D+sum_(h!=0)|S(h)|/D can never be strictly below one. It cannot
certify zero occupancy at the selected residue. Signed residue-specific
estimates are outside this obstruction and remain unproved here.

The [[research/g0_cycles/nonaffine_words/quotient_images/evidence/_index|exact checks reproduce the cycle and scale counterexamples]].
The older [[research/g0_cycles/nonaffine_words/closure_failures|inverse and denominator-7/3/139 projection failures]]
retain their original scopes. Same-cell and dual suppliers also remain
open; identifying an existence problem with the least-counterexample
argument is not a prohibition on trying to solve it.
