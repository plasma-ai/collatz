---
name: research/cofactor_approximation/kernel_selection/width_repair/normal_indices
title: "Boundary identities and normal-index supply"
desc: "Canonical nonzero certificates reduce the source-exclusion input to quantitative control along unbounded normal indices."
tags: []
sources: []
created: 2026-10-28T22:15:00Z
updated: 2026-10-28T23:25:01Z
---

# Boundary identities and normal-index supply

[[research/cofactor_approximation/kernel_selection/width_repair/_index|..]]

[[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/evidence/_index|evidence/]]: Exact retained pairs, finite binary sources, primitive minors and ordinary controls.

[[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/source_flatness/_index|source_flatness/]]: Exact source-content transport exposes the quantitative binary supplier without supplying it.

***

The target is ordinary positive exclusion for the binary block language
of [[theory/models_computation/L9252_binary_block_positive_exclusion/_index|L9252]].
With p=243, q=128, R=115 and rho=p/q, write
qv_(j+1)=pv_j-9+eps_j, b_j=Rv_j-9, and w_j=b_j+eps_j.
Then qb_(j+1)=pb_j+R eps_j, with eps_j in {0,1}, and
w_j=q(v_(j+1)-v_j). One actual positive original has b_0>=106 and
b_j=kappa rho^j-tau_j, where 0<=tau_j<=1 and b_0<=kappa<=b_0+1.
All windows here begin at that original, not at newly chosen residue
representatives.

The [[research/cofactor_approximation/kernel_selection/width_repair/_index|width argument]]
gives source recovery and conditional useful-selection consumers. The
following sketch replaces unspecified extra relations by a canonical
primitive minor relation at a specified type of index.

1. **Held, author scope:** a hypothetical infinite positive ordinary source
   has unbounded r for which D_r=det(w_(i+j))_(0<=i,j<r) is nonzero.
2. **Held, author scope:** at each such normal index, form
   M^-_r=(eps_(i+j)-eps_i)_(1<=j<r,0<=i<r). Its primitive signed-maximal-minor
   vector f_r spans its integer kernel and has source value
   N_r=D_r/g_r!=0, where g_r is the full gcd of those minors. The ordinary
   endpoint gives q^r|N_r.
3. **[GAP] Quantitative supply:** on an unbounded subsequence of those
   indices prove |f_r(rho)|/q^r ->0 and ||f_r||_1/p^r ->0. It suffices
   to prove ||f_r||_1<=C^r with a fixed 1<C<16384/243. The evaluation
   version can permit larger norms with cancellation; neither is held.
4. **Held conditional exclusion:** q^r<=(b_0+1)|f_r(rho)|+
   ||f_r||_1 rho^(-r) contradicts step 3 at the same fixed original.

[[theory/models_computation/L9262_normal_index_source_certificate/_index|L9262]]
proves steps 1, 2 and 4. It needs one canonical relation along an
unbounded subsequence rather than two relations at every large width.
It also proves the latter two-relation consumer without a separate
gcd-classification or freezing premise. No strictly weaker K conclusion
is assigned: a source-only universal supplier, combined with its consumer,
is equivalent to exclusion by the usual vacuity implication. The strength
of this auxiliary exclusion against full Collatz convergence is unknown.

## The finite boundary is not a blanket obstruction

For f let F_j=sum f_i w_(i+j) and B_j=sum f_i eps_(i+j). Then
qF_(j+1)-pF_j=q(B_(j+1)-B_j). Kernel membership alone is not source
annihilation. On the fixed original, ||f||_1(kappa rho^d+1)<q^m
traps a vector in ker M_(m,d) to zero source value, and hence m zero
shifts. A window beginning at J instead costs kappa rho^J.

[[theory/models_computation/L9261_narrow_relations_boundary/_index|L9261]]
proves the exact first boundary of two coprime degree-J+1 polynomials
with J zero shifts. With the reduced Bezout denominator c and integer t,
c w_0=t Delta_phi, where phi has degree at most J, J zero shifts and
Delta_phi=sum phi_i(eps_(i+J)-eps_i). This quantity is nonzero for
w_0!=0 and divisible by q when the next ordinary endpoint is available.
The four retained ternary pairs satisfy this identity, including a
leading coefficient gcd of two.

The formula neither supplies nor prohibits a further estimate. In
particular ||phi||_1<q would force its binary discrepancy to vanish and
exclude the hypothetical source. Proving such a bound is still an open
quantitative task. Consistency of an identity on a hypothetical source
does not imply that no additional bound can contradict that source.

The same theorem propagates the primitive gcd h of two nonproportional
degree-at-most-m annihilators through L=m+d-deg h shifts, where d is
their actual maximum degree. It excludes a coprime pair on a nonzero
source. At one scale it permits nontrivial factors: the plastic polynomial
X^3-X-1 holds for nine shifts on the ordinary ternary source from b_0=1
before failing. Pairwise gcds can have additional powers of X. Eventual
all-scale pair supply instead forces a fixed recurrence through the
Hankel argument of L9262, independently of these finite factor cases.

## Attempts at the quantitative input

The binary maximal-minor estimate gives

~~~text
||f_r||_1 <= r^(r/2+1)/(2^(r-1)g_r).                      (1)
~~~

With only g_r>=1, its logarithm divided by r is unbounded. Thus this
particular estimate does not imply the fixed exponential rate needed on
unbounded indices. This is not a lower bound for the actual f_r, and does
not refute a stronger bound using the actual source.

Ordinary divisibility does not automatically enlarge g_r. On the infinite
ternary source from b_0=1, r=3 gives f_r=-2-4X-3X^2, g_r=1 and
D_r=N_r=-27. All the power of q lies in N_r. The finite binary controls
also have full minor gcd one at large tested normal indices. A new
source-specific divisibility theorem would need additional hypotheses.

The unrestricted extension of a triangular 4^r bound to arbitrary binary
shortened kernels is refuted by
[[theory/models_computation/L9263_binary_primitive_minor_height/_index|L9263]].
Its one-dimensional kernel has primitive norm

~~~text
127548810876510090905268715417709648197291550950583873244096715070699558442849
~~~

at r=128, exceeding 4^128. The same norm is less than
(16384/243)^128, so this witness does not refute the needed larger base,
an eventual subsequence estimate or a useful relation at a wider width.
The special triangular hypothesis of the first-discrepancy construction
cannot simply be omitted.

A separate arithmetic gcd repair excludes factors reducing to a nonzero
constant modulo a prime larger than the alphabet width, if they hold for
at least deg h+1 shifts and h(rho)w_0!=0. L9261 proves it. This removes
(59X-112)^e from actual long binary gcd windows, even though that family
attains the sharp elementary value 128^(-e) at rho. Factors with primitive
nonconstant coefficient content, including the plastic control, remain.

## Finite scope of the first tests

The [evidence](evidence/_index.md) retains exact inputs and checks every
stated finite obligation. Four fixed binary tapes are tested through
260 digits, using one reconstructed positive ordinary original per tape
at all its tested widths. The random original has 547 decimal digits.
These large finite sources do not satisfy the illustrative small-original
trap merely because their kernel vectors are short. Each zero extension
used for a real tail bound is shown to leave the integers. The three
ternary controls, in contrast, are infinite ordinary sources and obey all
the determinant identities without any unproved supplier being imposed.

The coherent selector test uses four fixed tapes at m=64,...,72: a
period-80 tape with a terminal defect, two markers, a mechanical word of
slope sqrt(2)-1, and a seeded random tape. At the diagnostic value
kappa=10^102, every width 2m+1 supplies a tested useful vector. All but
one narrow test supply two independent basis vectors below that cutoff.
This is finite evidence, not an assertion that the hypothetical kappa
bounds all originals or that a failed LLL search proves nonexistence.

The finite-height repair of the pair argument has a separate completion
gap. For K=115*10^s, the binary Cramer bound supplies narrow pairs where
B_m(K rho^m+1)<q^m. Exact endpoint checks and concavity give:

| s | chosen a | chosen b | maximal recurrence prefix bound | worst-case binary completion dimension |
| --- | --- | --- | --- | --- |
| 100 | 91 | 17686 | 17776 | 4277 |
| 200 | 212 | 17205 | 17416 | 22790 |
| 300 | 358 | 16710 | 17067 | 64619 |
| 360 | 457 | 16405 | 16861 | 105110 |

If all leading determinants vanish for a<=m<=b, choose the last normal
r<a. The first-discrepancy identity forces a w recurrence through length
b+r, hence an eps recurrence of order at most r+1<=a on that prefix.
The symmetric-square completion used by
[[theory/models_computation/L9253_binary_block_finite_height/_index|L9253]]
needs ell(ell+3)/2 binary values for order ell. For the displayed interval
at s=360, even b+a-1 is shorter than that worst-case requirement.
Pairs at an isolated favorable scale therefore do not prove a 10^360
floor by this argument. No stronger finite floor is claimed.

The rational-power comparison also leaves a precise numerical gap.
Equation (7) of L9262 and w_i/q integral give
||(kappa/q)rho^i||<=1/p, an arc of length 2/p. Theorem 1 of
[[../library/dubickas_2009_powers_small_interval/_index|Dubickas's small-interval theorem]]
has width 1/p under 1<q<p<q^2. The width hypothesis fails here, so that
theorem is not a premise of an exclusion. No stronger nearest-integer
bound from an unavailable primary statement is imported.

## Remaining distance to capture

The exact identities identify the required source certificate and remove
some unnecessary conditions on a pair supplier. They do not provide
its quantitative bound. A possible continuation is to control the
primitive minors or their evaluation at rho on actual normal indices,
allowing exceptionally expensive directions elsewhere. Its finite first
tests pass the required GE_bin rate, but that is no asymptotic warrant.

The parent [[research/cofactor_approximation/_index|capture sketch]]
still needs eta separation or payment of exceptions, every normalized
original's actual encounter with a priced donor, successor transfer at
the unchanged original's price, and all-original occurrence. None follows
from these auxiliary conditional source exclusions. All results here are
author-recorded, and no new mathematical review tier is asserted.

The [[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/source_flatness/_index|source-flatness formulation]] gives exact content transport and the remaining quantitative height gap, with ordinary controls refuting index-only shortcuts.
