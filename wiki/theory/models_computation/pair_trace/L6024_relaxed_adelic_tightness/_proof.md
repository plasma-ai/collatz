---
name: theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness/_proof
desc: "A repaired side-tree decomposition and an exact weighted first-hit tree bound prove relaxed ternary tightness."
tags: []
sources: []
created: 2026-10-27T00:50:00Z
updated: 2026-10-27T00:50:00Z
---

# theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness/_proof

***

Put `beta=3u`, with `u` Haar in the ternary integers. All finite-word
guard events are clopen ternary cylinders, so the union of strict-gain
events over all words and original times is measurable and open.

## Which backward branches must be covered

Compare a candidate chronological word `v` to the original word `w`
at time `t`, and remove their longest common suffix of length `j`.
There are three cases: `j=t`, when the candidate has an earlier head
into the original start; `j=|v|<t`, when it is a proper original
suffix; and `j<min(t,|v|)`, when its last remaining edge differs from
the original edge at time `s=t-j`. The proper suffix has relative
clock `1/A_s` and cannot gain on a noncontracting backbone. This case
must not be omitted from the decomposition. For example, `3` follows
`11` to `8`, while `5` follows the proper suffix `1` there.

Here all `A_s=(3/2)^s` are at least one. At time zero, inverse even
steps keep `beta` divisible by three, so an odd predecessor is never
legal. Such all-even heads cannot gain. It remains to cover the
inverse-even side branch at each original odd time `s>=1`.

## First place where the ternary variable is exposed

Immediately after that side edge, the state is

\[
 \widehat z_s=2x_s=-2+3^s\delta_s,
 \qquad \delta_s=2^{1-s}(1+3u).
\]

Until `s` further inverse odd steps have been taken, validity is
determined by the corresponding inverse path from `-2`. Before more
than `s+1` such odd steps, the relative clock is at most `3/4` times
a nonnegative power of `1/2`, hence cannot exceed one. Cut each
possible gaining path just after its `(s+1)`-st odd inverse step.

Immediately before the even steps preceding this last odd edge, the
deterministic path from `-2` ends at an odd negative integer `-m`.
Equivalently, `m` first reaches `2` under

\[
 U(m)=\begin{cases}(3m-1)/2&m\text{ odd},\\m/2&m\text{ even}.
 \end{cases}
\]

Write `s` and `e` for the odd and even counts of that first-hit path,
and `k=s+e`. Its ternary perturbation is `2^k delta_s`, so just
before `i` additional inverse evens the state is
`-m+2^k delta_s`. Modulo three this is

\[
 r=(-m+(-1)^{e+1})\bmod3.
\]

The next inverse odd edge is legal exactly when `2^i r=2 mod 3`.
Therefore the sum of `4^-i` over permitted `i>=0` is

\[
 w(m)=\begin{cases}16/15&r=2,\\4/15&r=1,\\0&r=0.
 \end{cases}
\]

The relative clock at the boundary after that edge is
`c=(3/4)2^(-e-i)`. The boundary state is an affine function of `u`
whose slope is a ternary unit, and so is Haar-uniform. The path
validity before this boundary is independent of `u`; no assertion
of independence between different boundary states is needed.

## Probability flow after a boundary

For a word `a` with `p` odd and `q` even edges at a Haar-uniform
ternary node, the full guard has probability `3^-p`. Its clock is
`3^p/2^(p+q)`, and thus

\[
 3^{-p}\operatorname{clock}(a)^2=(3/4)^p(1/4)^q.
\]

These are the weights of a probability flow on the formal binary
word tree. First words whose continued relative clock exceeds one
are prefix-free. For each, `3^-p<c^2` times its flow weight; summing
gives an expected number of valid first gains at most `c^2`. The
probability of any such gain is at most this expectation. A
countable union bound over all boundaries gives

\[
 \Pr(\text{some gain})\leq
 H:=\sum_{\substack{m\text{ odd}\\m\text{ first reaches }2}}
       \frac9{16}4^{-e(m)}w(m).
\]

First-hit paths identify the terms uniquely. The point `2` is not
periodic under `U`, since it proceeds to the fixed point `1`.
Countable sums of nonnegative terms justify the rearrangement.

## Finite rational sum and unconditional tail

The word carrying `m` to `2` has a nonnegative plus-map carry `C`
and satisfies

\[
 3^s m=2^{k+1}+C,\qquad
 C/2^k\leq(3/2)^s-1.
\]

The carry bound follows by removing even contractions when bounding
the accumulated affine intercept; all odd steps consecutively give
the maximum `(3/2)^s-1`. Hence

\[
 m\leq2^e\bigl(1+(2/3)^s\bigr)\leq(5/3)2^e.
\]

Every summand of `H` is at most `(3/5)4^-e`, and therefore at most
`5/(3m^2)`. For even `B`, the sum over omitted odd integers is at
most `5/[6(B-1)]`, by comparison with the integral of `x^-2` on
successive intervals of length two. It is safe to include every
odd integer in this tail; its membership in the first-hit tree is
irrelevant to this upper bound.

The [executable evidence](evidence/_index.md) resolves all odd inputs
through `B=1000000`, by a first hit of `2` or detected cycles, and
finds `163485` first-hit members. Their exact sum is

\[
 H_B=
 \frac{1647939497089804932530398381413800206932955568518088674660335603}
 {32910091146424120843099383651147010099654717312671597266972180480}.
\]

Exact rational comparison gives

\[
 H\leq H_B+\frac5{5999994}<\frac{626}{12500}.
\]

The computation neither treats an unresolved finite trajectory as
nonmembership nor assumes convergence outside its finite range.
Consequently the complement has positive conditional Haar measure
and contains points tight at all times and all head lengths. This
proves the stated relaxed theorem, with no real source or bounded
positive physical-height conclusion.
