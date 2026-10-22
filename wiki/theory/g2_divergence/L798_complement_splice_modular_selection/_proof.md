---
name: theory/g2_divergence/L798_complement_splice_modular_selection/_proof
desc: |
  Proof of L798: complementary copies cover the entire unshifted Padé
  order window, while disjoint underlying quadratic-gap intervals keep
  every agreement run sublinear in its position. Isolated flip choices
  give uncountably many sources and preserve the placement exclusions.
tags: []
sources: []
created: 2026-10-20T02:30:00Z
updated: 2026-10-20T02:30:00Z
---

# theory/g2_divergence/L798_complement_splice_modular_selection/_proof

***

Use zero-based positions and half-open intervals. The source `b` has zeros
at `o_n = n(n+3)/2 - 1`, `n >= 1`, with consecutive gaps `n+2`.
Every `W` block uses fresh consecutive positions of `b`; the optional flip
does not change a position or length. A complete `1`-run means a full run
of `b`, bounded by its adjacent zeros, rather than a run truncated by a
block boundary. The middle flip of a run of length at least 21 leaves
at least ten ones on each side.

## The splice is defined at every stage

The first copy has length 33 and fits in `W_0`, whose length is 64. The
length recursion is independent of all flip choices:

    P_1 = 64,   L_m = ceil(P_m/2)+1,
    P_(m+1) = 3P_m + L_m.

In particular `P_(m+1) > 3P_m`. If `P = P_m`, then
`P_(m+1) <= (7P+3)/2` and
`L_(m+1) <= P_(m+1)/2 + 3/2 <= (7P+9)/4 <= 2P` for `P >= 9`.
Since `|W_m| = 2P_m`, the next copied tail lies wholly in `W_m`.
This proves the assertion inductively. A base position is used in exactly
one `W` block and in at most one `C` block. Each `C` has at most one
flipped letter relative to the complement of its underlying interval of
`b`, including when the preceding flip lies in the copied tail.

## The exact modular witnesses

At a stage with `P=P_m`, `L=L_m`, and `r=floor(P/2)`, construction gives

    a_j = -a_(j-L)   for P <= j <= P+L-1.

For `P=2r`, one has `L=r+1` and the order interval is
`[2r+1,3r]` inside `[P,P+L-1]=[2r,3r]`. For `P=2r+1`,
one has `L=r+2` and it is inside `[2r+1,3r+2]`.
In both cases `L<=2r` (here `r>=32`). Thus the degree and every
coefficient equation claimed for `Q=1+X^L` hold. Its height is 1 and its
sum is 2, nonzero modulo 5 and 23. Since `P_m>64*3^(m-1)` for `m>1`,
the levels `r_m` are unbounded. This proves an infinite selection law
directly; no lattice reduction or finite extrapolation enters.

## Agreement runs have sublinear length

Suppose `xi_i=xi_(i+k)` for `i_0<=i<i_0+R`, where `k>=1` and `R>=1`.
Put `x=i_0+k` and `n=x+R`. Partition this comparison at every `W/C`
boundary met by either interval, and isolate each flipped position in
either interval. There are at most `2 log_2(n+2)+3` segments meeting
`[0,n)`, by the geometric growth of `P_m`. Each has at most one flip.
The resulting comparison has at most `16 log_2(n+2)+24` pieces. The
loose constant follows by allowing six cuts per segment: its boundaries
and both sides of its flip, in each of the two comparison intervals.

On a piece not containing a flip, each interval reads a consecutive
interval of `b`, with the orientation fixed by whether it is in a `W`
or a `C`. Every underlying base position is at most its output position,
hence below `n` here.

If the types are the same, the underlying intervals have different starts.
Indeed different `W` blocks use disjoint base positions, and different
`C` blocks copy disjoint `W` tails; within one segment positive translation
also changes the base position. A matching piece cannot contain two
zeros of `b`. Two consecutive zeros in it would be matched to consecutive
zeros at a different location with the same gap, whereas the zero gaps
`n+2` occur only once. An interval with at most one zero below base
position `n` has length at most `2 sqrt(2n)+6`.

If the types differ, agreement requires complementary letters of `b`.
Unless a piece touches `W_0`, the base positions on both sides are at
least 31: the first copied interval is `b[31:64]`, and all later intervals
start farther on. Zeros in these intervals are spaced at least 9 apart.
If the piece has length `ell`, every pair contributes one zero, so
`ell <= 2(ell/9+1)`, hence `ell<=2`. A piece touching `W_0` has length
at most 64; an isolated flip piece has length 1. Therefore, uniformly
over all flip choices,

    R <= (16 log_2(n+2)+24) (2 sqrt(2n)+70).                 (AC1)

This is `o(n)`. Since `n=x+R`, for large `n` it first gives `R<=n/2`
and hence `n<=2x`; substituting back gives
`R=O(sqrt(x+1) log(x+2))=o(x)`. Thus, with
`beta=log_2(243/128)>0`, all source agreement scores `7R-beta x`
are bounded above. The bound is uniform over AC.

## Finite collision excess

Pair balance gives
`D_t=5t/2+e_t`, `N_t=7t/2+e_t`, `|e_t|<=1/2`. Consequently every
depth collision `(s,t,M)` has

    N_(t+M)-D_t log_2(3) = (7/2)M - (beta/2)t + O(1),

with an absolute error at most `(1+log_2(3))/2`.
If `t-s=2k` is even, the complete pairs of the left window give a
source agreement of shift `k`, length at least `floor(M/2)-1`, and
later start at most `t/2+1`. The bounded source agreement scores
therefore bound the collision score.

If `t-s=2k+1` is odd, every complete left pair gives
`xi_i=1-xi_(i+k)` and `1-xi_i=xi_(i+k+1)`. For `k=0` the first
equation is impossible at every even left index, even if that pair is
truncated by the window. Every window of length at least 2 contains such
an index, so these collisions have length at most 1.
For `k>=1` these equations force
`xi_(i+k)=xi_(i+k+1)` on at least `floor(M/2)-1` consecutive
indices, starting at most `t/2+1`. This is an agreement run of shift
1. Its bounded score again bounds the collision score, up to an absolute
constant. This proves finite collision excess for every AC germ without
an assumption on its anti-agreement runs.

## The remaining placement claims

An interval of the base word below position `O(P)` contains `O(sqrt(P))`
zeros. At the end of `C_m`, at least `L_m-O(sqrt(P_m))-1` output letters
are zero, out of `P_m+L_m`; at the end of `W_m`, at least
`2P_m-O(sqrt(P_m))-1` letters are one, out of `3P_m+L_m`.
It follows that the upper densities of zero and one are at least `1/3`
and `4/7`, respectively. An eventually quadratic-progression symbol
set has density zero, so these germs are outside QP.

Outside `W_0`, a complete `1`-run that meets no segment boundary has
length at least 10 in a `W` block, and length 1 in a `C` block. The latter
remains true at a copied flip: that isolated new one has at least ten
zeros on either side unless a boundary truncates it. Every `W` after
`W_0` has length at least 128. Thus a window of length 55 starting at
position at least 64 meets at most two segment boundaries, and at most
four complete runs of lengths 2 through 9 can touch those boundaries.
The word `b[0:55]` contains all eight complete runs of lengths 2 through
9. It cannot occur at such a position.

For completeness this absence excludes TW in its actual depth convention.
The first three letters of `mu(b)` are `1,0,0`. An occurrence of that
prefix beginning at an odd position of `mu(xi)` is impossible: its first
two letters would force two successive source letters to be zero, making
its third letter one. An even-start occurrence of the first `J` letters
of `mu(b)` reads the first `J/2` letters of `b` in `xi` when `J` is even.
Unbounded TW margin requires unbounded `J_n`, since its drift `rho_s`
is nonnegative. Occurrences of length at least 110 therefore start at
only finitely many source positions below 64. Arbitrarily long ones at
one fixed position would give a tail exactly equal to `b`. That is
impossible by the positive upper density of zeros just proved. TW is
excluded; no quantitative exclusion theorem for TW is used.

The `W` blocks contain `1`-runs of unbounded length, even after one
isolated flip. Both symbols have positive upper density, so no word of
AC is eventually constant or eventually periodic. Thue--Morse has
opposite letters in every aligned pair, so all its runs have length at
most 2. In the paperfolding convention, the letters at positions
`4j+1` and `4j+3` are opposite, so its runs have length at most 3
away from its initial convention. Tails and complements preserve
bounded runs. None is an AC tail.

Finally, the base cursor before `W_m` lies between `2P_(m-1)` and
`P_m`, and tends to infinity. Base runs there have lengths tending to
infinity and of order `sqrt(P_m)`. The first half of `W_m` has length
`P_m`, so eventually it contains a complete base run of length at least
21. The prescribed eligible flip then exists at every sufficiently late
stage. All these positions are fixed before choices are made, and two
choice sequences first differing at an eligible stage give different
letters in that `W` block. The independent choices give uncountably
many distinct words. This completes the proof. ∎

The class has Bernoulli measure zero: a prefix of length `n` meets
`O(log n)` stages and has at most one binary choice per stage. It therefore
has only polynomially many possible prefixes, out of the `2^n` binary
prefixes. This coverage fact is separate from its memberwise exclusion.
