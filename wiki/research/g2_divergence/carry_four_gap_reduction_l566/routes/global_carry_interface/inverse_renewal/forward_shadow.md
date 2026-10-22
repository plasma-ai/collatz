---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/inverse_renewal/forward_shadow
desc: |
  A finite union of positive forward orbits cannot contain a tail of any
  odd arithmetic progression. Literal merging pairs produce infinitely
  many branching targets, while finitely many deterministic paths have
  only finitely many. No convergence hypothesis is used.
tags: []
sources: []
created: 2026-10-21T19:19:44Z
updated: 2026-10-21T19:19:44Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/inverse_renewal/forward_shadow

This proves the support obstruction used by the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/inverse_renewal/_index|killed
inverse construction]]. The argument is author-recorded by Plasma AI,
without independent verification. It is a statement about actual integer
orbits, whether bounded or unbounded, but does not exclude divergence.

**Statement.** Let `F` be any finite set of positive integers, and let
`S` be the odd values in their full forward shortcut orbits. Every
arithmetic progression containing infinitely many odd positive integers
has arbitrarily large odd elements outside `S`.

## A finite-path counting fact

For a map `f` on any set, let `S` be the union of the forward paths of
`r` starting points. At most `r` vertices in `S` have two or more
distinct predecessors in `S`.

Add the paths one at a time. A path disjoint from the previous union
is either injective or eventually periodic. In the periodic case only
its entry into the eventual cycle can introduce a vertex with two
predecessors. A path that meets the old union contributes a finite
injective initial segment up to its first meeting; only that meeting
vertex can acquire an additional predecessor. A repeat before a first
meeting would trap the new path away from the old union. Thus each
added path creates at most one new branching vertex. No stopping-time
bound or decision procedure for these alternatives is required.

Apply this fact to the accelerated odd map `U`. Each positive starting
integer first reaches a unique odd integer, so at most `|F|` odd paths
are needed. Their union is exactly `S` and is forward invariant under
both the odd map and subsequent shortcut steps that end odd.

## Literal pairs in every odd progression

It suffices to consider `r modulo M`, where `M` is even and
`1<=r<M` is odd. An odd subprogression of any progression in the
statement has this form. Put

\[
 p=v_2(M),\quad M=2^p m,\quad
 c=T^p(r),\quad k=O_0(p)\text{ on the path from }r,\quad D=3^k m.
 \tag{1}
\]

Here `D` is odd. All positive `r+Mt`, `t>=0`, have the same first
`p` parity bits. Iterating their literal affine branches gives

\[
                    T^p(r+Mt)=c+Dt.                 \tag{2}
\]

Choose `t_0` in `{0,1,2,3}` with `c+Dt_0=3 modulo 4`, and let
`t=t_0+4v`, `v>=0`. Then `y_v=c+Dt` is positive odd and
`v_2(3y_v+1)=1`. Choose a positive integer `j` satisfying

\[
                         4^j\equiv1\pmod{3D}.       \tag{3}
\]

It exists because four is a unit in the finite ring modulo `3D`.
Define

\[
 y'_v=4^j y_v+\frac{4^j-1}{3},\quad
 t'_v=\frac{y'_v-c}{D},\quad
 z_v=r+Mt,\quad z'_v=r+Mt'_v.                       \tag{4}
\]

Equation (3) makes `t'_v` an integer. Since `y'_v>y_v>=c`, it is
nonnegative. Both `z_v,z'_v` lie in the original positive odd
progression, and (2) sends them to `y_v,y'_v`, respectively. Moreover

\[
 3y'_v+1=4^j(3y_v+1),\qquad
 U(y'_v)=U(y_v)=\frac{3y_v+1}{2}.                    \tag{5}
\]

The two predecessors are distinct. Their common targets are distinct
and tend to infinity as `v` grows. In fact `y_v=3 modulo 4`, while
`y'_v=1 modulo 4`, and their exact exponents are `1` and `1+2j`.
This is literal merging with a possibly different clock, not a
coincidence of finite residue labels.

Suppose a tail of the progression were contained in `S`. For all
sufficiently large `v`, both `z_v` and `z'_v` would belong to `S`.
Their forward images `y_v,y'_v` would then give infinitely many
distinct branching vertices in the odd forward union. This contradicts
the finite-path fact. Equivalently, all but at most `|F|` pair
parameters have at least one member outside `S`. Both pair members
tend to infinity, proving the statement.

## Scope of the inverse-barrier consequence

For a fixed floor `n`, take `F` to be the positive odd starts below
`n`. The positive support of the killed absorption function is exactly
their forward shadow above `n`. Therefore a bounded subsolution cannot
be positive on the tail of a fixed odd congruence class. This holds
even if some smaller starts have unbounded orbits.

The proof does not show that the shadow is finite or has density zero.
It does not apply to an arbitrary thin subset of a progression, a
modulus growing with the value, or a function positive only on selected
points of an actual orbit. Those are distinct possible constructions;
their bounded inverse inequalities and source positivity remain owed.
