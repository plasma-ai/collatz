---
name: theory/g2_divergence/L4980_duration_sensitive_h2_cores/_proof
title: "Duration-dependent inverse cores and bounded-amplification failures - proof"
desc: |
  Duration-dependent inverse cores and bounded-amplification failures.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# Duration-dependent inverse cores and bounded-amplification failures - proof

***

This proves [[theory/g2_divergence/L4980_duration_sensitive_h2_cores/_index|L4980 at its stated scope]].

## The best constant-strip repair fails on ordinary pd segments

The counterfamily of L4972 has large inverse amplification. A natural repair
would bound that amplification and hope for a constant carry strip depending
only on it and the shallow endpoint bound. This repair is false too.

For unit-gap inverse letters d in {1,2}, put

```text
a_1=4/3, a_2=8/9,
g_d(z)=a_d z-a_d/2,
g_w(p)=A_n p-B_w,
A_i=product_(j<=i) a_(d_j),
B_w=(1/2)sum_(i=1)^n A_n/A_(i-1).                  (H1)
```

Starting at A_0=1, choose d=2 if A_i>=1 and d=1 otherwise.
All prefix products lie in `[8/9,4/3)`. There are arbitrarily late
indices with A_n<1, and at those indices every inverse suffix product
is bounded by 3/2 while

```text
B_w >= n/3 -> infinity.                            (H2)
```

Thus even the absolute deposit, and consequently the growing affine center,
is unbounded with bounded inverse amplification and depths at most two.

There is an equal-complete-type version that directly tests common cores.
Use macroblocks with one 1 and either two or three 2s. Their multipliers are

```text
u=256/243>1, v=2048/2187<1, u/v=9/8.
```

Choose u when the current macro product is at most one and v otherwise.
Every macro-prefix product lies in [v,u]. Stop at arbitrarily late products
less than one. For the same macro sequence compare the backward words

```text
low:  (1,2,...,2) in each macro,
high: (2,...,2,1) in each macro.
```

They have identical J,K, length and depth counts. For a macro with r twos,
the difference in inverse deposits is `2(1-(8/9)^r)`, at least 34/81.
Every following macro product lies in [8/9,9/8]. With t macros,

```text
(C_high-C_low)/3^K >= (272/729)t -> infinity.        (H3)
```

All micro-prefix products lie between `v(8/9)^3` and `(4/3)u`, so all
inverse suffix products are less than `2187/1024<3`. This is an unbounded
same-type strip width with a fixed amplification ceiling, not merely an
unbounded center at one order.

## Positive, globally pd realizations of the counterfamily

For any of these finite backward words with state J,K,C, put

```text
m=3K+3,
r=(2+2^m)3^(-1) mod 2^(m+1),
y=(2^J r-C)3^(-K) mod 2^(J+m+1),
p=(3^K y+C)/2^J.
```

The least residue y is a positive ordinary source. It cannot be zero or
the depth-one fixed anchor 2, since the specified word contains a two.
The complete word is recovered by literal forward replay; p has depth one
and `v2(3p-2)=m`. As A_n<1, p>y. The source and endpoint both have depth
at most two.

For completeness the global pd tail is not a finite look-ahead assumption.
The elementary carry bound `C/2^J<3^K/4` follows by summing its proper-prefix
formula (for n>=2, bound it by `2*3^(K-n)`; the one-block case is direct).
Consequently, with `t=(3p-2)/2^m`, one has `t+1<=8*3^K` and
`(t+1)^3<=2^(2m+3)`. The prescribed odd step and m-1 halvings reach t
after exactly m shortcut steps. From that point the
universal pd tail estimate uses 27/32<1. Before that tail every block depth
is at most two; from either starting depth one or two it satisfies the pd
inequality. The endpoint has only the prescribed odd step before the long
halving tail. Thus both endpoint pd guards hold for their entire futures.

The exact checker also runs L4954's finite complete pd test independently.
It tests single words of lengths 11,35,128, and equal-type pairs with
2,8,33 macros (lengths 7,28,114). The latter inverse spreads begin
`175094/177147`, approximately 0.9884, then approximately 3.8745 and
15.8652, and obey the uniform lower bound (H3). Each source varies with
the word. These are parametric CRT examples, not a larger orbit census
and not a fixed-source divergent orbit.

## A valid duration-dependent common core

The failed constant bound has a precise surviving repair. In a family with
fixed n,J,K and all suffix products at most M, equation (H1) gives

```text
0 <= C_w/3^K <= nM/2,
(C_max-C_min)/3^K <= nM/2.
```

The common oldest interval for current [X,2X) is still

```text
[ceil((2^J X-C_min)/3^K),
 ceil((2^J 2X-C_max)/3^K)-1].                       (H4)
```

The union of all legal oldest intervals outside (H4) is in two boundary
intervals of total length at most nM. There are at most nM+2 ordinary
oldest integers there. Since the literal forward map fixes the depth word
and current endpoint after n blocks, each oldest integer has at most one
current image in this family. Thus the same bound applies to distinct
ordinary current values, without a toll per word.

An actual interior point p in `[17X/16,31X/16]` lies in the common core
whenever

```text
2^J X > 8 nM 3^K.                                 (H5)
```

Five of the six equal-type ordinary examples above are interior points;
all five satisfy (H5) and lie in the common core. This is a nonvacuous first
test of the duration-dependent construction. The remaining point also
lies in its core but is not used as an interior test.

For arbitrary shortcut histories the analogous construction remains exact:
in z=x+1 coordinates an inverse odd step is `z -> (2/3)z`, and an inverse
even step is `z -> 2z-1`. At fixed shortcut length h and odd count O,
the normalized deposit is a sum of at most h nonnegative suffix products.
If those products are bounded by M, it is at most hM. Replace nM/2 above
by hM. Ordinary oldest points again have one forward image after h steps.
This supplies a general conditional core construction, not its uniform
application to shallow pd returns.

## Exact remaining source obstruction

L4954 needs actual histories from a fixed finite source set, uniformly in
time. For such a unit-gap history with oldest coordinate y<=N+1,

```text
A p = y+B_w <= N+1+nM/2,  where A=2^J/3^K.
```

Since X<=p, the sufficient margin (H5), `A X>8nM`, is impossible once
`(15/2)nM>=N+1`. In the arbitrary-shortcut version its crude sufficient
margin `A X>16hM` is likewise impossible once `15hM>=N+1`.

This is a failure of the **crude uniform-spread certificate** on long rooted
windows, not a proof that their actual common intervals are empty. A sharper
estimate might use the actual spread about the fixed root, or retain the
literal root point in the signed sum instead of deleting boundary terms.
Neither a uniform summable charge for those terms nor a bounded selected
rooted count is supplied. This is the precise surviving [H2] input.

**Post-mortem.** Retaining duration repairs the algebraic strip construction
and survives ordinary examples. Bounded pd depth and bounded amplification
alone do not control the required carry spread. A root-sensitive duration
or boundary estimate is needed; discarding those terms would remove the
fixed-source obligation rather than prove it.

The near-neutral construction uses 4/3>1>8/9. For 5x+1 the corresponding
multipliers 4/5 and 8/25 both contract; the pd tail estimate also needs
27<32, which fails with 125 replacing 27. These differences prevent a
quinary exclusion by this argument. The positive 3x-1 cycle is preserved.


**Verification record.** Author-recorded. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/evidence/_index|The shared
finite checks]] cover the declared instances; no independent assessment is claimed.
