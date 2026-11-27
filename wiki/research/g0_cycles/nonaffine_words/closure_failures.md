---
name: research/g0_cycles/nonaffine_words/closure_failures
desc: "Exact failed closure certificates and the scope of the surviving one-arc bound."
tags: []
sources: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:44:24Z
---

# research/g0_cycles/nonaffine_words/closure_failures

These are failures of particular links in the
[[research/g0_cycles/nonaffine_words/_index|ordinary descent sketch]], not
an exclusion of non-affine rewriting. All arguments are author-recorded.
Use c_w and D_w=2^A-m^K for positive exponent words at odd multiplier m.

## Arcs and the impossible endpoint pin

For a literal integer arc u from x to y with counts (r,s),
2^s y=m^r x+d c_u. Hence D_u|d c_u iff D_u|y-x, including prime powers.
If g divides D_u and d c_u, it divides y-x. The arc's fixed point obeys

\[
 x(u)-y=\frac{m^r(y-x)}{D_u}.
\]

For a proper nonclosed arc, a pin |x(u)-y|<g/D_u with D_u>0 would require
g>m^r|y-x|, while |y-x|>=g. This pin is impossible. Reopening needs a
different center or additional arithmetic information, not a tighter
estimate of this same quantity.

The surviving conductor comparison is narrower. If a modulus divides
both 2^s-m^r and 2^A-m^K and mu=|sK-rA|>0, raising the two congruences
to the cross powers shows it divides both 2^mu-1 and m^mu-1. All powers
are units modulo the common divisor, so this includes prime powers.
It bounds common conductors, not every arithmetic cancellation mechanism.

For a positive ordinary source an exact arc estimate retains the total
logarithmic defect. With E_arc=sum_arc log_2(1+1/(3x)) and
E_total=A-K log_2(3),

\[
 s-rA/K=\log_2(x/y)+E_{arc}-(r/K)E_{total}.
\]

In particular |sK-rA|<=K log_2(M/minimum)+K E_total. Replacing the
last term by K requires an extra bound E_total<=1; a finite sample of
small conductor determinants does not supply it.

## Saturation loses a prime-power obligation

Set d=284333, u=(1,1,1,5), v=(1,1,3,1,3,1), and w=uv. Then

\[
 D_w=203095,\ c_w=432665,\ d c_w/D_w=605731,\
 \ell=D_w/\gcd(D_w,d)=5.
\]

The source is a whole positive literal integer cycle. But
D_u=175, c_u=65 and d c_u/D_u=528047/5; also D_v=295 and c_v=1505.
Removing all prime support shared with ell from D_u makes a false
certificate equal to 1: an uncancelled factor of 5 remains. The correct
target test is |D_u|/gcd(|D_u|,d)|c_u. Knowing ell|c_u is sufficient
only if this entire required divisor divides ell. A support-only test
cannot replace valuations. This concrete witness repairs the certificate,
not the missing ordinary source selection.

## One-arc cancellation and its limit

[[theory/g0_cycles/L2786_one_arc_transfer_conductor_bound/_index|L2786 gives the exact numerator-aware transfer criterion]]
and proves ell^2<2^(A-K+t)3^K. It includes cancellations missed by an
order test modulo the whole ell, but requires one transferred interval.
Several interval residues can sum to zero without either being zero;
general height transport is outside that proof.

A conditional ordinary corollary uses exactly the author-recorded bound
Lambda=A ln 2-K ln 3>2^(-18433)K^(-14/3) supplied by
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921's sector estimate]].
Its sector specialization sets n=2K-A and c=2A-3K. A positive ordinary
cycle with minimum at least 33 has 3/2<A/K<8/5, so 0<c<n/2 and
0<n<K. Also c ln(4/3)-n ln(9/8)=A ln 2-K ln 3. L2921's lower bound
in n therefore implies the displayed weaker bound in K. This corollary
is conditional on that recorded estimate; it does not independently
verify its logarithm and continued-fraction premises here.

Write ell=3^K epsilon with
epsilon=2^A/3^K-1. Then log_2(1+epsilon)<K/66 and L2786 gives

\[
 t>(65/66)K-36866-(28/3)\log_2 K.
\]

On the actual orbit, every odd step grows by at most 50/33. The transfer
donor's exponent satisfies
2^(t+1)<=2^e=(3x+1)/y<4M/minimum, while a maximum reached from the
minimum in fewer than K steps satisfies
M/minimum< (50/33)^K<2^((3/5)K).
Thus t<1+(3/5)K, and the looser bound t<2+(3/5)K suffices.
For K>=2^17, log_2 K<=K/4096, and

\[
 (127/330-7/3072)2^{17}-36868=2190572/165>0.
\]

So this one-arc class is unavailable for K>=131072 at the stated standing
of the logarithm premise. No unconditional exclusion of all smaller
ordinary cycles is inferred. In particular,
[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4's period floor has additional computational hypotheses]],
which this argument does not discharge. Nor may a bound on the total
logarithmic defect be silently replaced by 1 in an arc estimate.

## Balanced heights and norms

For coprime positive (K,A), let aK-kA=1 and
gamma=2^a*3^(-k) modulo D=2^A-3^K. Then gamma^K=2 and gamma^A=3.
The carry is a unit multiple of sum_j gamma^(K S_j-jA).
For a balanced word the heights, up to translation, are 0,...,K-1;
(gamma-1)sum_(j=0)^(K-1)gamma^j=1. Thus this balanced carry is a unit
modulo D. It cannot supply cancellation of a nontrivial conductor. The
same proof replaces 3 by any odd multiplier. For the retained mechanical
projections the exact reduced denominators
are 7 for word (2,3) at multiplier 5, 3 for (2,2,3) at multiplier 5,
and 139 for (1,2,1,2,1,2,2) at multiplier 3 and forcing -1.

A height range does not determine conductor cancellation. Words
(1,1,1,3,5) and (1,1,1,4,4) both have scaled height range 18 at
(K,A)=(5,11), D=1805. Their carry gcds are 1 and 19; their height norms
are 192861 and 136857.

A full norm test is also insufficient. At (8,13), word
(1,1,1,1,2,2,1,4) has D=1631=7*233, c=7553=7*1079 and fixed point
1079/233. Its height polynomial modulo T^8-2 is

\[
 2T^7+T^6+T^5+4T^4+T^3+2T^2+T+1,
\]

with resultant 380023=1631*233. The whole D divides the norm without
dividing c. The selected evaluation at gamma matters; cancellation at
another root does not imply ordinary integrality. An argument retaining
that distinguished prime-ideal information is outside this counterexample.

## Proportional blocks and formal maps

The positive free conductor D=1 has only (K,A)=(1,2). Indeed,
2^A=3^K+1 is impossible modulo 8 for A>=3, and the smaller A give
that single pair. For D=-1, the small case is (1,1); when A>=3,
3^K=2^A+1 forces even K, and
(3^(K/2)-1)(3^(K/2)+1)=2^A forces the adjacent even factors 2 and 4,
giving (K,A)=(2,3). Thus the positive unit-forcing free output is 1;
the nontrivial minus control is outside that positive-unit conclusion.

If (K,A)=g(r,s), put a=2^s and b=3^r. Euclidean reduction gives
gcd(a^t-b^t,a^g-b^g)=|a^gcd(t,g)-b^gcd(t,g)|. Automatic target-conductor
divisibility requires t|g. At source (15,24), target (10,16) has conductor
6487, while the source conductor is 2428309 and their gcd is only 13.

Even t=1 does not select a closing block. At forcing 59, the primitive
source word (1,1,3,1,3,1) has phases (301,481,751,289,463,181).
Its two (3,5) blocks have carries 19 and 31, whose sum vanishes modulo
5 while neither does. All six positive (3,5) words have nonzero carry
modulo 5, so no such target exists at this forcing. Ordinary-only block
selection remains open; repeating the source does not reduce its period 6.

Finally, formal non-affine intertwining is not impossible. For
f(X)=(3X+1)/4 and P(X)=(X-1)^2+1, P(f(X))=f^2(P(X)). Its target
word is a repetition of the same primitive fixed point. More generally,
an identity P F_w=F_v P with polynomial degree n>=1 forces, by leading
coefficients, 3^r/2^s=(3^K/2^A)^n, hence (r,s)=n(K,A). It cannot
decrease the raw odd count. Equality only at a source fixed point is
outside that hypothesis. On the 3x-1 control through 5, the inverse
binary substitution 110 -> 10 gives the fixed point -1; positivity is lost.

The [[research/g0_cycles/nonaffine_words/evidence/_index|exact evidence]]
checks these compact witnesses independently of any large exploratory census.
