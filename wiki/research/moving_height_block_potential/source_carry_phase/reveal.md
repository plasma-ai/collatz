---
name: research/moving_height_block_potential/source_carry_phase/reveal
desc: |
  Whole-population native reveal increments retain both original core families and isolate the open odd-imbalance bound.
tags: []
sources: []
created: 2026-10-29T03:40:00Z
updated: 2026-10-29T03:40:00Z
---

# research/moving_height_block_potential/source_carry_phase/reveal

***

## Exact construction and sufficient inequalities

[[theory/models_computation/moving_height_blocks/L11479_native_reveal_reduction/_index|L11479]]
defines the original native population A_h, its auxiliary second clock,
the guarded conditional values V_m, and the simpler unguarded values M_r.
The original core counts and both first-word families are those of
[[theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/_index|L9782]].
In particular no four-source cell is substituted for the whole population.

Revealing actual bits and summing over A_h gives

    Qhat_core-Lhat_core=sum_r Delta_r.

Thus the guarded positive-variation inequality

    sum_r max(0,Delta_r)<=(6/5)W_0 rho^(2h)          [GAP PV-HIGH]

would prove HIGH. For the unguarded reference let
delta=2-sqrt(3), b_r(x)=T^r(y) mod 2, and

    U_r=delta sum_(x in A_h,H(x)>=r)(2b_r(x)-1)M_(r-1)(x),
    P_h=sum_r max(0,U_r).

The different sufficient inequality

    P_h<=(1/2)W_0 rho^(2h), h>=71                  [GAP OH]

would prove CORE2 with the unchanged constant 49/18. The implication
OH => HIGH is not asserted. Taking positive parts after summing the entire
population at a depth is essential in both formulations.

## Failed local replacements

At h=4 the only admitted original is x=27. Its first guarded reveal
increment is greater than 0.3866083135251906, by exact radical bounds.
An all-height nonpositive-increment assertion is therefore false; this
does not refute a separate h>=71 assertion.

The retained native cells are

    h=75, m=73, r=3558041424740990114919,
    h=90, m=88, r=8261535110399321114279479,
    x=r+2^m q for q=4,5,6,7.

In the guarded inventory, exact enclosures give Qhat_cell/Lhat_cell
greater than 7.9317469016 and 12.8393347310 respectively. For the native
3x-1 originals x'=3*2^h-x, the plus and minus height-90 cells together
still satisfy Qhat_pair>3 Lhat_pair. These are actual native trajectories
with their own carries; they are not rational continuations of x.

The [[research/moving_height_block_potential/source_carry_phase/evidence/_index|checker]]
reconstructs those sources, the projection and terminal sums, and the
positive first increment using rational square-root enclosures. Local
compensation and its sign-reflected repair cannot be used to prove OH.

## Whole-population first tests and their limits

The following are rounded floating diagnostics from complete small
populations. They test construction and scope; they are not certificates
for the h>=71 statements.

| h | positive guarded variation / HIGH budget | P_h / OH budget |
| --- | ---: | ---: |
| 4 | approximately 0.331749 | approximately 0.487963 |
| 6 | approximately 0.361848 | approximately 0.512215 |
| 8 | approximately 0.068975 | approximately 0.130602 |
| 12 | approximately 0.073734 | approximately 0.105907 |
| 16 | approximately 0.003918 | approximately 0.018475 |
| 18 | approximately 0.011937 | approximately 0.029432 |
| 20 | approximately 0.001205 | approximately 0.002369 |

At heights 4 through 8 the guarded totals agree with the separately
retained full word-tree construction. Per-source telescoping and native
second counts are checked. The two retained local cells and their
reflections are replayed too.

The optional uniform-source diagnostic uses 1000000 originals at each
of h=75,90, with random seed 20261029+h and source generation
2^h+2*getrandbits(h-1)+1. Scaling each aggregate to the full height
population gives OH ratios approximately 0.407260 and 0.388034, from
12920 and 5454 admitted sources. No confidence or omitted-tail bound is
available. Taking positive parts of sampled signed totals also creates
sampling bias; these values are not exact estimates of P_h.

## Remaining step

The missing input is a bound on weighted odd-versus-even imbalances over
the actual complete population. Terminal valuation tails and the second
power cutoff have already been removed from this obligation by the
proved domination. A scalar phase-free transfer is false, and there is
no proved full-phase norm bound controlling P_h. The aggregate repair
has an explicit unrefuted first test, but its all-height estimate remains
unknown. Even its proof would leave relative weighted continuation open.
