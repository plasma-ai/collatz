---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/local_replacements
desc: |
  The early-edit and terminal-residue constraints obstruct local prefix
  repairs. Two-zero balanced words have only the unit-neighbor rewrite;
  retiming a fixed number of inverse odd steps within a run overshoots
  its left edge. Earlier separators and extra inverse steps remain open.
tags: []
sources: []
created: 2026-10-21T12:39:23Z
updated: 2026-10-21T12:39:23Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/local_replacements

***

These are author-tier-0 restrictions on the specified operations in
the [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/_index|ordered
prefix sketch]]. They do not refute its fixed divergent-orbit forcing
joint. Positions count shortcut steps from zero; odd-count indices
in the repair recurrence count from one.

## An edit must reach the fixed initial prefix

If two integers `m,n` have the same first `a` parity bits, their
common affine word gives
`3^k(m-n)=2^a(T^a(m)-T^a(n))`. Since `3^k` is odd,
`m=n (mod 2^a)`. Therefore a successful `0<m<n` repair cannot
keep the first `a` bits unchanged when `2^a>=n`. Its first edit
has index strictly less than `log_2(n)`.

In particular, a correction confined to a fixed-size neighborhood
of a moving late event cannot always preserve a smaller positive
origin. The complete earlier word, or an explicitly different
inverse clock, is part of the arithmetic problem.

## Single and double even gaps

For `1^d0`, put its one zero instead at `p<d`. The carry changes by

\[
 2^p(3^{d-p}-2^{d-p}),
\]

which is nonzero modulo three. It cannot be divisible by `3^d`.
There is thus no different integer origin with the same endpoint,
length and weight obtained by changing only this block.

For `1^d00`, any alternative word with the same length and weight
has its zeros at `p<r`, where `0<=p<r<=d+1`. Its carry difference
from the original is

\[
 \Delta=2^p3^{d-p}+2^r3^{d+1-r}-3\,2^d.            \tag{Z}
\]

If `r<d`, the first two terms have three-adic valuation at least
two and the last has valuation one, so `3^d` does not divide
`Delta`. This case occurs only when `d>=2`. If `r=d`, the last
two terms cancel; divisibility by `3^d` holds exactly when `p=0`.
If `r=d+1`, reduction modulo three excludes `p<d`, while `p=d`
is the unchanged word. Thus, for every `d>=1`, the unique distinct
balanced local rewrite is

\[
 1^d00\longmapsto0\,1^{d-1}01,
 \qquad\Delta=3^d.
\]

For `d=1` this is `100 -> 001`, whose first odd position is two.
For `d>=2` its first odd position is one. A seeded earlier-prefix
tree must retain this distinction in its physical cut.

## The preceding separator can kill the first repair step

Suppose a maximal odd run starts at time `a`, with `j>=1` earlier
odd steps. Let the last earlier odd position be `a_j`; the even
separator between it and `a` has length `e_prev=a-a_j-1>=1`.
The unit-neighbor rewrite injects debt `c_j=2^a`. Its first
backward equation requires

\[
 2^{b_j}\equiv2^{a_j}-2^a\pmod3.                   \tag{T}
\]

If `e_prev` is odd, `a-a_j` is even and the right side of (T)
is zero. No exponent `b_j` exists. This rejects both strict and
enlarged position bounds with this same debt and fixed rewritten
suffix. It says nothing about an operation that also changes the
suffix or its debt. Cuts inside an odd run have `a-a_j=1` and
must be treated separately.

At the level of actual values, this condition is
`x_a-1=0 (mod 3)`. The last odd shortcut image is `2 (mod 3)`;
dividing it by `2^(e_prev)` gives `x_a=1 (mod 3)` exactly for
odd `e_prev`. A positive multiple of three has no odd shortcut
preimage, and its even preimage is twice itself. Its entire
positive ancestry therefore consists of its doubled multiples.
Once `x_a-1>=n`, that exact terminal value cannot yield a positive
origin below `n`, at any inverse length. An enlarged search which
changes the terminal value is outside this last statement.

## Disjoint unit rewrites cannot cancel their earlier denominator

Consider any finite nonempty collection of disjoint subwords of an
actual prefix. Replace each `1^h00` by `0 1^(h-1)01`, or perform
the reverse replacement. Let `a_r` be the starting positions in
increasing order, `j_r` the numbers of original odd steps before
them, and `epsilon_r=+1` or `-1` their carry-increase signs. The
local lengths and weights agree, so those positions and preceding
odd counts remain unchanged by the other replacements. The exact
decrement at the original origin is

\[
 D=\sum_r\epsilon_r\frac{2^{a_r}}{3^{j_r}}.         \tag{M}
\]

Every replaced subword has positive weight. Disjointness therefore
makes the `j_r` strictly increasing. If `J` is the last one, the
numerator of (M) over denominator `3^J` is congruent to the last
term's `epsilon_r 2^(a_r)`, nonzero modulo three. Hence the reduced
denominator is **exactly `3^J`**. When `J>0`, no such collection
gives any integer origin, irrespective of its signs, size, or depth.

This rejects the proposed cancellation of the full earlier debt by
combining separate unit collisions. It uses the entire rewritten
word, not a single terminal cut. An arbitrary ordered repair may
alter overlapping intervals or cross earlier separators with a
different local carry; it is not classified by (M). A successful
replacement for this attempt needs precisely that additional
structure. More disjoint deep events do not repair the obstruction.

## Retiming inverse steps within one odd run

Let `x_0,...,x_s` be consecutive odd points with
`x_i=(3x_(i-1)+1)/2`, and suppose `x_s` has odd depth at least
two. Then `y_s=(x_s-1)/2` is odd. Pull it back through exactly
`s` legal accelerated odd inverse steps

\[
 y_{i-1}=\frac{2^{\ell_i}y_i-1}{3},\qquad
 \ell_i\ge1,
\]

requiring every `y_(i-1)` to be a positive odd integer. Relative
to the original points, write `y_i=A_i(x_i+1)+E_i`. Initially
`A_s=1/2,E_s=-1`. Since `x_i+1=(3/2)(x_(i-1)+1)`, each inverse
step gives

\[
 A_{i-1}=2^{\ell_i-1}A_i,\qquad
 E_{i-1}=\frac{2^{\ell_i}E_i-1}{3}.                \tag{R'}
\]

Inductively `A_i>=1/2` and `-E_i/A_i<=2`, because

\[
 \frac{-E_{i-1}}{A_{i-1}}
 =\frac23\frac{-E_i}{A_i}+\frac1{3A_{i-1}}\le2.
\]

If all exponents equal one, the final value is simply
`y_0=(x_0-1)/2`. Before the first differing exponent, the current
alternative is still `(x_i-1)/2`. At an internal point `i>=1`
of the original run, `x_i=2 (mod 3)`, so this half-neighbor is
also `2 (mod 3)`. Its legal inverse exponents are odd. The first
one different from one is therefore at least three, after which
`A>=2` and cannot decrease. Consequently every nontrivial legal
retiming satisfies

\[
 y_0\ge A_0(x_0-1)\ge2(x_0-1)>x_0
 \qquad(x_0>2).                                   \tag{H}
\]

Thus varying these exponents either preserves the same half-neighbor
or overshoots the run's left edge. The remaining-depth assumption
matters: a depth-one half-neighbor is even, so this accelerated-odd
formulation cannot silently be applied to it.

For an internal cut, L888's divided neighbor is
`(x_i-2)/3=(x_(i-1)-1)/2`. The count relaxation therefore feeds
this same half-neighbor into the proposed inverse operation. The
height bound (H) blocks that particular way of obtaining a new
smaller branch. It does not control inverse paths crossing earlier
even separators or having more inverse odd steps than the run.

## A bounded extra-clock restriction

There is also an elementary restriction without any odd-count
condition. For positive `z`, `T(z)+1<=(3/2)(z+1)`. If an actual
`1^d0^e` segment starts at `x=2^d u-1`, its endpoint satisfies
`y+1>=3^d u/2^e`. Any positive predecessor `m` with
`T^s(m)=y` and `s<=d+e+L`, for `L>=0`, therefore obeys

\[
 m+1\ge(2/3)^s(y+1)
      \ge(x+1)3^{-e}(2/3)^L.                       \tag{C}
\]

For fixed `e,L` this lower bound grows with the local input `x`.
It cannot supply descent below a fixed earlier origin as `x` tends
to infinity. The original prefix length before the event is
unbounded and is not covered by a fixed extra-clock allowance.

## Disposition

The exact unit-neighbor identity remains useful as a debt seed.
It does not justify counting suffixes as independent choices or
pulling a late neighbor back without its earlier denominator.
The universal balanced repair is rejected by the convergent
all-time control on the owning page. Disjoint unit rewrites cannot
cancel the latest earlier denominator. L888 and (H) reject the two
specified local replacements for that failed supplier. Reopening
requires a new operation through the earlier separators or an
unbounded inverse clock with its own height control. The existence
of such an operation on a fixed Div/H2/NT/DEEP orbit is unresolved.
