---
name: theory/g2_divergence/L876_linear_floor_bases_bounded_shadow
desc: |
  On a positive divergent orbit with positive lower growth rate g, the
  times whose whole future grows at slope c<g have positive lower
  density, and there the future reciprocal sum is O(1/z_u) and the real
  shadow error is bounded. With a depth ceiling this splits SAT into
  g=0 and g>0; no orbit is excluded.
tags: []
sources: []
id: L876
statement: |
  Let T(x)=(3x+1)/2 for odd positive integers x and T(x)=x/2 for even
  positive integers x. For a positive integer n put z_t=T^t(n) and
  suppose z_t tends to infinity. Write W(t)=log_2 z_t and
  g=liminf_(t->infinity) W(t)/t; then 0<=g<=log_2(3/2). For real c>0
  let U_c be the set of times u>=0 with z_(u+s)>=2^(cs) z_u for every
  s>=0.
  (a) If c>g then U_c is empty. If 0<c<g then z_u is odd at every u
  in U_c, and liminf_(T->infinity) T^(-1) #(U_c intersect [0,T)) is at
  least (g-c)/(log_2(3/2)-c), which is positive.
  (b) Let c>0 and u in U_c. Then the sum of 1/z_(u+s) over s>=0 is at
  most 2^c/((2^c-1)z_u). For every t>=u the product P_t of
  1+1/(3z_s) over the times s>=t with z_s odd converges; put
  r_t=z_t(P_t-1). Then 0<r_u<=K_c exp(K_c/z_u), where
  K_c=2^c/(3(2^c-1)), and for every N>=0
  z_(u+N)+r_(u+N)=(z_u+r_u)3^(O_u(N))/2^N, where O_u(N) counts the
  odd z_(u+s) with 0<=s<N. Moreover r_u is the sum of the convergent
  real series of 2^(e_j)/3^(j+1) over j>=0, where e_0<e_1<... are the
  offsets s>=0 at which z_(u+s) is odd.
  (c) If moreover some integer B>=2 satisfies v_2(z_t+1)<=B at every
  odd z_t, then g<=(B/(B+1))log_2 3-1. Thus a positive divergent orbit
  with bounded odd-point depth either has g=0, and then U_c is empty
  for every c>0, or has g>0, and then for every c with 0<c<g the
  bounds of (b) hold at every time of U_c, a set of positive lower
  density. No orbit is excluded.
  [map: shortcut T; positive divergent orbit; time counts every step]
status: proved
tier: 0
lean: Collatz.L876.claim
depends_on: []
created: 2026-10-21T01:24:01Z
updated: 2026-10-21T01:24:32Z
---

# theory/g2_divergence/L876_linear_floor_bases_bounded_shadow

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/_proof|_proof]]: The tail minimum of W(t)-ct rises only at linear-floor times, by at
most log_2(3/2)-c plus a vanishing error; summing the geometric floor
bounds the future reciprocal sum and the shadow error; the odd
proportion under a depth ceiling bounds the growth rate.

[[theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/evidence/_index|evidence/]]: Exact finite controls for L876: the shadow cocycle, orbit formula and
remainder identity with truncated products, the tail-minimum counting
step on all short integer walks, and the odd-proportion bound and
growth constants. The infinite assertions rest on the written proof.

***

## Significance

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/actual_configuration|actual
configuration of the bounded-depth SAT sketch]] chose cofinal times at
future minima. At those times the future reciprocal sum is controlled
only by the survivor-mass tail, so the additive shadow error grows like a
power of the value below one. This claim shows that, whenever the orbit
grows at a positive linear rate, a better configuration recurs with
positive lower density: the entire future grows at a fixed positive slope,
the future reciprocal sum is of order `1/z_u`, and the shadow error is
bounded by a constant depending only on the slope.

With a depth ceiling it splits the SAT target into two cases. Either
the orbit is critical, `g=0`, and no linear floor is available, or the
bounded configuration recurs with positive lower density. The claim
supplies a configuration, not a contradiction: no consumer of a bounded
shadow error is currently held, and the short-interval confinement used
by Mahler-type arguments does not follow from boundedness.

## Proof

The [[theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/_proof|proof]]
counts the strict increases of the tail minimum of `W(t)-ct`, sums the
geometric floor for (b), and bounds the odd proportion under the ceiling
for (c). It uses only elementary estimates and the exact orbit formula;
no reciprocal-mass bound for the survivor set is consumed.

## Scope

Lower density is taken on the shortcut clock; since every member of
`U_c` is an odd time, the odd-point clock gives a density at least as
large. The bound in (a) is sufficient, not optimal. The configuration in
(b) is a statement at the selected times only; between them the shadow
error may be larger. The real series in (b) converges at every time
where the future product converges, not only on `U_c`. The claim says
nothing about the critical case `g=0` beyond the emptiness of `U_c`, and
excludes no orbit.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/evidence/main.py
```

The finite controls check the exact identities on actual orbit prefixes
in rational arithmetic, the counting lemma on all short integer walks,
the oddness of floored times on finite windows, and the growth constants
in (c). The infinite assertions rest on the written proof.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. The declaration named in
the `lean:` field, `Collatz.L876.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and no
independent review is asserted, so the card stays author-recorded
(tier 0).

## Roadmap

Nothing in the statement is open. The SAT sketch still needs a consumer
for the bounded configuration in the case `g>0`, and a separate argument
for the critical case `g=0`.
