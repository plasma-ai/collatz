---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/other_repairs
desc: "Conditional factor-complexity growth and exact first tests separate actual real approximation from local error strings and finite polynomial filters."
tags: []
sources: []
created: 2026-10-29T07:08:08Z
updated: 2026-10-29T07:08:08Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/other_repairs

***

These author-recorded arguments preserve useful conditional links and
failed shortcuts. None is an infinite-source exclusion. No external
Diophantine or dynamical theorem is used as a premise.

## Factor complexity as a conditional whole-orbit supplier

For an injective positive shortcut orbit x_n, equal length-t parity
factors at positions u<v imply x_u congruent to x_v modulo 2^t.
Let R_N=max_(j<=N) x_j and let p_tau(t) count length-t factors of the
whole parity tape. Among p_tau(t)+1 starts two factors agree, so their
distinct positive entrances differ by at least 2^t. Therefore

    R_(p_tau(t))>=2^t+1.

If p_tau(t)<=Kt+O(1), some n_t<=Kt+O(1) has x_(n_t)>=2^t+1.
These n_t tend to infinity, and hence limsup log2(x_n)/n>=1/K.
This would supply a positive SLOW rate if that complexity bound were
proved for every divergent integer orbit. In native 9/8 coordinates,
strict growth and the source bound instead give

    p_tau(t)>(3t-log2(g+1))/log2(9/8).

Critical odd density alone cannot supply the needed low complexity.
For independent formal bits with bias p=1/log2(3), the density is p
almost surely. Put m=max(p,1-p)<1. Revealing bits in chronological
order shows that equality of length-t factors at u<v has probability
at most m^t, even when they overlap. For any beta>0 the sum of
v*m^(beta*v) over v converges. Almost surely only finitely many starts
v have a repeated factor of length at least beta*v with an earlier
start. Apply this to positive rational beta to rule out every positive
linear repetition rate on those formal tapes. This refutes the proposed
symbolic density-to-repetition implication, not an arithmetic assertion
about a tape belonging to one ordinary integer.

The missing input is an arithmetic complexity ceiling. Computability of
an individual tape and its parity density do not furnish that ceiling
in this argument. A longer formal-word census does not change this gap.

## Real progressions versus formal errors

[[theory/models_computation/L11856_native_nearest_integer_bridge/_index|The exact nearest-integer equivalence]]
uses one actual progression eta(p/q)^n and its integer nearest parts.
The elementary distance baseline follows directly: if every error has
absolute value less than 1/(p+q), the integer
D_n=qK_(n+1)-pK_n=p delta_n-q delta_(n+1) is zero. Coprimality gives
q^t dividing K_0 for all t, so all K_n vanish and eta=0. At 9/8 this
baseline is 1/17, short of the required 1/9 band.

Formal errors +1/17,-1/17 repeated lie inside the required band, but
they are not an actual positive progression with integer nearest parts.
They would require

    64^t(17K_(2t)+1)=81^t(17K_0+1)

for every t. Since 64 and 81 are coprime, this forces 17K_0+1=0,
impossible for an integer K_0. Thus local feasibility of errors does
not refute a method using actual nearest integers.

Conversely finite actual progressions survive well inside the band.
The 512-digit Thue-Morse word, digit epsilon_i equal to the parity of
the binary digit sum of i, has a single positive cylinder source g.
Choose terminal tail z_512=1/2 and recurse
z_n=(epsilon_n+8z_(n+1))/9. Then eta=(g+z_0)/8 and the same source's
K_n=(g_n+epsilon_n)/8 give exact errors
(z_(n+1)-epsilon_n)/9. The evidence checks their maximum absolute value
is less than 0.062470. This finite test cannot exclude an infinite
source, and adding a native guard already implied by these identities
supplies no new inequality. A global rational-power approximation bound
at the actual band and selector remains unproved here.

## Polynomial filtering and the ordinary-integer diagonal

For a hypothetical infinite positive native path put
E(z)=sum epsilon_n z^n and A(z)=sum 8^n g_n z^n. Direct summation gives

    (1-9z)A(z)=g+zE(8z).

The real radius of A is 1/9. Its 2-adic radius is 8: the integer
g_n is odd infinitely often, since an eventually all-zero tape would
require a fixed positive source divisible by arbitrarily high powers
of eight. At each other finite prime the radius is one; infinitely
many one digits ensure that infinitely many g_n are units at that prime.
The real/2-adic radius product is therefore 8/9. Removing the pole
leaves the digit series E(8z), whose product is exactly one, since its
nonzero coefficients occur infinitely often.

A finite integer-polynomial filter cannot create an unpaid strict gain.
If Q(z)E(z) has 2-adic radius greater than one, its integer coefficients
are eventually divisible by arbitrarily high powers of two. Those
coefficients are uniformly bounded in the ordinary absolute value,
so they vanish eventually. Hence QE is a polynomial and E is rational.
A bounded integer sequence satisfying an eventual linear recurrence
has finitely many possible states, so its tail is periodic. The proposed
filter gain would already prove that decisive periodicity conclusion;
no such filter is constructed here.

The direct circle-invariance analogy also lacks its required input. The
real image of the binary tail is the whole interval [0,1], because the
two contractions z->8z/9 and z->(1+8z)/9 cover it. No identification
of the ordinary-integer diagonal with a suitable closed invariant
circle set has been supplied. Even a zero-dimensional intersection
would not by itself exclude an individual integer. This leaves a
possible arithmetic theory of the diagonal open; it provides no current
application of a circle intersection theorem.
