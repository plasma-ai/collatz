---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/history_guards
title: "Literal guards for repetition and history surgery"
desc: |
  A three-adic predecessor condition, increasing deletion seeds, and exact
  terminal-window witnesses delimit shortcuts without exhausting signed counts.
tags: []
sources: []
created: 2026-10-27T12:10:00Z
updated: 2026-10-27T12:10:00Z
---

# Literal guards for repetition and history surgery

***

These exact checks constrain possible shortcuts for the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/_index|full-history matching estimate]].
They do not prove an exhaustive barrier to signed or aligned instruments.
All observations here are author-recorded; the numerical witnesses are
reconstructed by the [evidence entry point](evidence/_index.md).

## Repetition requires the correct integrality hypothesis

For a nonempty P5 word V, write its affine map as
f_V(z)=(3^O z+E)/2^J and put h=E/(3^O-2^J). If y'=f_V(y), then

```text
N=2^J(y'-y)=(3^O-2^J)(y+h).
```

For a positive ordinary anchor, N is a positive integer, so
2^v2(N) 3^v3(N)<=N. If y=f_V^m(w), then

```text
y+h=(3^O/2^J)^m(w+h).
```

Because the denominator of h is prime to three, a three-adically integral
w gives v3(y+h)>=mO. This conclusion is false if w is assumed only
two-adically integral. The explicit example

```text
V=(2), y=60, y'=68, h=4, w=476/9, f_2(w)=60
```

has two positive depth-two anchors and a two-adic integer w, but
N=64 and v3(N)=0<2. A rational with an odd denominator is not
thereby an ordinary integer or a three-adic integer.

With an ordinary positive starting anchor and integral intermediate
inverse values, the exact inverse formula
g_d(z)=2^d(2z-1)/3^d preserves positivity. Its quotient by 2^d is
a positive odd integer, so the resulting depth is exactly d. The
abstract three-adic valuation statement alone does not certify a
prescribed literal past. These identities bound repetitions under their
hypotheses; they say nothing exhaustive about other carry instruments.
In particular, a sublinear repetition bound does not imply a logarithmic
one without a further estimate.

## Deleting a block does not give descent

Let a prefix W have affine state (J,O,E), send z_old to y_i, and
let its next block send y_i to y_(i+1). Attaching the old tail at
y_(i+1) directly after W requires

```text
z_new=(2^J y_(i+1)-E)/3^O,
z_new-z_old=2^J(y_(i+1)-y_i)/3^O>0.
```

The strict inequality uses the positive P5 block multipliers. Even when
the surgery is integral and has all its depths, it increases the seed.
Nor does its integrality force W to have constant depth. For W=(2,3)
and a deleted next depth three,

```text
5212 -> 5864 -> 9896 -> 16700,
(J,O,E)=(7,5,172),
16700-9896=6804=28*3^5,
8796 -> 9896 -> 16700.
```

Both displayed histories have their stated literal depths, and 8796 is
the new seed. The same exact binary cylinder gives old/new seed pairs
(21596,36444) and (37980,64092). Thus both the constant-prefix
necessity and a decreasing-deletion claim are false. This surgery
stays in the inverse basin of the same tail; it is not an alternative
proof of the uniform matching bound.

## Windows and deduplication are literal

In band 18 the complete pair

```text
(a,p)=(393212,351212), a-p=42000
```

passes the future target L=19. Its terminal anchor is 1195736, of
depth three. Extending the probe to L=59 instead reaches a forbidden
depth-zero anchor 2017805 after shortcut time 23. A terminal guard
for the longer probe cannot decide membership in the original window.
The evidence checks the original acceptance and the longer rejection
separately.

Likewise, candidate rows with different forced cuts need not be distinct
ordinary integers. The [retained shifted checker](../evidence/_index.md)
has 38,322 rows but 31,546 distinct candidate integers at b=60,t=0.
Neither row survival fractions nor the absence of selected hits in
these finite models supplies an independent-residue law. Any full-joint
count must deduplicate its actual integers and retain the original
terminal guards before applying a consumer.

## Logical scope

A persistent selected zero component forbids claiming that nonzero
support orthogonality alone bounds the whole count. It does not forbid
a signed aggregate estimate: the six-edge control in L4957 has negative
binary phase and still preserves its selected zero triples exactly.
The live question is a bound for those actual signed coefficients,
not an assertion that every possible instrument has been classified.

P5 anchors are a special case of pd checkpoints. To check this directly,
let d_0 be the initial depth and s the shortcut time. In the first odd
block d_s=d_0-s; at later block starts d_s<=3 and s>=3, so throughout
the P5 orbit 3d_s-2s<=3d_0. Even states have depth zero. The positive
anchor values increase, so an infinite P5 orbit diverges. Hence L528
would exclude it. The reverse implication remains unproved; the
[rooted H2 account](../rooted_h2.md) keeps the required unrestricted
supplier explicit.
