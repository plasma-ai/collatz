---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ordinary_completion
title: "Ordinary completion of expanding pole returns"
desc: "Guarded integer recurrence, valuation and complexity obstructions, a negative rational free-extension control, and the unresolved same-source continuation."
tags: []
sources: []
created: 2026-10-28T10:18:00Z
updated: 2026-10-28T14:06:10Z
---

# Ordinary completion of expanding pole returns

***

The [expanding returns](expanding_renewal.md) have a concrete
arithmetic completion problem. Every claim here has author
standing. Neither the two-branch problem nor the general
proper-source supplier is settled.

Put

$$
p=7153,\quad C=194439,\quad c=64813,\quad
z=ps+C,\quad s\in\mathbb Z_{>0}.
$$

The counter retains $z>C$ and $z=C\bmod p$. Its two disjoint
guards and updates are

$$
C_0:\ z=0\pmod{2^{19}},\quad z'=\frac{3^{12}z}{2^{19}};
\qquad
C_1:\ z=c\pmod{2^{20}},\quad
z'=\frac{3^{13}(z-c)}{2^{20}}. \tag{1}
$$

Both preserve the $p$-class and strictly increase every positive
parameter. These are the literal maps of
[[theory/g2_divergence/L9390_expanding_pole_grammar/_index|L9390]],
so the counter is not a tautological encoding of an arbitrary
pair: most positive integers have neither guard.

## The precise integer obligation

After one return, $3^{12}\mid z$. Each $C_0$ step spends
nineteen binary factors and adds twelve ternary factors.
Each $C_1$ step resets the ternary valuation to thirteen and
leaves binary reserve $v_2(z-c)-20$.

An infinite integer path must use $C_1$ infinitely often:
a last fixed positive integer cannot support arbitrarily many
divisions by $2^{19}$. Let $z_i$ be the counters just before
successive $C_1$ steps, with $\ell_i$ intervening $C_0$ steps.
The exact necessary and sufficient local conditions are

$$
v_2(z_i-c)=20+19\ell_i,\qquad
z_{i+1}=\frac{3^{13+12\ell_i}(z_i-c)}{2^{20+19\ell_i}},
\qquad z_{i+1}=c\pmod{2^{20}}. \tag{2}
$$

Keep $z_i>C$, $z_i=C\bmod p$, and positive integrality
throughout. After the first interval write
$z_i=3^{13+12\ell_{i-1}}u_i$ with positive odd $3$-adic units
$u_i$. Then (2) is the coupled unit equation

$$
3^{13+12\ell_{i-1}}u_i
 -2^{20+19\ell_i}u_{i+1}=64813. \tag{3}
$$

The guards and positivity are part of (3)'s use, not optional
side conditions. Conversely such guarded data reconstruct the
literal path on the same initial positive parameter. No uniform
bound on the units or choice freedom in the exponents is known.
The next exponent is determined by the current integer.

The open input is an infinite positive integer solution of (2),
or its exclusion. A positive solution would directly contradict
L528 by the conditional full-future grammar. For a proof of L528
by transport, the more general open input is a
return-or-original-descent rule after a failed guard, in an
unbounded coefficient family. Neither input follows from (3)
alone.

## Failed payment criteria

For a compatible prefix of precision $h$, odd count $a$ and
least initial residue $r$, a next block requires an extension

$$
r_{\rm new}=r+2^h b,\qquad 0\le b<2^{19}\ \text{or}\ 2^{20}.
$$

An infinite positive ordinary seed requires these least residues
eventually to stabilize at that seed. Every sufficiently late
$b$ must be zero.

[[theory/g2_divergence/L9390_expanding_pole_grammar/_index|The fixed nineteen-block payment gives one actual post-seed zero extension]].
It refutes the stronger attempted exclusion that each new block
always has $b>0$.
[[theory/g2_divergence/L9392_cofinal_free_extensions_without_completion/_index|L9392 refutes the weaker sufficiency claim that cofinally many zero extensions imply completion]]:
the periodic code $W^\infty$ has a negative rational parameter
whose binary tail supplies cofinally many aligned zero blocks.
Its positive finite lifts do not stabilize.

Finite solutions of (3), cofinal free extensions, and a
rational 2-adic completion therefore leave the same ordinary
obligation unpaid.

## What cannot supply the next guard

[[theory/g2_divergence/L9393_valuation_potential_obstruction/_index|L9393 rules out every potential of the form $\log_2z+f(v_2z,v_3z)$ on all admissible paid prefixes]].
A single paid code $111$ has a strictly increasing counter step
with both valuations unchanged, before any original descent.
This also defeats acceleration from one $C_1$ clock to the
next. CRT families permit independently large ternary reserve
or binary replenishment with different finite initial payments.

Finite residue memory has a separate obstruction. After a
fixed prefix of length $h$ and odd count $a$, replacing its
initial parameter by $s+2^h3^M k$ changes the returned
parameter by $3^{a+M}k$. This is an odd multiple of $k$,
so it attains every next binary residue while preserving the
entire binary past and any chosen finite initial ternary class.
For the paid nineteen-block code, $h=369,a=236,M=25$ gives
two positive lifts with next parameter residues $384265$
(valid $C_0$) and $1$ (invalid) modulo $2^{20}$.
They have different initial payments.

More globally, the two parameter cylinders are prefix-free.
Depth-$k$ compatible cylinders have total 2-adic measure

$$
(2^{-19}+2^{-20})^k=(3/2^{20})^k.
$$

One code's cylinder has measure $2^{-h}$ by its exact binary
precision; disjointness and multiplication of the two branch
length weights give the displayed sum. The survivor set
contains no 2-adic open cylinder. Consequently no nonempty
full arithmetic progression, even with finite ternary memory
and a lower height cutoff, can consist entirely of survivors:
a forbidden finite binary extension can be combined with its
odd-modulus conditions by CRT and lifted above the cutoff.

This is not an exclusion of any particular positive integer.
The positive integers themselves have zero 2-adic measure.
A constraint using the actual integer at all scales remains
outside both obstructions.

## What an ordinary code must do

[[theory/g2_divergence/L9391_integer_return_code_complexity/_index|L9391 gives the necessary factor-complexity bound]]

$$
\liminf_{L\to\infty}\frac{p_{\rm code}(L)}L
 \ge \frac{19}{13\log_2 3-20}
 \simeq31.4302842461.
$$

Equal code windows force positive parameter differences
divisible by their long binary cylinders, while counter growth
has a fixed exponential ceiling. The result excludes periodic,
Thue--Morse, Fibonacci and binary constant-length substitution
completions. High-complexity integer itineraries remain open.
Finite-state coefficients give no upper bound on itinerary
complexity.

The exact 128-block tests of constant, alternating,
Thue--Morse, Fibonacci and binary-integer-concatenation codes
require least positive parameters of respectively 2430, 2496,
2496, 2479 and 2508 bits. These are finite costs; the last code
is a control, not an infinite candidate.

## Remaining transport sketch

| Link | Standing and missing input |
| --- | --- |
| Choose a least divergent H2 original if L528 fails | Conditional and valid. |
| Pay one proper entry for every such original | L9396 supplies both residue strips and an adjacent merger-or-reset; useful infinite continuation remains open. |
| Replenish on the same ordinary pair | Open at guarded integer completion or a return-or-original-descent construction after failed guards. |
| Use genuinely unbounded coefficients | Open; common waits with fixed excursions do not supply this. |
| Bound every sufficiently late insertion uniformly | Open for a general unbounded family; four is held only inside the displayed grammar. L9395 also permits insertions near the beginning of long runs. |
| Consume cofinal amplitude and insertion bounds | Held by L9387 and the endpoint consumer L9395. |
| Contradict the minimum with the same proper output | Conditional on all preceding supplier gaps. |

The universal minimum-based supplier is equivalent to L528
by implication and vacuity; the strength of (2) alone is unknown.
No strictly weaker keystone is claimed.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/paid_carry|The paid carry continuation]]
retains the exact entry, variable-word repayment and complementary
fixed-payment renewal, together with their recurrence and full-depth gaps.

A concrete next attack is to follow the actual positive integer
unit after a failed guard, retaining the original floor and
one fixed output, and prove return or original descent with a
uniform insertion bound over those excursions. The tested
nineteen-return source first descends at original clock 408,
before its next nontrivial pole. Thus it does not refute that
disjunction. Its full insertion maximum twelve shows why the
new excursion cannot inherit the grammar's bound four.
A broader source-conditioned rule has not yet been proved.

This continuation uses the tested source-adapted arithmetic,
not another finite palette census or a probabilistic
substitution for a fixed source. Its first unresolved input is
a bound or exact structural rule for the actual units in (3)
and after departures from (1). No credible general unit bound
is asserted. The [Bernoulli obstruction](bernoulli_limits.md)
applies only to its named random-input law.
