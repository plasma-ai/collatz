---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/hankel_height
title: Nonvanishing supplied; primitive height open
desc: |
  The arbitrary-tape Hankel family has unbounded nonvanishing at a
  fixed divergent seed. Its full content loss leaves the cofinal
  height estimate unresolved.
tags: []
sources: []
created: 2026-10-24T21:29:02Z
updated: 2026-10-24T23:24:20Z
---

# Nonvanishing supplied; primitive height open

***

[[theory/g2_divergence/L1011_full_tape_primitive_seed_hankel/_index|L1011 supplies exact primitive forms and unbounded nonvanishing]]
for any hypothetical positive divergent shortcut orbit, including the
whole H2 class. It uses no bound on interior depth or gaps, no positive
exponential growth assumption and no real-seed convergence theorem.

[[theory/g2_divergence/L1017_quantitative_integer_hankel_nonvanishing/_index|L1017 quantifies this fixed-seed nonvanishing]]:
if H_m(n+1)!=0, another nonzero order lies strictly between m and
`5*2^m-m+2+log_2(n+1)`. The proof bounds finite recurrence windows
using a nonzero integer repetition defect. It does not bound the
primitive coefficient heights.

For its primitive pair `(a_s,b_s')`, put `h_s=|a_s|+|b_s'|` and

```text
mu_s=min_(pi in Sym(s))sum_i d_(i+pi(i)),
nu_s=2s-2+mu_s-v_2(g_s).
```

The determinant identity is

```text
g_s(a_s n+b_s')=D_s^s 2^(-(s-1)(s-2)) H_s(n+1).
```

The apparent valuation `s(s-1)+mu_s` in the raw determinant loses
`(s-1)(s-2)` to its deterministic row/column factors and `v_2(g_s)`
to the remaining scalar content. Any larger claimed precision must
prove an additional cancellation or divisibility; it cannot spend the
raw quadratic term again.

At unbounded indices L1011 proves `a_s n+b_s'!=0` at the same fixed
hypothetical integer n. Thus

```text
2^nu_s <= |a_s n+b_s'| <= n h_s.                     (1)
```

**[GAP H.]** A theorem that `nu_s-log_2(h_s)->infinity` through all
nontrivial-form indices of every aperiodic DIV*/H2 tape would contradict
(1). A selected cofinal sequence also suffices if nonvanishing is
proved on that same sequence. No estimate of either kind is supplied.
The criterion is sufficient for L528; it is not known to be necessary
or a strictly weaker problem. Unrelated cofinal sets cannot be combined.

A product-formula restatement of the rational determinant does not
supply this estimate. After removing its powers of two and three,
the remaining numerator is an uncontrolled integer. A real bound on
the even-deposit sum would bound h_t by n+1 plus that sum, not erase
the fixed n. Even the normalized size-two matrix on the prefix 00 is
`((n+1,1),(1,1))`, with determinant n. Thus a seed-independent bound
on that determinant cannot be inferred from its off-corner entries.
The [critical formal source](periodic_continuations.md) additionally
shows why real convergence itself needs an extra premise.

## Exact first-test failures and what they leave open

On the fixed P5 source at s=48, exact arithmetic gives

```text
mu_s=0, v_2(g_s)=1, nu_s=93,
2^107<=h_s<2^108.
```

On the deep-excursion source at s=32, `nu_s=58` and
`2^83<=h_s<2^84`. These refute the simple all-index positive-surplus
inequality for the declared precision bound. They do not refute an
eventual or cofinal estimate, a stronger actual valuation bound, or a
different family of forms.

There is no automatic positive mu_s at shallow returns. If time s-1
is even, the reversal permutation `pi(i)=s-1-i` puts every chosen
entry on the zero-depth anti-diagonal, so mu_s=0. The pd envelope is
an upper bound on later depths; it cannot simply be substituted for a
positive assignment cost.

The evidence uses six sources: one fixed P5 tape, the quadratic tape,
a depth-14 excursion followed by a periodic tail, and actual seeds
1,27,101. At s=2,3,4,5,6,8,10,12,16,20,24,32,40,48 it computes the
primitive coefficients, full content and an exact assignment minimum.
Every assignment comes with a primal permutation and integer dual
potentials of equal objective. At s<=8 it also compares with the raw
Hankel determinant. Finite completions are not asserted to realize
the formal tape forever.

## Joint returns and the remaining estimate

The [separated return minors](return_minors.md) have exact normalization
`M=r_max+c_max+mu-v_2(g)` and retain successful integral joint lifts.
Their one- and two-border identities keep every signed content factor.
An unweighted identity between the primitive forms is false on an
explicit twelve-bit P5 prefix. The finite examples show that a poor
individual minor can coexist with a useful joint form; they do not
establish cofinal joint nonvanishing or a structural height estimate.

The [periodic-continuation construction](periodic_continuations.md)
explains a sparse source's large border gain. The raw repetition score
is bounded on a nonempty class of formal H2 tapes by L1018, so that
supplier cannot cover all formal H2 words. Complete odd content, extra
valuation and source-specific arithmetic remain possible inputs. No
general estimate for any of them is proved here.

The exact unresolved requirement is to control primitive height on the
same nonzero indices as the fixed-seed theorem, or to prove aligned
height and nonvanishing in another family. Merely enlarging the finite
size table is not this missing input. The
[full-joint P5 scale criterion](bilateral_counts.md) is a distinct
possible arithmetic consumer, still missing a family invariant or count
bound and the bridge from P5 to arbitrary H2.

The special-macro
[[theory/g2_divergence/L780_primitive_seed_hankel_forms/_index|L780 criterion]]
has the same alignment issue. L1011 removes its macro restriction from
nonvanishing but leaves the central height problem visible.
