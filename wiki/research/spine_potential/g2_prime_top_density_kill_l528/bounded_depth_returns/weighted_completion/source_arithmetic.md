---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/source_arithmetic
title: Exact source addresses and labelled return pullbacks
desc: "Exact carries retain every parity letter; variable-return CRT retains its full source price, while unlabelled monotonicity and a strict drift premise fail at their stated scope."
tags: []
sources: []
created: 2026-10-27T16:47:25Z
updated: 2026-10-31T22:10:48Z
---

# Exact source addresses and labelled return pullbacks

***

These are elementary author arguments and finite countertests supporting
the whole-target sketch in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|selected cosets]].
They do not supply its missing primitive-height estimate or a reduction
of arbitrary H2 to binary macros.

## Exact normalization retains the parity address

For multiplier q=3 or 5 use z=(q-2)x+1. A finite original parity
word w has 2^t z_t=q^O z_0+E and c(w)=E/q^O. Writing the first
letter on the left gives

```text
c(0w)=1+2c(w),   c(1w)=(2/q)c(w).
```

All denominators are odd. If c is odd in Z_2, the first letter is
zero and the remaining carry is (c-1)/2. If c is even, the first
letter is one and the remaining carry is qc/2. Iterating this decoder
t times recovers the full word and ends at zero. Thus the exact
carry is injective on words of fixed length. On one integer orbit,

```text
c_t=-z_0 mod 2^t in Z_2.
```

This is ordinary prefix reconstruction. It refutes an information-loss
inference about the exact carry, without supplying a new integer
exclusion. Replacing c_t by a real limit is a different operation.
The evidence decodes all 4096 length-12 words for each q and replays
the complete literal fixtures. Changing positive finite lifts still
does not produce one positive integer for an infinite word.

For q=3, exact phase coordinates give the complete pair identities

```text
A/2^T=3^h sum gamma_t X_t,
B/2^T=3^h sum gamma_t c_t X_t-sum gamma_t f_t,
X_t=3^(theta_t)/(1+c_t),
f_t=frac(3^h R_t 3^(theta_t)).
```

For N_0!=0 and g=gcd(A,B), with odd denoting the positive odd part,

```text
sigma=v_2(N_0)+log_2 odd(g)-log_2((|A|+|B|)/2^T),
sigma<=log_2 z_0-log_2(odd(N_0)/odd(g))<=log_2 z_0.
```

The last inequality uses g dividing 2^T N_0. The zero-evaluation
line is excluded from this formula and from the consumer. These
identities are useful accounting, not a prohibition on an H2-conditioned
contradiction using an additional consequence of the exact address.
[[theory/g2_divergence/L4397_fixed_pd_critical_tuning/_index|The full scalar source optimization reaches this ceiling with vanishing error]].
L4397 is stale through [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]].

## Drift and changed-multiplier controls

c_t is nondecreasing and may be unbounded. R_t=(z_0+c_t)/(1+c_t)
still converges; R=1 is precisely the unbounded-carry case. Divergence
gives w_t to infinity, hence the increments of Q_t=log_3(1+c_t)
tend to zero and Q_t=o(t). It gives liminf O(t)/t>=log_3 2, but
the identity

```text
O(t)-t log_3 2=log_3 z_t-log_3(z_0+c_t)
```

does not by itself give a difference tending to positive infinity.
For t<t', the exact phase-tail error is

```text
log((1+c_(t'))/(1+c_t))
 =sum_(j=t)^(t'-1) log(1+(1-epsilon_j)/w_j).
```

A fixed bounded span gives O(1/w_t), with a span-dependent constant.
No such bound for arbitrary separated return representatives follows
without further input.

For a formal control take O(t)=floor(t log_3 2) and its successive
binary differences. Then 3^O(t)/2^t lies in (1/3,1], and every zero
branch adds a carry term in [1,3). A fixed positive real source has
linear real growth, bounded formal pd depth at most two, and bounded
O(t)-t log_3 2. This refutes the stronger drift inference from the
affine and formal depth properties alone. It is not an integer orbit.
The exact 1000-step check uses integer power comparisons; finite
positive integer lifts at lengths 12,24,48,96 have different sources.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_confinement|Original-word repetition excludes this particular mechanical word as one divergent positive integer history]].

The base-three two-row jump argument does not transfer verbatim to
base five: H=100, y=404, s=2 has clock counts b_0=b_1=b_2=0,
K=(0,1,1) and jump (1,5,5). For an odd prime q, a conditional repair
uses L=ceil(log_2 q), so L log_q 2>1. If the available y interval
has width greater than 12q(L+1), partition it by the clock boundaries
of rows max(0,s-L+1),...,s. Some component J has length greater
than 12q. Choose an odd, q-free row-s integer boundary in J.
Rows r<=s-L cannot jump by their q-adic valuation, and rows r>s
cannot jump by their dyadic valuation. The jumping earlier rows form
the terminal constant-b plateau. If it contains s-1, subtract a
row-(s-1) jump in the same J; the earlier plateau cancels exactly.
There are at least three candidate boundaries, whereas at most one
can collide with any clock boundary by the same rational-valuation
argument as L4394. Multiplication by q/c_s, where c_s is one or q,
gives q e_s with coefficient sum zero and l1 norm at most 4q.
For q=5, width greater than 240 and norm at most 20 suffice.
This is a conditional availability construction on a phase interval,
not an exclusion of an infinite quinary orbit.

The joint eight-bin phase/residue diagnostics on completed seed 8^150-5
and a 1200-step quinary prefix both occupy 48 cells. Only the ternary
fixture has certified global pd labels. They establish no independence
or asymptotic law. In both maps a point with z=3 mod4 has depth zero
and is followed by an even branch of depth at least one, raising the
D3 score; it cannot be pd. Thus missing residues 3 and 7 mod8 have
a direct local explanation. Exact finer source arithmetic remains open.

## A paid CRT bridge for arbitrary return words

For a word W put 2^c_W z_after=3^a_W z_before+E_W. Concatenation
obeys E_(UV)=3^a_V E_U+2^c_U E_V. Fix a past V and future U
about an integer center z. The exact conditions are

```text
z=E_V (2^c_V)^(-1) mod 3^a_V,
z=-E_U (3^a_U)^(-1) mod 2^c_U,
Z=(2^c_V z-E_V)/3^a_V>=2.
```

The first congruence is vacuous if a_V=0. The moduli are coprime;
these conditions reconstruct the original integral VU prefix, with

```text
Z=-E_(VU)(3^(a_V+a_U))^(-1) mod 2^(c_V+c_U),
z/(3^a_V/2^c_V)=Z+E_V/3^a_V.
```

To justify parity as well as the terminal identity, induct backwards
on the full prefix congruence. Its first residue modulo two selects
the stated branch; dividing removes it and leaves the suffix
congruence. Positivity follows from Z>=2 and the positive shortcut
branches. The reverse implication follows from any such literal
prefix. Original global pd labels remain a separate hypothesis.

For fixed V this is an increasing affine source map. Across different
V, both slope and deposit change. A common unlabelled increasing
induced map is false even at original pd endpoints on seed x_0=27:

| Return word | P | Q | E | Actual comparison |
|---|---:|---:|---:|---|
| 1 | 3 | 2 | 0 | at t=5, z=72 maps to 108 |
| 110 | 9 | 8 | 4 | at t=11, z=92 maps to 104 |
| 110110 | 81 | 64 | 68 | third expanding return in the same alphabet |

Here 72<92 but 108>104. All four comparison endpoints are global
pd starts on the complete trajectory. Eighteen adjacent return pairs
over this alphabet pass the full CRT and source reconstruction checks.

A general-H2 minimum must therefore minimize the displayed pullback
for each labelled path, including its depth context, then compare
paths. Bounded-depth return gaps give a finite alphabet, but neither
a common multiplier nor strict positive mean drift is proved here.
The unbounded-depth H2 branch supplies long consecutive pd blocks and
also remains to be covered. This exact bridge repairs the source
accounting and leaves the required path-uniform bound open.
