---
name: research/g2_native_remainder/native_returns/rigidity
title: Limits of count and carry rigidity
desc: Finite normalized identities, ordinary spacing, recurring nonzero carry, seed branching, and the distinction between compact coefficients and bounded prime exponents.
tags: []
sources: []
created: 2026-10-28T15:40:00Z
updated: 2026-10-28T15:40:00Z
---

# Limits of count and carry rigidity

The exact natural coupling of $z_t=S^t(r)$ with
$Y_s=S^s(r/2)$, for even $r\ge4$, is

$$
K_t=O_t-V_{t-1},\qquad B_t=3^{K_t}Y_{t-1}-z_t,
$$

with initial state $(K_1,B_1)=(1,0)$. Source and output bits $b,e$ give

$$
K'=K+b-e,\qquad 2B'=3^bB+3^{K'}(1-e)-(1-b).
$$

The bits agree exactly when the reduced numerator of $B\in\mathbb Z[1/3]$
is even. Terminal shadows with endpoint $-1/5$ are exactly
$w_t=3^{-K_t}(B_t-1/5)$. This is a legal-state identity, not a height
bound. The
[[theory/g2_divergence/native_remainder/L9148_native_terminal_consumer/_index|terminal consumer]]
uses eventual height compactness to control both count and carry.
Universal eventual compactness is
[[theory/g2_divergence/native_remainder/L9149_terminal_compactness_strength/_index|equivalent to full Collatz]],
so it is not a weaker supplied premise.

## Finite normalized products do not supply limiting constants

Put $\mu_t=3^{O_t}/2^t$ and $L_t=z_t/\mu_t$. Exactly,

$$
L_t=r+\sum_{\substack{j<t\\b_j=0}}\frac1{\mu_j}
   =r\prod_{\substack{j<t\\b_j=0}}\left(1+\frac1{z_j}\right).
$$

For an output $u_s$ and an alignment $s=\phi(t)$, if
$K_t=K_0+O_t-V_{\phi(t)}$, direct subtraction gives

$$
B_t=\mu_t\left(3^{K_0}2^{t-\phi(t)}L^u_{\phi(t)}-L^z_t\right).
$$

Bounded $B$ and divergent $z$ imply a relative match between these
finite quantities. They do not by themselves give finite limiting
constants. The missing condition is summability of
$\sum_{b_j=0}\log(1+1/z_j)$.

There is an ordinary spacing bound. If the $q$ earlier zero values
are distinct odd integers at least an odd $p\ge3$, ordering them and
using $((v+1)/v)^2\le(v+1)/(v-1)$ yields

$$
\left(\frac{L_t}{r}\right)^2
\le\prod_{j=0}^{q-1}\frac{p+2j+1}{p+2j-1}
=\frac{p+2q-1}{p-1}.
$$

For a least H2 source, every zero value has $(z+1)/2\ge r$, so
$p=2r-1$ gives $L_t\le r\sqrt{1+q/(r-1)}$.
This is the spacing mechanism of L9133 applied to a visit count.
It still allows $L_t\to\infty$ and does not pay cancellation with
the smaller orbit. Exact checks cover 9801 nonrepeated ordinary prefixes.

A formal control keeps block products $P$ in $[3/4,9/8)$ by appending
10 when $P\ge1$ and 110 when $P<1$. Every one-run has length at
most two. The forced positive real recurrence adds an amount bounded
away from zero to $L$ per block, so $L$ and the forced real height
diverge while products stay compact. No actual parity realization of
that real seed is asserted. Indeed L9133 excludes an infinite ordinary
positive realization with these compact products.

For uniformly expanding binary words, convergence of $L$ is available;
the equality needed for bounded carry is still a separate unproved input.

## Recurrence is an affine compatibility identity

If a state $(K,B)$ returns after two aligned blocks, their one counts
are equal. Writing the block maps as $z'=Az+c$ and $u'=Au+c'$ gives
only

$$
(A-1)B=c-3^Kc'.
$$

[[theory/g2_divergence/native_remainder/L9155_recurrent_carry_lifts/_index|L9155]]
constructs arbitrarily long positive ordinary pairs repeating
$(0,11)$ through a six-state nonzero cycle. Their initial sources vary
with the horizon; the unique infinite periodic pair is negative rational.
This defeats a finite algebraic inference from recurrence and positivity,
not rigidity on one infinite divergent ordinary pair.

Branching also occurs from the natural half-original seed $(1,0)$.
The source word $W=010000000111$ returns that state to itself, with
output 000111010000. Both $1^{13}W$ and $1^{14}W$ return the seed,
avoid $(0,0)$, keep $|K|\le3$, $|B|\le7$, and have every source
prefix product at least one. Their total multipliers are respectively

$$
\frac{129140163}{33554432},\qquad
\frac{387420489}{67108864}.
$$

Arbitrary concatenations give bounded-run forced real paths with
growth, and allow nonperiodic words; no infinite ordinary realization
is supplied. The evidence constructs a 103-letter positive ordinary
prefix from choices 13,14,13,14 after the initial source one, follows
its literal half-original, and checks the original floor and every guard.

A restricted rigidity statement does hold. If the natural $K$ is
eventually constant, then the aligned bits agree forever. Two ordinary
integers with the same infinite parity word agree modulo every power
of two, hence are equal. Under bounded $B$ and divergence this gives
$B=(3^K-1)z$, forcing $K=0$ and $B=0$ eventually. The unresolved case
has infinitely many oppositely directed count changes.

Even a proof of full divergent-pair rigidity would not refute a
contradiction argument supplying compactness on a hypothetical minimum
H2 source. A smaller merger would itself be the desired contradiction.

## Compact coefficients and bounded prime exponents differ

A restricted clock-rigidity argument assumes an encoding
$u_{\phi(t)}=3^{k_t}2^{l_t}z_t+\eta_t$ with separately bounded
integer exponents $k_t,l_t$, bounded intercepts $\eta_t$, bounded
positive return lengths $\ell_t=\phi(t+1)-\phi(t)$, and divergent
ordinary source values. The output subsequence diverges, so its positive
ordinary orbit does too. The bounded-length additive errors are
negligible relative to these values. If the source bit is $b$ and the
output word has $o$ ones, matching the two endpoint expressions makes
$3^{\Delta k+b-o}2^{\Delta l+\ell_t-1}$ tend to one. This ratio ranges
over a finite set, so both exponents vanish eventually.

This finite-set argument cannot replace separate exponent bounds by a
compact positive coefficient. For every $q\ge1$, let $p$ be the least
integer with $3^p\ge2^q$. Then
$1\le3^p/2^q<3$ while $p,q\to\infty$. Exact witnesses include
$(p,q)=(7,10),(64,100),(631,1000)$. This refutes the inference about
exponents, not a claim of infinite native orbit realization.

The
[[research/g2_native_remainder/native_returns/supplier|literal product-crossing clock]]
gives an actual finite test of those drifting exponents. Its full
intercept is retained, and its infinite supply remains open.

## Controls and unresolved arithmetic

The shifted $3x-1$ cycle $4,6,9$ has product $9/8$ per cycle:
positive forcing is essential to deducing actual growth. The integral
$5x+1$ shift $z=3x+1$ has source cycle
$40,100,250,625,313,157,79$, while smaller shifted source 19 enters
$10,25,13,7,4$. Their natural one-count difference increases by one
per 35 steps. A numerical near-match of normalized constants does
not prove an infinite match or rigidity in that control.

The formal plus-three word $(110)^\infty$ has shifted source $-4$
and half-output $-2$; at times $3j$, $j\ge2$, its state has
$K=3-j$, $B=4$. L9153 retains its positive finite lifts $8^j-4$.
Escaping formal state alone therefore does not test a supplier using
one fixed positive ordinary H2 source.

Both the full minimum-H2 future condition and ordinary original payment
remain available unproved inputs. Finite real growth, a recurrence
equation, a formal bounded-depth tape, or a larger state census supplies
neither. The bounded-height, noncompact count, and delayed-merger
routes retain their distinct unresolved arithmetic links.
