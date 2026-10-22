---
name: theory/g2_divergence/L873_bounded_depth_sat_face_identification/_proof
desc: |
  Maximizing 3d_(t+s)-2s gives a pd time within floor(3B/2) steps of
  any time; L785(c) gives NT on a divergent orbit with a full depth
  ceiling; the two conjuncts make the bounded CARRY branch equal to
  bounded-depth divergence.
tags: []
sources: []
created: 2026-10-20T23:14:52Z
updated: 2026-10-20T23:14:52Z
---

# theory/g2_divergence/L873_bounded_depth_sat_face_identification/_proof

## Clause (a)

Fix `t>=0` and put `f(s)=3d_(t+s)-2s` for integers `s>=0`. Since
`0<=d_(t+s)<=B`, we have `f(s)<=3B-2s`, so `f(s)<f(0)` once
`2s>3B`. The maximum of `f` over `s>=0` is therefore attained, and
every maximizer `s*` satisfies `0<=f(0)<=f(s*)<=3B-2s*`, whence
`s*<=floor(3B/2)`.

Put `u=t+s*`. For every `s'>=0`, maximality gives
`3d_(u+s')-2(s*+s')=f(s*+s')<=f(s*)=3d_u-2s*`, that is,
`3d_u>=3d_(u+s')-2s'`. This is `pd(u)`, and `d_u<=B` by hypothesis.
Applying this to every `t` gives pd times of depth at most `B` beyond
every time, which is `H2_B(n)`.

## Clause (b)

On a divergent orbit with `d_t<=B` at every time, every odd point lies
in the survivor set `S_B` of
[[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_index|L785]].
For an odd initial value, its clause (c) is exactly the displayed
finiteness statement, for every tail base `r` and every real `W`.
For an even initial value, let `q` be the first odd time. Clause (c)
applied from `z_q` covers every base `r>=q`. For `r<q` and `N>q-r`,
the initial `q-r` steps are even, so

\[
 \frac{3^{O_r(N)}}{2^N}
 =2^{-(q-r)}\frac{3^{O_q(N-(q-r))}}{2^{N-(q-r)}}.
\]

The right-hand side tends to infinity by L785(c), giving the same
conclusion at `r`; the finitely many shorter lengths do not affect it.
The proof of L785(c) combines the
finite reciprocal mass of `S_B` with the exact multiplicative formula for
`z_(r+N)/z_r`. Nothing beyond the hypotheses of this claim is used.

## The identification

Let `n` be positive with `V=sup_t d_t` finite. If the orbit diverges,
(a) with `B=V` gives `H2_V(n)` and (b) gives `NT(n)`, so `n` lies on the
CARRY face `Div and (exists V with H2_V) and NT` and on its bounded
branch. Conversely every member of that branch is divergent with bounded
depth by definition. Hence the branch and the set of divergent orbits
with bounded odd-point depth coincide, and excluding one excludes the
other.

Even points have depth zero, so a bound on the depths of odd points is a
bound on `d_t` at every time. An eventual bound is a bound at every time
with a larger ceiling, since the finitely many earlier depths are finite.
