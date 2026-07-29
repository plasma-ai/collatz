---
name: spine_potential/L527_g1_tower_kill/routes/fixed_target_escape
desc: |
  The per-V reformulation of the kill: H1 is 2-adic convergence of
  the pd-time trace to −1, so the kill is per-orbit infinitely-often
  escape from ONE fixed residue class per depth bound — factoring
  along the map's own docket (Fork B, the pd-anchor fixed-target
  face, sufficient with zero bridge; Fork C, the sparse-excursion
  complement, gap g2's territory). Serves g1. Posed: the
  word-functional truncated system with integer realizability.
tags: []
sources: []
status: open
created: 2026-07-29T20:30:00Z
updated: 2026-07-29T20:30:00Z
---

# spine_potential/L527_g1_tower_kill/routes/fixed_target_escape

[[spine_potential/L527_g1_tower_kill/routes/_index|..]]

***

**Status: open route (tier-0 throughout). Serves gap g1 of
[[spine_potential/L527_g1_tower_kill/routes/clearance_rate_path/_index|the
map of record]].**

## The reformulation (exact, zero bridge)

Depth `> V` at time k is exactly `x_k ∈ C_V := −1 + 2^{V+1}·Z_2` — the
fixed cylinder of T's 2-adic fixed point `−1`. So H1 per orbit is
2-adic convergence of the pd-time trace to `−1`, and the kill is: **for
every divergent positive T-orbit some depth bound V has infinitely many
pd times with `x_k ∉ C_V`** — per V, ONE fixed residue class, escaped
once per epoch. Quantifier honesty: convergence (tending), never
accumulation — the accumulation reading is the merely-unbounded overlap
([[wall/foundations/L29_divergence_dichotomy/_index|L29]](iv) is the
io/accumulation statement for the full orbit; vocabulary only).
Monotonicity makes the escape-witnessing V an up-set, so ONE absolute
`V_0` suffices for the whole kill (the uniform-V0 gift; larger V_0 is
strictly weaker). Face-free packaging (one line from THEOREM U,
[[g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1):
`odd(3^d·m − 1) = x'` — next-depth `> V` iff the odd part lies in the one
class, uniformly in the gap; on the `g ≡ 1` face the target is the class
of `−1 = −3^0` in the `{±1}×⟨3⟩` address, and the demand pins
`d ≡ s(m) mod 2^V` with `s(m) = dlog_3(−1/m)`, one class at a FIXED
modulus, with the exact self-referential step law
`s' = −[dlog_3(odd(t)) + dlog_3(λ(t)/4)]`, `t = d − s`,
`λ(t) = (3^t − 1)/t` — the next target is the dlog of the current
tracking error.

## The factorization along the docket

**Fork B (this route's program): every divergent orbit has some V with
infinitely many pd ANCHORS of depth `<= V`.** Sufficient for the kill
with zero bridge (a pd anchor is a pd time; pd times recur — kernel row
on L527's card). NOT necessary: the record-margin separation schedules
exhibit pd-anchor depths tending to infinity while H1 fails by clearance
collapse. The complement — **Fork C: pd-anchor depths → ∞ with
clearances not tending** — forces inter-pd elapsed time
`>= (3·a_next − W)/2` infinitely often: sparse deep recurrences
separated by long excursions, exactly
[[g1_tower/L427_recycling_funnel/_index|L427]](b)'s named territory (gap
g2's face). The kill's prosecution factors: Fork B is g1's fixed-target
face; Fork C's residue is priced at g2, never silently absorbed.
Unconditioned-anchor variants are INCOMPARABLE with the kill (both
failure directions witnessed by the margin schedules) — any candidate
posed on unconditioned anchors registers false progress.

## What is exact, and what the probe record localizes

The pinning and step law are probe-exact (12,785 dictionary + 3,699
step-law checks, mutation controls fired; pullback of pd times to pd
block anchors 3,622/3,622; the L577(E) criterion 3,929/3,929 on
exactly-computed pd sets — [[g1_tower/L577_anchor_clearance_reduction/_index|L577]],
tier 0 read live). The crude fixed-level instantiation of the escape
program is FALSIFIED: the exhaustive local `V = 3` pinned-chain graph
(states `(d mod 8, s mod 8, ε)`, consecutive-live transitions, exact
positional-pd inequalities on a 256-anchor window) carries a pinned
self-loop (`d ≡ s ≡ 4 mod 8`, `r = 3`, `q ≡ 21 mod 32`), and analogous
local survivors occupy every target state through `V = 8` (one
exceptional-rung witness plus one stable witness per state). The
survivor is NOT integer-realizable — a constant-depth-4 anchor return
would force `m·(2^5 − 3^4) = 1`, coefficient `−49` — which localizes the
missing purchase exactly: **the program's obstruction must encode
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
pd-window truncation, the one remaining bridge priced), or the survivor
census with its growth logged against the criticality reference.

## Lens

Completion pair: Z_2 addresses at a fixed per-V target against the R
height slot the escape MUST consume (the Z_2 counterexample above is
the proof). The `+1` enters at the run law (`v_2(x+1)` — no `+1`, no
cylinder at `−1`), the negated-Mersenne target stack `1 − 2^g`, and
`λ(t)/4`'s analytic correction. Fixed-per-V target with a height slot —
not a shrinking target (that lane's recorded opt-in stands unmet); no
counting slack consumed anywhere (escape needs a theorem-shaped
exception per suffix, never density). The whole frame transports to
`3n + c` with pole `−c`; as a divergence-only statement it declares its
integrality consumption rather than claiming sign magic.
