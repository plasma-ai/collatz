---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/actual_configuration
desc: |
  On one hypothetical bounded-depth divergent orbit, future minima give
  cofinal odd pd bases with a relative floor on all future values, and
  linear growth gives linear-floor bases of positive lower density with
  bounded shadow error. F3 has a vanishing boundary at a moving horizon.
  The missing positional forcing and DRS obligations remain explicit.
tags: []
sources: []
created: 2026-10-21T00:13:12Z
updated: 2026-10-21T00:13:12Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/actual_configuration

This constructs a configuration on the **same positive integer orbit**
used by the [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/_index|SAT
sketch]]. It uses `Div(n)` and a full depth ceiling `B>=2`. The H2 and
NT conjuncts are then supplied by
[[theory/g2_divergence/L873_bounded_depth_sat_face_identification/_index|L873]],
so none of the choices below is a separately chosen residue or an
independent parity stream. All arguments here are author-recorded by
Plasma AI, tier 0; they exclude no orbit.

## Cofinal pd bases with a future value floor

Let `z_t=T^t(n)` tend to infinity and let `d_t=v_2(z_t+1)<=B` for
every `t`. For every `R` choose a time `tau>=R` where the minimum of
`{z_t:t>=R}` is attained, and write `y=z_tau`. Such a minimum exists:
there are only finitely many terms at most `z_R`, since the orbit
diverges. Thus `z_(tau+s)>=y` for every `s>=0`.

The value `y` is odd, since an even value is immediately halved. Its
depth is at least two: an odd value of depth one is `1 (mod 4)`, and
its next odd value is at most `(3y+1)/4<y` when `y>1`. The value one
is absent from a divergent orbit.

Set `D_B=floor(3(B-2)/2)`. Maximize
`3d_(tau+s)-2s` over `s>=0`, and let `s_*` be any maximizer. The
maximum is at least `3d_tau>=6`; every maximizing `s` consequently
satisfies `s<=D_B`. Put `u=tau+s_*`. For every `a>=0`, maximality gives

\[
 3d_u-2s_*\ge3d_{u+a}-2(s_*+a),
 \quad\text{hence}\quad 3d_u\ge3d_{u+a}-2a.
\]

So `u` is pd, with `2<=d_u<=B`, and is an odd time. Since
`T(z)<=2z` for every positive integer, `z_u<=2^(D_B)y`. Therefore

\[
 \boxed{\ z_{u+s}\ge2^{-D_B}z_u\quad\hbox{for every }s\ge0\ }.
\]

Letting `R` increase gives cofinally many such `u`, with `z_u` tending
to infinity. This is a uniform **relative** floor at selected actual
pd bases. It does not assert that a fixed prescribed base has this
floor, or that those bases have positive density. For `B=2`, `D_B=0`
and the future minima themselves are pd.
Their proved depth bound is `B`; they need not be the checkpoints
supplied by a separately fixed `H2_V` with `V<B`. SAT is being attacked
on the whole capped divergent class, so this construction does not
require that additional bound on its chosen checkpoints.

## A quantitative survivor-mass tail

Write `F_B(j)` for the capped parity-word count and `S_B` for the
whole forward survivor set, as in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/scalar_inputs|elementary
occupancy proof]]. Put

\[
 \rho_B=2-2^{-B-1},\qquad A_B=(2/\rho_B)^B,\qquad
 H_B(J)=\frac{A_B(\rho_B/2)^J}{1-\rho_B/2}\quad(J\ge0).
\]

The recurrence `F_B(j)=sum_(a=1)^(B+1) F_B(j-a)` for `j>=B+1`,
with `F_B(j)=2^j` for `0<=j<=B`, gives

\[
 F_B(j)\le A_B\rho_B^j.
\]

For the induction step, `sum_(a=1)^(B+1) rho_B^(-a)<=1`, since
`(2-rho_B)rho_B^(B+1)=(1-2^(-B-2))^(B+1)<1`. The initial cases
follow from `(2/rho_B)^(B-j)>=1`. Weighting the occupancy of each
dyadic interval by its lower endpoint proves

\[
 \sum_{m\in S_B,\ m\ge2^J}\frac1m\le H_B(J).
\]

This is a tail bound for all survivors, not a density law for visits
along an individual orbit. It is weaker than the exact total mass
`2^(B+2)-2` at `J=0`, but tends to zero with `J`.

## Real correction and the moving threshold

At any time `u`, define the convergent positive product over all future
odd values

\[
 P_u=\prod_{t\ge u,\ z_t\text{ odd}}\left(1+\frac1{3z_t}\right),
 \qquad r_u=z_u(P_u-1).
\]

Distinctness and finite survivor mass justify convergence. With
`xi=nP_0` and `O(N)` the odd count before time `N`, the exact finite
orbit formula gives

\[
 z_N+r_N=\xi\frac{3^{O(N)}}{2^N},\qquad
 r_{N+1}=\frac{3^{w_N}r_N-w_N}{2},\quad w_N=z_N\bmod2.
\]

At a pd base from the first section set
`J(u)=max(0,floor(log_2 z_u)-D_B)`. All future odd values are at least
`2^(J(u))`, so

\[
 0<\log_2 P_u\le\frac{H_B(J(u))}{3\ln2},\qquad
 0<r_u\le z_u\left(\exp\bigl(H_B(J(u))/3\bigr)-1\right).
\]

In particular `r_u=O_B(z_u^(alpha_B))` with
`alpha_B=log_2 rho_B<1`. The multiplicative correction tends to one;
the additive error is bounded only by a growing power of `z_u`.
This does not confine `r_u` to a fixed interval.

The same configuration controls the actual parity cocycle uniformly
over **every** future length. The exact product formula and the value
floor give, for all `N>=0`,

\[
 O_u(N)\log_2 3-N
 \ge-D_B-\frac{H_B(J(u))}{3\ln2}.
\]

This is a statement at selected moving bases with a uniform constant,
not an exchange of the fixed-base quantifiers in NT. Its proof uses
the actual future minima and distinct survivor values.

On the odd-point clock it also gives a uniform phase tracking bound.
Let `i` correspond to `u`, let `alpha=log_2 3`, and put
`delta_i=H_B(J(u))/(3 ln 2)`. Summing the exact logarithmic
recurrence of L874 over any number of future odd steps yields

\[
 d_{\mathbb R/\mathbb Z}\bigl(\{\log_2 x_{i+j}\},
              \{\log_2 x_i+j\alpha\}\bigr)
 \le\delta_i\qquad(j\ge0).
\]

Indeed the total of all future errors is `log_2 P_u<=delta_i`.
Here `delta_i=O_B(2^(-(1-alpha_B)L_i))`; it is uniform in the
entire future, not an error growing linearly with `j`. A claim of
equal leading words at this precision would still have to exclude
reference phases near the boundaries of their leading cylinders.
No such boundary exclusion at specified positional return times is
assumed.

Finally let `i` be the odd-point index corresponding to `u`, and put
`h(i)=ceil(2 log_2(L_i+2))`. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/scalar_inputs|patched
F3 identity]] then holds on the actual next `h(i)` odd points, with
boundary at most `(L_i+h(i))/(L_i+2)^2`. Both this boundary and the
logarithmic correction above tend to zero along the chosen bases.

## Linear-floor bases when the orbit grows linearly

The future minima above carry a floor of slope zero. When the orbit
grows at a positive linear rate, a stronger configuration recurs with
positive frequency. Put `W(t)=log_2 z_t`, `g=liminf W(t)/t`, and for
`c>0` let `U_c` be the set of times `u` with `z_(u+s)>=2^(cs)z_u` for
every `s>=0`.
[[theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/_index|L876]]
proves the following on every positive divergent orbit.

- If `c>g`, `U_c` is empty. If `0<c<g`, every member of `U_c` is an odd
  time and `U_c` has lower density at least `(g-c)/(log_2(3/2)-c)`.
- At `u` in `U_c` the whole future reciprocal sum is at most
  `2^c/((2^c-1)z_u)`. The shadow error satisfies
  `0<r_u<=K_c exp(K_c/z_u)`, `K_c=2^c/(3(2^c-1))`, and equals the
  real sum of `2^(e_j)/3^(j+1)` over the odd offsets `e_j` of the future.
- Under the depth ceiling, `g<=gamma_B`.

On a hypothetical bounded-depth divergent orbit there are therefore two
cases. In the **critical case** `g=0` no linear floor exists, and only
the future-minimum bases with sublinear shadow error above are
available. In the **linear case** `g>0`, every `c` in `(0,g)` gives
times of positive lower density at which the future grows at slope `c`,
the future reciprocal sum is of order `1/z_u`, the shadow error is
bounded by a constant depending only on `c`, and the phase tracking of
the previous section holds with error at most `K_c/(z_u ln 2)`. This
supplies the tail-mass bound that the earlier real-shadow attempt asked
for, but only in the linear case, and only a bounded error, not
confinement to a short interval.

## What remains to be consumed

The configuration consists of an actual pd base, its value, the full
future value floor, its parity cocycle, and the moving F3 window; in
the linear case it also has the linear-floor bases of positive lower
density above. It does not imply small `Z_i`, small `E_i`, or a long
00-free prefix.
The absolute threshold in a repeated parity-cylinder argument is
still `m>log_2 max(z_t,z_(t'))`. Neither the relative floor nor the
vanishing F3 boundary produces such a repetition.

[[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_index|L874
consumes positive upper Banach density of visits to any fixed bound on
`Z` or `E`]], including the 00-free stratum. It permits sparse visits
at the pd bases just constructed. A forcing argument giving only one
such visit arbitrarily far out would therefore be insufficient for
this consumer. Conversely, a DRS argument that charges large defects
must supply an actual inequality on this orbit, with its endpoint
terms controlled; the value floor and F3 do not supply that inequality.

The distinction between these demands is part of the configuration,
not an omitted assumption. No object named `R_S`, `Q_S`, or "both
fences" is consumed.
