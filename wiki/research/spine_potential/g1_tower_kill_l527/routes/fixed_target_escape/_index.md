---
name: research/spine_potential/g1_tower_kill_l527/routes/fixed_target_escape
desc: |
  The per-V reformulation of the kill: H1 is 2-adic convergence of
  the pd-time trace to −1, so the kill is per-orbit infinitely-often
  escape from ONE fixed residue class per depth bound — factoring
  along the map's own gap list (Fork B, the pd-anchor fixed-target
  face, sufficient with zero bridge; Fork C, the sparse-excursion
  complement, gap g2's territory). Serves g1. Posed: the
  word-functional truncated system with integer realizability.
tags: []
sources: []
status: open
created: 2026-07-29T20:30:00Z
updated: 2026-10-07T21:17:57Z
---

# research/spine_potential/g1_tower_kill_l527/routes/fixed_target_escape

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

***

**Status: open route (tier-0 throughout). Serves gap g1 of
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_rate_path/_index|the
map of record]].**

## The reformulation (exact, zero bridge)

Depth `> V` at time k is exactly `x_k ∈ C_V := −1 + 2^{V+1}·Z_2` — the
fixed cylinder of T's 2-adic fixed point `−1`. So H1 per orbit is
2-adic convergence of the pd-time trace to `−1`, and the kill is: **for
every divergent positive T-orbit some depth bound V has infinitely many
pd times with `x_k ∉ C_V`** — per V, ONE fixed residue class, escaped
once per epoch. Quantifier honesty: convergence (tending), never
accumulation — the accumulation reading is the merely-unbounded overlap
([[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](iv) is the
analogous io/accumulation criterion, stated for the charter map at its
degenerate point `−1/3`, not for T at `−1`; vocabulary only).
Monotonicity makes the escape-witnessing V an up-set, so ONE absolute
`V_0` suffices for the whole kill (the uniform-V0 gift; larger V_0 is
weaker). Quantifier honesty: the kill itself is per-orbit
(∀orbit ∃V); the uniform form (∃V_0 ∀orbit) is STRONGER — the
gift is a license to AIM at the uniform form, whose proof would close
the kill; its failure would not refute the kill, and the converse
direction is not claimed. Face-free packaging (one line from THEOREM U,
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1):
`odd(3^d·m − 1) = x'` — next-depth `> V` iff the odd part lies in the one
class, uniformly in the gap; on the `g ≡ 1` face the target is the class
of `−1 = −3^0` in the `{±1}×⟨3⟩` address, and the demand pins
`d ≡ s(m) mod 2^V` with `s(m) = dlog_3(−1/m)`, one class at a FIXED
modulus, with the exact self-referential step law
`s' = −[dlog_3(odd(t)) + dlog_3(λ(t)/4)]`, `t = d − s`,
`λ(t) = (3^t − 1)/t` — the next target is the dlog of the current
tracking error. (Display convention: `λ(t)` is NOT an integer in
general — `t` can carry odd factors; the display is 2-adic. For even
`t`, LTE gives `v_2(3^t − 1) = 2 + v_2(t)`, so `λ(t)` has `v_2 = 2` and
`λ(t)/4` is a 2-adic unit whose `dlog_3` is defined.)

## The factorization along the map's gaps

**Fork B (this route's program): every divergent orbit has some V with
infinitely many pd ANCHORS of depth `<= V`.** Sufficient for the kill
with zero bridge (a pd anchor is a pd time; pd times recur — kernel row
on L527's card). Not necessary over the structural anchor-hop laws: the
record-margin separation schedules exhibit pd-anchor depths tending to
infinity while H1 fails by clearance collapse; they are abstract
schedules, not T-orbits, so on actual orbits necessity is open. The
complement — **Fork C: pd-anchor depths → ∞ with clearances not
tending** — forces inter-pd elapsed time
`>= (3·a_next − W)/2` infinitely often: sparse deep recurrences
separated by long excursions, exactly
[[theory/g1_tower/L427_recycling_funnel/_index|L427]](b)'s named territory (gap
g2's face). The kill's prosecution factors: Fork B is g1's fixed-target
face; Fork C's residue is assigned to g2, never silently absorbed.
Unconditioned-anchor variants are INCOMPARABLE with the kill over the
structural laws (both failure directions witnessed by the margin
schedules, again abstract schedules) — any candidate posed on
unconditioned anchors registers false progress.

## What is exact, and what the probe record localizes

The pinning and step law are probe-exact (12,785 dictionary + 3,699
step-law checks, mutation controls fired; pullback of pd times to pd
block anchors 3,622/3,622; the L577(E) criterion 3,929/3,929 on
exactly-computed pd sets — [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]],
proved, tier 1). The crude fixed-level instantiation of the escape
program is FALSIFIED: the exhaustive local `V = 3` pinned-chain graph
(states `(d mod 8, s mod 8, ε)`, consecutive-live transitions, exact
positional-pd inequalities on a 256-anchor window) carries a pinned
self-loop (`d ≡ s ≡ 4 mod 8`, `r = 3`, `q ≡ 21 mod 32`), and analogous
local survivors occupy every target state through `V = 8` (one
exceptional-rung witness plus one stable witness per state). The
survivor is NOT integer-realizable — a constant-depth-4 anchor return
would force `m·(2^5 − 3^4) = 1`, coefficient `−49` — which localizes the
missing ingredient exactly: **the program's obstruction must encode
intervening-hop composition and the burned-seed/integrality constraint
(the word functionals with their effective mismatch floors), not only
the fixed-level dlog state.** A bare fixed-level graph re-run reproduces
the self-loop family and decides nothing. Division of labor, exact: at
fixed V the demanded valuation is bounded and the Baker/Yu cap is
vacuous — the per-V kill is elementary-rigidity territory (LTE sparsity,
cofactor coprimality, burned-seed floors); Baker feeds the growing-rate
bar, a different work item. The naive per-V congruence sieve is dead
twice over (periodic filters cannot empty a residual lattice; the Z_2
realizer of the escape schedule sits inside every `C_V` at all its pd
times) — the proof must consume integrality/height.

## Posed sub-problem

Build the truncated pinned-chain system WITH the word: states carry the
burned-seed word-functional data (the walk is word-autonomous past the
burn horizon), transitions compose intervening non-pd hops exactly, and
the integer-realizability predicate (THEOREM U's coefficient equation
per composed word) prunes survivors. No pinned realizable cycle at some
level = an obstruction candidate to prove by LTE; realizable survivors =
the exact objects the cross-block rigidity must exclude. Done-condition
sketch: either a proved level obstruction (Fork B at that V_0 up to the
pd-window truncation, the one remaining bridge stated), or the survivor
census with its growth logged against the criticality reference.

## Lens

Completion pair: Z_2 addresses at a fixed per-V target against the R
height slot the escape MUST consume (the Z_2 counterexample above is
the proof). The `+1` enters at the run law (`v_2(x+1)` — no `+1`, no
cylinder at `−1`), the negated-Mersenne target stack `1 − 2^g`, and
`λ(t)/4`'s analytic correction. Fixed-per-V target with a height slot —
not a shrinking target (that lane's recorded reopening condition stands
unmet); no counting slack consumed anywhere (escape needs a theorem-shaped
exception per suffix, never density). The whole frame transports to
`3n + c` with pole `−c`; as a divergence-only statement it declares its
integrality consumption rather than claiming sign magic.

## Assessment

A challenge pass of record walked the cylinder identity, the up-set
step, Fork B's zero-bridge sufficiency, and `λ(t)`'s 2-adic coherence;
each holds, and the two page repairs above (quantifier honesty; the
`λ(t)/4` display convention) landed with it. The falsification honesty
on this page (the `V = 3` pinned self-loop; the survivor's
non-realizability with coefficient `−49`) is load-bearing — preserve it
verbatim in any revision.

**This route is the seed of a second end-to-end map** for L527 — a
genuinely distinct frame from
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_rate_path/_index|clearance_rate_path]]
(fixed-target 2-adic escape vs. financing rate); its factorization
section above is already map-shaped (Fork B = g1's fixed-target face,
Fork C assigned to g2). Writing it out in map form is the natural next
reconciliation step.

**Cross-pointer (the frozen stratum).** The one place per-hop L328 acts
(the frozen-hop crash on
[[research/g1_tower/bounded_recycling_exclusion_l579/leads/nonincreasing_bank_tail_exclusion/_index|the
non-increasing-bank lead]]) bounds frozen landings at
`d' < log2(1080) + 13.3·log2(d)`: frozen hops cannot supply the deep pd
returns Fork B hunts, so the survivor census may exclude `m' = m`
transitions a priori (three solution types on
`m <= 2000, g <= 64, d <= 400`).
