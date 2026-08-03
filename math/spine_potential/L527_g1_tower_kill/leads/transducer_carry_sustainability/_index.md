---
name: spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability
desc: |
  Candidate exact carry-sustainability restatement of L527 on the
  base-3/2 halving machine: tape length equals initial length plus
  printed odd writes minus terminal-carry offsets, and explicit scale
  bounds identify divergence with that deficit tending to infinity.
  The offset law has an exact length-class form (threshold test on the
  ceil(3x/2) recursion), making an exact height-indexed window relation
  computable; a sound freed-carry top-window NFA gives unconditional
  necessary structure on realized offset tails at height (11 forbidden
  from k=4 once outputs reach length four; the consecutive-halving
  exception set over all orbits is exactly {4}). The divergent-orbit
  mean offset is pinned to log_(3/2)(2), which kills mean-band poses at
  every window scale; the offset word is identified as the Sturmian coding of
  the rotation by 2 - log_(3/2)(2), with the window hierarchy computed
  to converge to that coding's factor structure through length 12 by
  scale k=13. The abstractions are ghost-admitting and leave the
  coherent-bottom/integrality (intercept/theta-jitter) channel open.
  The short-factor stratum is now theorem at all heights: an exact
  lifted-phase engine isolates the odd step's +1 as a nonnegative drift,
  per-word rational certificates ban 121/2222/2221222/1221221221 (globally
  or above explicit output-height fences, with complete residual source
  sets), a single LP certificate per word makes the fence uniform up to an
  explicit length M(H) -> infinity, and on divergent orbits the offset
  word's shift-limit set lies inside the Sturmian subshift — so no
  factor-forcing statement at any scale can kill L527. The
  realized-vs-rotation deviation is pinned to exactly one boundary
  source 2 n_{k-1} per length class plus a summable-on-convergence
  drift, posing the (G3) coherence demand on an explicit thin set.
  The thin-set demand is now structured: an exact conservation law couples
  offset-word discrepancy to accumulated +1 drift (bounded below iff drift
  bounded; D_N < 2 always); boundary hits force fully determined ladder
  excursions with a unique terminal exception, reducing the boundary-hit
  arm to returns of one explicit integer sequence to itself; unbounded
  drift forces non-summable class-occupancy fractions, i.e. critically
  slow divergence (liminf (log x_t)/t = 0); and the excursion exit pins
  the rotation intercept to an explicit point, so the deterministic half
  of the surviving obligation becomes a Diophantine question about
  ||M alpha|| for the single explicit irrational alpha, with the return
  pass-gaps forced up alpha's continued-fraction denominator ladder.
  H1-TENDING is exactly divergence (deficit = height gain) and carries no
  rate. Neither arm is closed: the named remaining instruments are an
  upper bound on hit pass-gaps, or an exclusion of critically slow
  divergent orbits.
tags: []
sources: []
status: open
created: 2026-07-31T18:15:00Z
updated: 2026-08-01T00:01:49Z
---

# spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/derivation|derivation]]: Candidate proofs D1–D6 and N1–N8: exact growth and scale laws; the L527 restatement in L577 block coordinates; the sound freed-arrival/freed-refill top-window NFA; the exact k=4 forbidden-factor theorem with exact exception set; the k=3..8 refinement census; the exact length-class/offset laws and the exact height-indexed window relation; the pinned realized mean and the mean-band wall; the Sturmian rotation identification with its deviation channel; the computed window-to-Sturmian convergence through length 12; the bounded-discrepancy ceiling; the exact lifted-phase engine with the +1 as nonnegative drift (N9); the realized short-factor bans with exact residual source sets (N10–N13, through-length-12 corollary); the uniform LP fence and the unconditional subshift ceiling (N14, N14.1); the theta-interior lemma and the exact one-per-class threshold discrepancy with the sharpened (G3) demand (N15); the exact discrepancy–drift conservation law with the unconditional `D_N < 2` (N16); the boundary excursion/entry laws and the return-set reduction theorem with its finite census (N17); the drift–occupancy equivalence and the two-regime dichotomy (N18); the three-arm composition with the rigid-rotation-lift form of the quiet arm (N19); the intercept-pinning master relation, gap sparsity, and the alpha-ladder consequence (N20); the critically-slow forcing on the drift arm and the rate-freeness of H1-TENDING (N21); the exact high-odd word count and residue pigeonhole (N22, N22.C); the occupancy–residue pincer emptying the drift arm (N23, N23\*) with uniform absolute drift/discrepancy constants (N23\*\*); the occupancy bootstrap and sublinear low-region occupation (N24, N24.1); the two-arm consequence cascade (N23.1). Author-recorded throughout.

[[spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/evidence/_index|evidence/]]: Exact standard-library checker for the carry-growth identity, scale
bounds, sound canonical top-window NFAs at k=3..8, their exact
determinized/minimized languages and simple-cycle means, realized
transition replay, schedule-conditioned calibration, and four
subprocess-isolated named mutation controls; plus eight
stdout-independent verifier legs (length classes, exact
offset criterion, exact height-indexed relation, through-12
forbidden factors, boundary-certified Sturmian comparison, realized
gap census, k=9..14 probe, boundary-return census with
conservation/occupancy predicates, exact-rational
intercept-pinning/master-relation checks).

***

**Status: open. Tier 0 — candidate proof awaiting independent
adversarial audit. The claim of record for this package is
[[spine_potential/L607_transducer_carry_sustainability/_index|L607]].
The claim of record for the occupancy-residue pincer package
(N22–N23\*\*, N23.1) is
[[spine_potential/L608_occupancy_residue_pincer/_index|L608]]; for the
occupancy bootstrap, lifetime density, and running maximum (N24, N24.1,
N24.2) it is
[[spine_potential/L609_lifetime_occupancy_density/_index|L609]]. This lead
remains the derivation home for all three.**

Put `ell(x)=len ⟨x⟩`. Along a positive shortcut orbit, let `O(t)` be the number of odd source times below `t`; enumerate the even passes and let `c_i in {1,2}` be their terminal carries. Set `delta_i=len ⟨c_i⟩ in {1,2}`. The candidate theorem is

```
ell(x_t) = ell(x_0) + O(t) - sum_{i<=E(t)} delta_i,

log_(3/2)(x) - log_(3/2)(2) <= ell(x) <= log_(3/2)(x)+1.
```

Therefore, in the kernel's eventually-always sense,

```
x_t -> infinity  iff  O(t)-sum delta_i -> infinity.
```

L527 is exactly the assertion that no positive integer orbit has both an H1-TENDING printed schedule (L577(E): `Q_r -> infinity` along pd anchors) and this terminal-carry deficit tending to infinity. In L577's block vocabulary, a block `(h_j,g_j)` earns `h_j` from its forced written word `1^{h_j}` and spends

```
S_j = sum_{i in the block's g_j even passes} delta_i;
```

at block endpoints the exact deficit is the finite initial constant plus `sum_j(h_j-S_j)`. This is an equivalence, never a reduction, and handles the pre-anchor initial segment as a finite constant.

## The machine-forced offset constraints

For `k>=3`, take as states all canonical AFS words of length exactly `k`. An even pass reads its top window with the carry arriving from the unseen lower tape. Free that carry over `{0,1,2}`; run the deterministic inverse main rule; delete its exact terminal `0^delta`, `delta in {1,2}`; freely refill `delta` letters from below; retain the edge exactly when the resulting top window is again canonical of length `k`. Every realized pass whose output has length at least `k` is an edge. Odd steps prepend the forced digit 1 at the LSD end and are top-window no-ops, so every divergent realized offset tail is an infinite path.

At `k=4` the states are exactly

```
{1012,0212,2212},
```

and the complete edge table is

```
1012 --2--> {1012,0212,2212}
0212 --1--> {1012}
0212 --2--> {1012,0212,2212}
2212 --1--> {1012}.
```

Thus the language is exactly the set of words avoiding `11`: terminal carry 1 cannot recur at consecutive even passes once the second pass's output has length at least four. For consecutive halvings the exception set, over all positive orbits, is exactly the run `4 -> 2 -> 1`; across intervening odd steps the height fence is genuinely needed — the terminal cycle `2 -> 1 -> 2` realizes consecutive offset-1 passes below length four (derivation N6). For the computed scales, the exact freed-NFA languages obey

```
L_8 proper-subset L_7 proper-subset L_6 = L_5 = L_4 proper-subset L_3,
```

with shortest separating words `121`, `12121`, and `11`; `L_3` is full. The core factor `11` persists at every `k=4,...,8`, but the whole language does not stabilize. Every scale cap is part of the statement: no claim is made beyond the exact computed ranges, except the hand-checkable k=4 theorem and N6's exact exception set.

At `k=8`, exhaustive exact construction and simple-cycle enumeration give every infinite path asymptotic mean label in `[5/3,7/4]`, both endpoints attained by machine paths, with edgewise rational potential certificates. That band is a property of the abstraction, not new information about realized orbits: the exact identities above pin every realized **divergent** orbit to

```
A_N = (1/N) sum_{i<N} delta_i -> log_(3/2)(2) = 1.709511...,
```

strictly inside `(5/3,7/4)` — so no mean-offset band, at any window scale, can contradict the deficit demand (derivation N4; divergence is the hypothesis, and is all the wall needs — a convergent orbit's mean is governed by its bounded tail instead, e.g. `A_N -> 1` on the terminal cycle). The forbidden-factor half is the half with realized content.

## The exact relation, the rotation, and the residual channel

The length function is the index of `n_1 = 1`, `n_{k+1} = ceil(3 n_k / 2)`, and the offset is the threshold test `delta = 1 iff x >= 2 n_{k-1}` (derivation N1/N2). This makes an exact height-indexed window relation `E_k` computable with no freed carry and no sampling; against it the freed NFA is confirmed sound with zero violations and strictly ghost-admitting at every probed scale (derivation N3). In the log coordinate the offset word is the Sturmian coding of the rotation by `alpha = 2 - log_(3/2)(2)`, exactly at the ideal class boundaries; the realized deviation from that rotation is the `ceil`-jitter `theta_k` (the route's Z-number data in this coordinate) plus the odd step's `O(1/x)` intercept drift (derivation N5). Computed through factor length 12: the exact relation's forbidden structure converges to the Sturmian language's — equality at window scales 13–14, heights `<= 300` (derivation N7) — and a Sturmian offset word has `|sum delta_i - N log_(3/2) 2| <= 1`, so the factor-forcing line has a (conditionally) proven ceiling: it cannot alone contradict the deficit demand (derivation N8). What survives as the open channel is cross-time coherence — which arriving-carry/refill sequences, equivalently which sequences of `theta`-exceptional sources, one evolving canonical bottom can sustain under the forced LSD writes `1^{h_j}`.

## The short-factor theorems and the subshift ceiling

The lifted phase `p = log_r(x/(M r^k))` of consecutive even sources obeys
an exact recurrence in which the map's `+1` is a nonnegative drift term
`d_i = log_r(1 + (1 - r^(-h_i))/y_i)`, and the class/threshold laws
(N1/N2) become two-sided phase inequalities consuming only
`0 <= theta_k <= 1` (derivation N9). This engine turns short-factor
exclusion into rational arithmetic: `121` is impossible with all three
outputs at height at least 10, with exact orbit-quantified source set
`{6, 10, 16, 24, 26, 40}`; `2222` and `2221222` are globally forbidden —
terminal cycle included; `1221221221` is impossible at all-output height
at least 14 with a complete 30-source residual; hence every realized
factor of length at most 12 at all-output height at least 14 is Sturmian
(derivation N10–N13). These are Z-free theorems at all heights — the
height-capped computed convergence (N7) is no longer the only access to
the through-12 stratum. One LP certificate uniformizes them: for each
word `w`, an exact gap `g(w) in Z + Z beta` decides Sturmian membership
(`g < 0`), reproduces every hand certificate (`r^g` equals each printed
constant), bans `w` at height `H` once `(1 + 1/n_H)^|w| <= r^(g(w))`, and
is floored by `G(m) = min_{k <= m} ||k beta|| > 0` — so every factor of
length up to an explicit `M(H) -> infinity` is Sturmian at output height
`H`, e.g. all lengths `<= 12` at `H = 17`, `<= 31` at `H = 24`
(derivation N14). Consequently, on any divergent orbit, every word
occurring infinitely often in the offset word is Sturmian — the
shift-limit set lies inside the Sturmian subshift, unconditionally — and with
the bounded-discrepancy identity (N8) this walls off the entire
factor-forcing pose family: no forbidden-factor statement, at any length
or window scale, exact or freed, can contradict the H1-TENDING deficit
demand (derivation N14.1). The jitter itself is pinned: `0 < theta_k < 1`
for every `k` (two exact 2-adic index laws on the boundary sequence), and
the realized threshold test disagrees with the ideal rotation test at
exactly one even source per length class — `x = 2 n_(k-1)`, the first two
being the terminal cycle's `2` and `4` (derivation N15). The (G3)
tail-coherence demand is thereby posed on an explicit thin set: can a
positive orbit hit `{2 n_(k-1) : k >= 2}` infinitely often, or accumulate
unbounded drift `sum d_i`? Neither exclusion is claimed — the
Borel-Cantelli route needs realized-phase equidistribution (the Z-number
wall), the deterministic route needs an intercept Diophantine property
that is not available. That open pair is the surviving channel, stated as
a proof obligation.

## The conservation law, the return-set reduction, and the intercept pinning

The thin-set demand now has exact structure on both arms. The phase
recurrence telescopes to a conservation law: offset-word discrepancy plus
accumulated `+1` drift equals a phase difference confined to an explicit
window of length at most 4, so `D_N = sum (delta_i - beta)` is bounded
below iff the drift `sum d_i` is bounded, and `D_N < 2` holds
unconditionally on every positive orbit (derivation N16). A boundary hit
`x = 2 n_(k-1)` lands on the boundary value itself and then climbs the
explicit ladder for exactly `v_2(n_(k-1) + 1)` rungs before halving off it
— `n_a = 2 n_b` has the unique solution `(a, b) = (2, 1)`, so the terminal
cycle is the sole excursion that stays — and an orbit can enter the
boundary set only through a thin source or by continuing a climb; hence,
on a divergent orbit, infinitely many thin hits are EQUIVALENT to a
boundary-seed tail revisiting `B = {n_j}` infinitely often, with hit
indices tending to infinity (derivation N17; the finite census over
`j <= 10000` shows every boundary-seeded nonterminal thin re-entry
descending in index, max re-entry index 12 — calibration, not proof).
Unbounded drift, by exact two-sided comparability `1/(3y) <= d < 3/y` and
the class sizes `s_k = ceil(n_k/2)`, is EQUIVALENT to non-summable
class-occupancy fractions `sum W_k/s_k = infinity`, which forces the
orbit to be critically slow — `x_t = O(t (log t)^2)` along a subsequence,
`liminf (log x_t)/t = 0` — so any divergent orbit with a positive lower
exponential growth rate sits in the quiet arm: bounded discrepancy, offset
word a rigid-rotation coding through a summable threshold perturbation
(derivation N18, N19, N21). On the boundary-hit arm the excursion exit
PINS the intercept: at an exit `x = n_a` the phase is
`log_r(1 - theta_a r^(-a)/M) in (-2 r^(-a)/(M ln r), 0)`, so between an
exit and the next hit the phase telescope becomes the exact congruence
`(m+1) alpha + G == tau~_a - tau_k (mod 1)` with both sides explicit and
`O(r^(-min(a,k)))` — the deterministic half of the recorded obligation
stops being about an unknown orbit intercept and becomes a statement about
`|| M alpha ||` for the explicit `alpha = 2 - log_(3/2) 2`: on a divergent
orbit with infinitely many hits and convergent drift,
`sum_l || M_l alpha || < infinity` over the exit-to-hit pass-gaps, forcing
the gaps up the continued-fraction denominator ladder of `alpha`
(`3, 7, 24, 31, 179, 389, 9126, 18641, ...`), iterated-exponentially under
any effective irrationality measure if the orbit grows exponentially
(derivation N20; the measure clause is a conditional result, no constant
asserted). H1 buys none of this a rate: the deficit is exactly the height
gain (`Delta(t) = ell_t - ell_0`, derivation N21.1), so H1-TENDING is
divergence and nothing more. What remains open is exactly one instrument
per arm — an upper bound on hit pass-gaps (a recurrence statement), or an
exclusion of critically slow divergent orbits — and neither is claimed;
the fences of N15 (Z-wall on equidistribution) bind unchanged, with the
intercept half of the old obligation now relaxed to the `alpha` form.

## The occupancy–residue pincer: the drift arm is empty

At candidate rung (tier 0), N19's arm 3 is EMPTY: no divergent positive
shortcut orbit has `sum_i d_i = infinity` (derivation N23, via the
occupancy–residue pincer N22 + N22.C — each length class counted both
positionally, by the Terras–Everett coefficient count against L601
cylinder residues, and integrally, by the one injective orbit's lifetime
capacity below `n_k^(49/50)`; the two counts pinch below N21's occupancy
bill). The count is unconditional per class: `V_k = #{t : ell(x_t) = k} <
s_k/k^2` for every `k >= 4000` on every divergent orbit, with no drift
hypothesis (N23\*). Uniform absolute constants follow: `sum_i d_i < 6001`
and `|D_N| < 6003` on every divergent orbit — the offset word of any
divergent orbit is a bounded-remainder sequence with absolute constants —
and the boundary-hit arm's gap-sparsity sum is effective,
`sum_l ||M_l alpha|| < 6033` (N23\*\*). The occupancy bootstrap sharpens
the count to `V_k < s_k (199/200)^k` for `k >= 4078`, so the lifetime
occupation of the region below `V` is `O(V^(1-eta))` with explicit
`eta > 1/81` — always quoted with its additive constant `n_4078` (N24,
N24.1). Scope fences: every statement is divergence-conditioned (the
terminal cycle witnesses why); critical slowness itself is NOT excluded —
a critically slow divergent orbit could still live in the boundary-hit
arm, which is untouched; H1 is consumed nowhere in the package. The (G3)
obligation is now the boundary-hit arm alone: an upper bound on
consecutive boundary-hit pass-gaps (the occupancy route to that bound is
closed by a named obstruction — lifetime budgets place nothing in time;
see the derivation's ghost-verdict section).

## The bridge package: the 2-adic twin is dead, and ascent is excluded at every bounded pass-gap

At candidate rung (tier 0), the excursion bridge — exit `n_a`, next thin hit
`2 n_b` after `m` even passes — obeys an exact joint law (derivation N25.1):
the L601 cylinder identity `2^{s+1} n_b = 3^o n_a + C(w)` with its residue
congruence, N20's phase congruence at hit height `b+1`, and the telescope
band `m <= a + o - b - 1 <= 2m`. The proposed second jaw is dead as a timing
instrument, and the walling brick is a theorem, not prose judgment: the
carry-only residue tree SATURATES — every `(m, o)` timing shape is realized
by exactly `binom(m+o-1, m-1)` residue classes mod `2^{m+o+1}`, each with
infinitely many integer witnesses and vanishing segment drift (N25.3), and
the endpoint filters that would prune the tree are verbatim the
boundary-return predicate itself (N25.4) — the same non-positional
integrality channel already fenced. The finite machine alone places nothing
in time; no ascent ban follows from residues.

What the bridge's SIZE side yields instead: the whole bridge collapses to one
exact rational ratio `F = K(m,D) u_b/u_a` with `K(m,D) = 2^{m+1} r^{-(D+1)}`
(N26.0 — N25.1's phase and size clauses are the fractional and integer
shadows of this single identity), whose two jaws (`1 <= F < 1/(1 -
(2^{m+1}-2)/n_a)`; `K > 1 - r^{-a}/M` universally; `K <= F` under ascent)
give every pass-gap an explicit finite ascent residual (N26.2). Maximizing
over all 501,500 pairs `m <= 1000` and replaying the residual exhaustively:
**no ascending thin hit exists at ANY height for ANY pass-gap `m <= 1000`**
(N26.3, candidate proof, computer-assisted finite residual) — orbit-free,
extending the census's sampled descent to all hypothetical bridges in that
range and subsuming the `m <= 2` exclusions N25.5/N25.6. Scope fences: this
is a LOWER bound on an ascending re-entry's pass-gap (`m > 1000`), never the
upper bound the (G3) obligation names — N20.2 pushes divergent-orbit
re-entry gaps up `alpha`'s denominator ladder, out of any fixed `m <= m_0`;
both residual bounds degrade exactly as `(m+1) alpha` nears an integer, and
no effective irrationality measure is asserted or consumed (the verified
ceiling `m_0 = 1000` is set by the crude drift bound `n_a > 2^{m+1}`, not by
`alpha`); saturation is carry-only, with unrelated integer seeds, never
endpoint-specific; the exact boundary endpoint filter remains open. Arm 1
survives, walled at the Z-wall question; this arm-2 package does not close
(G3).

## Lens record

- **Completion pair:** tape length is the archimedean scale; accepted terminal carry is the finite-completion datum. The exact length telescope transfers between them.
- **Transfer identities / carriers:** `N'_k=2N_k+c_k`, the accepting telescope, and `delta=len ⟨c⟩` are carried by `halving_realizer_correctness`; the append-1 law is carried by the route's printed bridge block; L577(E) carries H1's anchor form. This lead carries only their exact composition, the window theorems, and the length-class/rotation identifications.
- **Sign-site:** the `+1` is the forced LSD digit 1. It contributes exactly one unit of tape-length income per odd step, and it is what moves a value up one length class (the offset of the next even pass is the threshold test on where it lands). Those same bottom writes feed the future arriving carry; freeing that carry is exactly the information loss that prevents the NFA from being a kill.
- **Non-positional input:** the full composite consumes per-pass finite canonicity/integrality at the accept condition. The window relations retain finite canonical top windows but not the unseen bottom witnesses, so they do not enforce one coherent integral orbit across time. The exact test `x >= 2 n_{k-1}` is not positional; every positional approximation to it caps at a computed height range. The phase-engine theorems consume the same non-positional input in closed form — `0 <= theta_k <= 1` plus per-pass integrality — which is why the short-factor bans escape the computed height caps.
- **Ghost verdict:** the schedule-driven whole-tape process is faithful and ghost-opaque; the top-window abstractions are ghost-admitting. Their forbidden factors and cycle means are unconditional necessary constraints only. No factor-language-only conclusion is asserted to settle L527.
- **Twin/creature/covariance:** the restatement is an exact coordinate equivalence on the plus shortcut orbit. The finite window theorems make no sign or divergence claim, so no twin or creature transfer is asserted.

## Evidence and scope

`evidence/main.py` uses exact standard-library arithmetic. Q1 checks the growth telescope on every orbit step for all seeds `1..20000` (1,225,991 steps), with the named 27/703/26623 and deterministic banded corpus added for calibration. Q2 checks the exact C1 scale bounds, including equality at `x=1`; Q3 checks the derived height band without drawing a limit conclusion. Q4 independently rebuilds the top-window edge sets for k=3..8 and checks 3,193,745 realized transitions. Q5 determinizes/minimizes the exact NFAs, proves adjacent-language inclusions/equalities by finite product search, extracts forbidden factors, and exhausts simple cycles (1305 at k=8). Q6 records schedule-conditioned offset statistics and is explicitly `CALIBRATION_NOT_PROOF`.

Four subprocess-isolated mutations are exit-determining and each fails its named content predicate: deleting write-1 fails Q1; tightening the sharp scale bound fails Q2; deleting a window edge fails Q4; planting a false forbidden factor fails Q5. Full mode exits 0 only after all named predicates and mutation receipts pass. Six stdout-only verifier legs under `evidence/util/` (three further independent implementations) back N1–N8: length classes, the offset criterion, the exact relation with its through-12 forbidden factors, the artifact's `minimal_forbidden_through_12` fields, the boundary-certified Sturmian comparison, the realized gap-factor census, and the k=9..14 probe. Computation supports but does not replace D1–D5 and N1/N2/N4/N5/N6/N8's quantified proofs; D6/N3/N7's finite statements are computer-assisted and capped exactly at their computed scales and heights.

The N9–N15 package adds three exit-determining legs under `evidence/util/`, each with its own subprocess-isolated named mutation battery (fourteen mutations in all, each observed to rebuild its object, exit nonzero, and fail its predicate by name), plus a fourth-implementation binding check with no float in any exit-determining test: the phase-package leg (the exact `Fraction` phase identity on 25,000 consecutive even sources; the four certificates; the complete residual enumerations; the boundary-certified through-12 rotation computation; the exact-relation probe at `k = 6..20`, heights `<= 300`, computational evidence only), the method-disjoint LP leg (every comparison decided in `Z + Z beta` with no transcendental anywhere; the `G(m)`/`M(H)` tables exact with a declared `m < 60` search ceiling), and the threshold-discrepancy leg (classes 2..28 scanned whole; the theta-interior index laws checked exact to `k = 400`). The computer-assisted parts of N10–N13 are exactly the finite residual enumerations, complete by the proved source bounds.

The N16–N21 package adds two further exit-determining legs under
`evidence/util/`, each with its own subprocess-isolated named mutation
battery. `boundary_return_check.py` (predicates `A_*`, `B_*`, `C_*`:
the exponentiated exact-`Fraction` conservation identity, the climb/exit/
entry laws with the unique doubling exception checked to `j <= 12000`, the
drift-comparability and occupancy-grouping bounds, and the `j <= 10000`
boundary-return census with its descent statistics; mutations
`drop_plus_a/b/c` failing `A_CONSERVATION_EXACT`, `B_CLIMB_LAW`,
`C_DRIFT_COMPARABILITY` by name). `intercept_pinning_check.py`
(predicates `E0`–`E5` and `N21_DEFICIT_IDENTITY`: the exact `Fraction`
`M`-sandwich; both pinning strictness checks against it; the master
relation verified as the exact rational identity
`(x_(i')/x_i) r^(k_i - k_(i')) = (9/8)^m · prod (1 + (1 - r^(-h))/y) · r^n`
with `n = sum delta - 2m` computed from the offset word, 561 exit-to-hit
pairs, zero failures; the guard's automatic `k >= 3` scope via the exact
test `(9 M_hi / 8)^2 < 3/2`; per-orbit hit-height/exit-class distinctness;
the deficit-equals-height-gain identity on 13,870 prefixes; mutations
`drop_plus_e3`, `theta_zero`, `three_x_minus_one` failing
`E3_MASTER_RELATION_EXACT`, `E1_EXIT_PHASE_PINNED`,
`N21_DEFICIT_IDENTITY` by name). No logarithm and no floating comparison
enters any exit-determining test in either leg.

The N25–N26 package adds two further exit-determining legs under
`evidence/util/` with the same discipline (exact arithmetic only; six
subprocess-isolated named mutations in all, each rebuilding its object and
failing its predicate by name, including a positive control on the ascent
search): `bridge_residue_saturation.py` (the cylinder/schedule-residue tree
exhausted at `m <= 7, o <= 10` with bijection, injectivity, layer counts,
affine lift; the block-residue iff; the `m <= 2` certificates; the
`a <= 25000`, 64-pass descent census — computational evidence only) and
`bridge_ratio_ascent_exclusion.py` (the exact ratio identity on every
replayed bridge to `a <= 12000, m <= 64`; the jaws; the 501,500-pair
residual table; the `a <= 1719`, 1000-pass residual replay: 1,213 thin
hits, zero ascending). Full predicate inventories are in the derivation's
evidence section.

## Attribution and novelty

The density/stopping-time comparison behind the growth accounting is classical (Terras 1976; Everett 1977), including the usual odd-density threshold `log 2 / log 3` — the pinned realized mean `log_(3/2) 2` is that accounting in tape coordinates, and the Sturmian/three-distance facts cited in N5/N7 are classical theory of irrational rotations. The distinction here is the exact AFS tape identity whose expenditure is the explicit halving machine's terminal carry, the exact per-step threshold form of the offset law, and the identification of the machine's window hierarchy with finite approximations of one explicit rotation coding. The route's standing survey records no printed division-by-two edit characterization on `L_{3/2}`; the window automata and the exact relation are bespoke to this filed realization. Subject to independent literature audit, the claimed new content is the exact carry-coordinate composition, the k=4 forbidden recurrence with exact exception set, the exact height-indexed relation, and the computed convergence of its forbidden structure to the rotation coding. No stronger novelty claim is made. The uniform-fence mechanism of N14 (an exact linear-programming gap over `Z + Z beta` floored by `min_k ||k beta||`) is standard symbolic-dynamics technique; its target — realized offset words of Collatz orbits at height — has no published characterization, and the realized-side theorems N10–N15 remain novel to this decomposition. The conditional rate remark in N14 cites Baker-type effective irrationality measures generically; no constant is asserted or consumed. N14.1's subshift-ceiling argument is the classical finitely-many-low-passes device; its content here is the composition with the exact phase engine.

The best-approximation facts consumed by N20 (a distance `|| M alpha ||`
below `|| q_n alpha ||` forces `M >= q_(n+1)`) are the classical theory of
continued fractions; the computed partial quotients of `alpha` are
machine-verified best approximations, not a citation. N20's conditional
rate clause inherits N14's generic Baker-type citation discipline: no
constant asserted or consumed. What is claimed as new to this
decomposition is the exit-side pinning (the excursion resets the intercept
to an explicit point) and the resulting replacement of the recorded
intercept-Diophantine obligation by an `alpha`-Diophantine one; the
conservation law N16 is expressly a restatement of N9, and the descent
census is calibration only. The growth-rate reading of N21
(`liminf (log x_t)/t = 0` on the drift arm) is, per the route's standing
survey, not previously recorded on this route; no published-literature
novelty is asserted for it beyond that survey (the classical mean
accounting of Terras/Everett is credited above and is consistent with
both regimes).
