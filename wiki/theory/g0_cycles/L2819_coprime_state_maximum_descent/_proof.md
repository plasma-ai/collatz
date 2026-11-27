---
name: theory/g0_cycles/L2819_coprime_state_maximum_descent/_proof
desc: "Complete conductor equality, a source peak above every output phase, and balanced coprime odd-period families."
tags: []
sources: []
created: 2026-10-28T20:12:26Z
updated: 2026-10-28T20:12:26Z
---

# theory/g0_cycles/L2819_coprime_state_maximum_descent/_proof

Use the P,N words, affine states and constants in
[[theory/g0_cycles/L2818_chain_free_state_descent/_index|L2818]]. An even
number of exchanges returns each track to its initial state. The
composite affine identities now give

\[
 2C(U)=C(F)+5D,\qquad4C(V)=C(F)+3D.
\]

All three determinants are D. Since D is odd, their complete native
conductors coincide. The rotation argument in
[[theory/g0_cycles/L2817_weighted_trace_admission/_index|L2817]] gives
positive odd integer orbits at every positive odd forcing divisible by
that conductor, and only then. Their anchors satisfy

\[
 x=(z+5d)/2,\quad y=(z+3d)/4,\qquad
 z=2x-5d=4y-3d.
\]

These formulas and the phase-dependent state rows are the decorated
forward and inverse maps. The target word includes both 1 and 2, so is
nonconstant. No integrality follows from a single local affine expression
without the full closed-word admission.

Let z_P=d*22567/1631>13d, the fixed point of the contracting output
block P. Every output block-boundary value exceeds z_P. Indeed, a
minimum cannot be the output of the expanding positive block N. If a
minimum m is the output of P from z>=m, then m=F_P(z)>=F_P(m), so
m>=z_P. Equality forces z=m and propagates backwards through P blocks;
it cannot pass an N block. Since both kinds occur, equality is impossible.

Let Z be the largest output block-boundary value. Block P strictly
decreases all values above z_P, so Z must be the output of an N block,
say from input z. Then

\[
 Z=(177147z+956893d)/131072.
\]

Along v_N, the phase after six initial exponents 1, starting at
(z+3d)/4, is

\[
 L=(729z+4847d)/256=(512Z+863d)/243.
\]

Along u_N, after seven initial exponents 1 starting at (z+5d)/2, the
phase is 3L+2d. Each track traverses one of these blocks, whatever the
exchange orientation at that occurrence. Hence both source maxima are
at least L.

For completeness, among all affine prefixes F_{p,d}(z)=az+cd of f_P,
the largest slope and constant are 9/8 and 22567/8192. For f_N they
are 177147/131072 and 956893/131072. These follow by the exact
recursion (a,c) -> (3a/2^e,(3c+1)/2^e) on the two displayed words,
including the empty prefix. Each slope is below 3/2 and each constant
below 8. Every target phase is therefore below (3/2)Z+8d. On the
other hand,

\[
 L>2Z+3d>(3/2)Z+8d,
\]

where the last inequality follows from Z>13d. Thus each source maximum
strictly exceeds the target maximum. If gcd(t,R)=1, a word repetition
factor would divide both t and R, so all three words and actual orbits
have period t. This proves a strict decrease of the fixed original rank.

Here is an infinite coprime family. Retain sigma_P,sigma_N,eta,k_0,gamma
from L2818. For r=2^k>=8 choose the least positive odd b for which
Lambda=sigma_N^r eta^b<1. If r+b is divisible by 7, replace b by b+2.
Put a=r-b. This adjustment stays in 1,...,r-1: the exact inequality
sigma_N^3 sigma_P^5<1 shows the first admissible odd b is at most
r-3. Both a and b are positive odd, and gcd(a,b)=1. The counts are

\[
 t=11r-3b=11a+8b,\qquad R=17r-4b=17a+13b.
\]

The relations 13t-8R=7a and 11R-17t=7b show gcd(t,R) divides 7.
Both t and R are divisible by 7 exactly when r+b is divisible by 7.
The possible adjustment removes that residue, so gcd(t,R)=1; also t
is odd.

Minimality among odd b, with at most one extra increment by 2, gives
eta^4<Lambda<1. Order the blocks by the greedy prefix rule in L2818.
Every prefix multiplier lies in [eta^4,sigma_N], and every cyclic
segment product exceeds eta^8/sigma_N. The same positive affine-sum
argument gives, at unit rational forcing,

\[
 \min(U),\min(V)>
 \frac{r\gamma k_0\eta^8}{4\sigma_N(1-\eta^4)}.
\]

This tends to infinity. The construction has odd primitive periods and
coprime counts, so it does not rely on any equal-half-count presentation.
Its ordinary admission is still the additional condition D divides C(F).
No example or theorem supplies that condition for an arbitrary source.
