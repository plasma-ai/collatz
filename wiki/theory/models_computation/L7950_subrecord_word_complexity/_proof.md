---
name: theory/models_computation/L7950_subrecord_word_complexity/_proof
desc: |
  Direct proof of parity-factor injectivity, the logarithmic narrow-band
  depth bound, and its crossing-count extension for L7950.
tags: []
sources: []
created: 2026-10-27T11:58:22Z
updated: 2026-10-27T11:58:37Z
---

# theory/models_computation/L7950_subrecord_word_complexity/_proof

Use the notation of [the statement](_index.md), and put L=log2(a).

## Distinct values and distinct parity factors

The values x_0,...,x_m are pairwise distinct. Indeed, if x_i=x_j for
i<j<=m, determinism makes the orbit periodic from i onward, with period
j-i. Hence x_m=x_{m-(j-i)}, where i<=m-(j-i)<m. This contradicts the
strict record condition.

If two positive integers u and v have the same q-letter parity word,
with k odd letters, affine composition gives

    2^q (T^q(u)-T^q(v)) = a^k (u-v).

Since a is odd, 2^q divides u-v. In particular, if u and v are distinct
and both belong to {1,...,y-1}, this is impossible when 2^q>=y.

Apply this to the starting values x_i of the length-q factors, for
0<=i<=m-q. Every one of these m-q+1 factors is distinct. Therefore

    m-q+1 = p_w(q),

which proves the first bound. The same argument applies to any contiguous
factor of the path word: its starting values remain distinct and below y.

## A confined pure walk has at most q+1 factors

Suppose the pure heights H_i all lie in one interval [beta,beta+L).
Write gamma=1/L and u_i=(H_i-beta)/L. Then 0<=u_i<1 and

    u_{i+1} = u_i-gamma+w_i.

Thus w_i is forced: it is 1 when u_i<gamma, and 0 when u_i>=gamma.
The heights modulo L follow rotation by -gamma. A q-letter factor is
determined by its initial phase u and the q successive comparisons with
gamma.

More explicitly, if K_j is the number of ones in its first j letters,
the condition 0<=u-j*gamma+K_j<1 gives

    K_j = ceil(j*gamma-u),       0<=j<=q.

For u in [0,1), each K_j with 1<=j<=q changes only at the fractional
part of j*gamma. These q points are distinct: gamma is irrational,
since rationality would give a positive power of the odd integer a equal
to a positive power of 2. They partition [0,1) into q+1 intervals.
At a partition point all ceilings use the same one-sided convention,
so no extra factor occurs only at a boundary. Taking differences
w_j=K_{j+1}-K_j proves p_w(q)<=q+1 for every q<=m.

Now let q=ceil(log2(y)), so q>=1. If m<q, the claimed bound is immediate.
Otherwise combine the preceding factor count with parity-factor
injectivity to obtain

    m <= q+(q+1)-1 = 2q.

When max H_i-min H_i<L, an interval [beta,beta+L) containing all the
heights exists, so this proves the narrow-band clause.

## Cutting at crossings

Delete the chi letters whose steps cross the specified band boundaries.
The remaining letters form at most chi+1 contiguous stretches. All the
pure heights in each stretch belong to a single half-open band of width
L; its finite height range is therefore strictly less than L. Translating
heights to make the first one zero does not change that range.

Apply the narrow-band argument to each stretch, using the same precision
q=ceil(log2(y)). It requires only that its starting orbit values are
distinct and below y, which the first part proved. Empty stretches cost
nothing. Adding their lengths and the deleted letters gives

    m <= 2q(chi+1)+chi.

The argument uses no sign-dependent contraction and no assumption on the
future orbit of y. All claims follow for the full stated family.
