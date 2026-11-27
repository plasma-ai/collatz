---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries
title: General rooted P5 boundaries and the unresolved future bound
desc: |
  An exact all-history reduction and simultaneous finite realization isolate the missing arithmetic estimate at the actual dyadic scale.
tags: []
sources: []
created: 2026-10-26T05:59:18Z
updated: 2026-10-26T05:59:18Z
---

# General rooted P5 boundaries and the unresolved future bound

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/arithmetic_tests|arithmetic_tests]]: A raw affine height obstruction and nonvacuous signed tests retain the original seed and all preceding time without claiming an asymptotic exclusion.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/evidence/_index|evidence/]]: One complete signed seed, three modular residual occurrences and separate integer controls support finite height and formal-word diagnostics.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/two_run_histories|two_run_histories]]: Exact two-run coefficient formulas, failure of the fixed first run at lengths one and two, and a repaired last-depth-three family.

***

The target is absence of every full first-boundary hit for positive P5
histories. Put

```text
D={z>=4:v_2(z) in {2,3}},
f_d(z)=(3^d*z+2^d)/2^(d+1),
g_d(z)=2^d*(2z-1)/3^d,
b(z)=floor(log_2 z),  K(z)=min{k:3^k>2^(b(z)+1)}.
```

A full hit satisfies `past(z)>=K(z)` and `fut(z)>=b(z)+1`.
Past is the maximal inverse odd count; future is complete shortcut
time while anchors remain in D, excluding the exit block. A boundary
passes the past threshold while its maximizing predecessor fails.
A full boundary must also pass the future threshold. **The target is
open.** No full boundary has been constructed or universally excluded.

## Proof sketch and exact gap

1. An infinite positive P5 history supplies full joint hits in every
   sufficiently large dyadic band, by
   [[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016's joint-hit consumer]].
   This uses strict growth and a ratio less than two, not formal words.
2. Every full hit descends to a full boundary, by the positive integer
   greedy descent in
   [[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|L4100]].
   The future surplus improves backward while the past surplus falls.
3. The same result classifies all boundaries by their unique good roots
   and first threshold crossings. If J_* is the first crossing time,
   put `Theta(rho)=J_*+b(z_*)+1`.
4. **[GAP B1]** Prove `fut(rho)<Theta(rho)` for every good root with
   a crossing. This is equivalent to the full-boundary target. It is
   not a strictly weaker keystone. The missing input is a uniform
   arithmetic estimate on the future of that very root at its actual
   scale; it is unknown, not disproved by finite realization.
5. Closing B1 gives all-band joint emptiness, hence P5 exclusion.
   The bridge from arbitrary H2 excursions to P5 remains a separate
   open obligation; these implications alone do not prove L528.

The construction covers arbitrary terminating histories, including
arbitrarily many alternating runs. It is not a compression into finitely
many one-parameter families. A past word gives its unique least ternary
residue in the band only after root, positivity and D conditions are
retained. This arithmetic classification does not imply B1.

## What finite refinement cannot supply

[[theory/g2_divergence/L4101_finite_history_boundary_lifting/_index|L4101]]
proves that every admissible class `(s,d,kappa,delta,e)` admits every
legal fixed future cylinder, even after any finite initial greedy
root-prefix is prescribed. The construction explicitly retains its
positive root, full greedy history, actual band and terminal depth.
The numerical root varies when the prescribed future changes.

Consequently neither a fixed-window future separator in one of the 26
classes nor a finite family cover with uniformly bounded past run counts
can settle B1. These are exact obstructions at that scope. They do not
rule out a condition that couples the full future length to the actual
root and band. They establish no statistical independence, full entropy,
or asymptotic joint count. Sample distributions cannot supply any of
those conclusions.

The specific family
[[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|Z_a from L1023]]
remains a minimal hard instance: its arbitrary-switching bound
`fut(Z_a)<=b(Z_a)` is open. The bounded-run estimate of
[[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|L1024]]
does not cover arbitrary switching. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/two_run_histories|two-run note]]
records both a failed fixed-run test and a repaired realization family.

## Quantitative strength and possible replacement consumers

Let `eta_minus=(2log_2(3)-3)/3` and
`eta_plus=(3log_2(3)-4)/4`. L4100 proves that B1 implies

```text
fut(z)<(2+eta_plus)log_2(z+4)+6  for every z in D.
```

The root bound `fut(rho)<=(2+eta_minus)log_2 rho` suffices for B1.
Thus this strategy asks for quantitative control of all finite P5
prefixes. It is stronger in implication than qualitative P5 exclusion;
strictness and the converse are not proved.

More precisely let R(T) be the least positive integer in D that
realizes complete P5 time at least T with its terminal anchor in D,
with R(T)=infinity if there is none. Qualitative exclusion is equivalent
to `R(T)->infinity`: if R(T) stays bounded, some member of a finite
set has arbitrarily long deterministic future, hence infinite future.
Under B1 the quantitative bound gives
`R(T)>2^((T-6)/(2+eta_plus))-4`. The qualitative statement alone
supplies no such rate.

A valid alternative consumer would be `sum_(b=3)^B N_b=o(B)` for the
**full joint count** of L1016, or cofinal full-joint emptiness. Neither
is proved. Marginal counts, unsigned Fourier magnitudes and finite
cylinder realization do not estimate that intersection. Cofinal
emptiness of boundary bands alone is insufficient: one early boundary
with infinite future could support full hits in all later bands.
The qualitative condition that no boundary has infinite future is
equivalent to P5 exclusion by the root crossing argument. It is a
reformulation of that target, not a weaker keystone.

## Arithmetic attempt and post-mortem

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/arithmetic_tests|arithmetic tests]]
show the exact failure of the raw composed affine form: its coefficients
are already coprime, and the ternary coefficient height exceeds the
available dyadic precision. A repair using signed switch targets was
tested on one actual positive seed, including every earlier prefix and
the positive terminal term. Signed real cancellation occurs, but a
primitive-height estimate does not follow. Its missing uniform estimate
remains open; the finite test is not an impossibility theorem for all
signed suppliers.

Finite classification therefore identifies the hard instances but cannot
supply their full future bound. Repeating a finite-window classification
would not address the missing implication. A useful continuation needs a
new relation whose signed content survives pullback to one fixed positive
seed and whose height gain can be proved at unbounded prefixes. There is
no credible universal construction of such a relation here.

Two narrower mechanisms retain distinct first tests. A signed family of
relations may have content unavailable to one raw affine form; the
retained four-switch fixture and three residual occurrences test the
necessary accounting and presently give no supplier. Automatic depth
words may admit functional equations for their formal 2-adic seeds; a
512-bit Thue–Morse test excludes only very small degree-two relations.
Neither mechanism supplies coverage of arbitrary boundary histories.

For strength comparisons, the all-index Hankel supplier on formal
non-eventually-periodic DIV*/H2 tapes implies aligned supply and excludes
rational seeds, hence implies L528; a converse or strictness is open.
Restricted to hypothetical positive divergent H2 integer seeds, the
supplier is equivalent to L528 by the integer bound and vacuity.
L1014 supplies no family-specific height or alignment estimate. No
keystone standing is inferred from these observations.

All root arguments use one positive integer history. The 3x-1 cycle
breaks strict inverse descent at g_2(4)=4. For 5x+1 the correct shifted
coordinate is z=3x+1 on z=1 modulo three; its larger multipliers break
the band-increment classification and eventual all-band occupancy.
No claimed future exclusion survives merely by replacing three by five.
