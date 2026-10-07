---
name: theory/wall/foundations
desc: |
  The 2-adic dynamics foundations: the divergence dichotomy and its
  working objects, the golden-mean conjugacy, the divergent boundary
  conditions, the obstruction stratification with depth-2 re-entry
  forcing, the deep-arrival/episode structure theorems, the
  no-affine-linearization theorem, the Mahler/solenoid blindness
  kills with their exact-data infrastructure, and the pair-form
  classification of the recorded transport interface.
tags: []
sources: []
created: 2026-07-23T21:05:00Z
updated: 2026-10-07T22:47:23Z
---

# theory/wall/foundations

[[theory/wall/_index|..]]

[[theory/wall/foundations/L110_deep_arrival_dictionary/_index|L110_deep_arrival_dictionary/]]: L110 (deep-arrival dictionary): the exact depth <-> value
dictionary at rational germs r/q of C. (i) depth-value lock
2^d <= |qn - r| with depth cap, value floor at negative germs, and
finite from-below depth at positive germs; (ii) exact affine
transport with drift read-off; (iii) unconditional depth ceilings
plus the 6-specific wedge price in budget form; (iv) channel
collapse, superseded by L155's bounded-inventory form. Proved;
map: C.

[[theory/wall/foundations/L155_bounded_inventory_collapse/_index|L155_bounded_inventory_collapse/]]: L155 (bounded-inventory channel collapse): along any arrival
sequence of a positive C-orbit at germs of bounded inventory
(q_i + |r_i| <= B), the depth sequence is a deterministic read-out
of the arrival values and carries no more information -- depths
force value floors, never conversely. The inventory hypothesis is
necessary: an explicit word family gives germ points converging to
1, so the bounded orbit 1 -> 4 -> 2 realizes unbounded depths at
values <= 4. Proved; map: C.

[[theory/wall/foundations/L211_solenoid_grade_blindness/_index|L211_solenoid_grade_blindness/]]: L211 (solenoid-grade blindness): in every recipient M/Delta(Z[1/6])
(6-solenoid canonical) the orbit-class identity [n_k] = q_k [n_0]
holds for every word, both signs, realized or free -- the entire
sign lives in the annihilated lattice coordinate c*rho_k/2^E.
Certificate grammars stated in such compactifications
(potential/rigidity type) are sign-blind and realization-blind;
the mod-5^4 contrast exhibits the sign face exactly. Proved,
self-contained; map: Syracuse form of M_{3,c}.

[[theory/wall/foundations/L289_exact_mahler_data/_index|L289_exact_mahler_data/]]: L289 (exact Mahler data): binomial-coefficient data of C-orbit
observables on Z_2 -- parity indicator and the C-step at decay
slope exactly 1; cylinder indicators with exact rational
generating function and level-m tail slope at least 1/2^(m-1);
the one-step composition operator U on Mahler coefficients,
row-finite with band 3k+1 (no U-stable window with K >= 1); the
slope dictionary making residue level a
coefficient-TAIL invariant. Proved infrastructure beside L290,
whose proof cites none of it. Map: C on Z_2.

[[theory/wall/foundations/L290_mahler_windows_level_blind/_index|L290_mahler_windows_level_blind/]]: L290 (finite Mahler/Fourier windows level-blind and size-blind):
exact dictionary finite Fourier data = finite residue level =
finite itinerary depth; polynomial-window threshold sets are
cylinder unions; the non-separation pair (X, X') with identical
complete finite-level data on opposite sides of the
statistics/trace divide; the -7-cycle measure nu_7 (odd-mass 2/5,
empty positive trace) killing measure-side arguments that do not
consume trace positivity. Proved; map: C on Z_2.

[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29_divergence_dichotomy/]]: L29 (divergence dichotomy): a positive charter-map orbit is
bounded iff eventually periodic; a divergent orbit tends to
infinity with pairwise distinct values, its 2-adic closure K is
compact and forward-invariant with unbounded positive trace, and
its omega-limit set Lambda is nonempty, compact, and fully
invariant (C(Lambda) = Lambda). 0 lies in Lambda iff the odd
orbit terms accumulate 2-adically at -1/3. Root of the
divergence-boundary family. Proved; map: C on Z_2.

[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30_golden_mean_conjugacy/]]: L30 (golden-mean conjugacy): the charter map C on Z_2 is
topologically conjugate to the golden-mean subshift via the
parity itinerary pi = psi o Q (psi the block substitution 0 -> 0,
1 -> 10 on the shortcut map's full-shift conjugacy Q); preimage
counts match. The C-invariant Markov measure with odd-mass 1/3 is
quarantined shift-side bookkeeping: Z+ is null, and no pointwise
integer claim may cite it. Proved; map: C on Z_2.

[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31_divergent_boundary_conditions/]]: L31 (divergent boundary conditions): exact orbit algebra
2^e n_k = 3^a n_0 + rho_k; odd-density trichotomy (universal
floor 1/3, convergent value exactly 1/3, divergence window
[log2/log6, 1/2], hypothetical cycles strictly below); growth
envelope sqrt(3/2) per step; T-side threshold log2/log3;
empirical-limit measures with mu[1] in [log2/log6, 1/2] and the
rigidity room > 1/20 over the natural odd frequency 1/3 (exact:
2^60 > 6^23). All pointwise. Proved; map: C, T-side recoding.

[[theory/wall/foundations/L44_obstruction_stratification/_index|L44_obstruction_stratification/]]: L44 (obstruction stratification): sign dichotomy (a periodic
point is negative iff its word is expanding iff D(w) > 0); germ
closure within 5 letters; exponentially many negative periodic
points, each with Z+-inhabited shadows at every depth; the exact
discrepancy identity M(w) = 6^D(w); the marginal Sturmian stratum
at level 1; the exact orbit identity x_p = 6^D_p (x_0 + S_p/3)
and the two-regime theorem, with the regime-II bounded-above kill
named open in-statement. Proved; map: C on Z_2.

[[theory/wall/foundations/L45_depth2_reentry_forcing/_index|L45_depth2_reentry_forcing/]]: L45 (depth-2 re-entry forcing): in the (v,t) frame, the exact
drop identity (t >= 2 iff v = 1) and halving-budget identity
give, on every divergent positive charter orbit, liminf share of
t >= 2 odd steps >= log2(4/3); depth >= 3 is NOT density-forced —
inhabited witness (10100)^inf, the itinerary of -5, shadowed by
n = 27. Sign-blind throughout; sharp as a density bound (L44's
marginal stratum). Proved; map: C, shortcut T in the drop
identity.

[[theory/wall/foundations/L586_recorded_transport_pair_form/_index|L586_recorded_transport_pair_form/]]: Pair-form classification of the full D1-D3 recorded transport interface on
all of Z: realized shift-tail itinerary classes plus one sharp global sign
bit, with no further component-separating coordinate at fixed sign, the
cyclic classification as the eventually-periodic sub-case.

[[theory/wall/foundations/L65_shadow_episode_structure/_index|L65_shadow_episode_structure/]]: L65 (shadow-episode structure): at an expanding golden-mean germ,
entry at 2-adic depth d >= e + 1 forces >= floor((d-e)/e) full
periods with exact affine values, an exact depth ledger, and exit
growth > 6^{D(w)J} n; disjoint episodes obey the linear budget
sum(d_i - 2e_i) <= e(k) <= (2/3)k + (log2 n_0)/3; the depth
bridge forces unboundedly deep arrivals in regime I. The
entry-tracking problem -- clause (iii) -- is the lane's named
open gap. Proved (i)-(ii'); map: C.

[[theory/wall/foundations/L66_no_affine_linearization/_index|L66_no_affine_linearization/]]: L66 (no affine linearization): times-3 is an isometry of Z_2, so
multiplicative configuration sets are cylinders; no chart or
conjugacy makes C affine (entropy obstruction); the Z_2 x Z_3
extension is a skew product with slaved 3-adic fiber; in the
6-solenoid the +1-cocycle is a Z[1/6]-coboundary, erasing
integrality; the exact unlikely-intersection statement, with the
topological channel erasing both sets and the measure channel
closing at density-zero, never emptiness. Proved; map: C on Z_2.

[[theory/wall/foundations/L94_entry_chaining_rigidity/_index|L94_entry_chaining_rigidity/]]: L94 (entry chaining and height rigidity): the exact two-germ
structure of deep arrivals at rational germs of C -- sharp follow
horizon with per-step 2-adic ledger; two-germ ultrametric
decomposition (min at non-ties, >= lead + 1 at ties); height
obstruction (in-horizon arrival beyond the local height happens
exactly at tie steps); same-cycle clause; run decomposition into
phase-matches / ties (any non-matching phase, same-cycle included)
/ exhaustion-priced cold re-entries. Proved; map: C.

***

The foundations family holds the wall's 2-adic dynamical substrate:
what a divergent positive orbit is and carries (closure, invariant
core, degenerate-point criterion), the symbolic conjugacy to the
golden-mean shift, the boundary conditions any divergent orbit must
satisfy, the stratification of the obstruction terrain with its
re-entry forcing, the shadow-episode and entry-chaining structure of
2-adically deep visits with the bounded-inventory channel collapse,
the proof that no chart or conjugacy makes C affine, the exact
Mahler/Fourier data on Z_2 together with the level-blindness and
solenoid-grade blindness kills that price what finite-window
functionals can never separate, and the pair-form classification of
the recorded transport interface on all of Z, whose only
twin-asymmetric datum is one global sign bit that separates no two
components.
