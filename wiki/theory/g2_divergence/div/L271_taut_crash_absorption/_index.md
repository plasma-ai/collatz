---
name: theory/g2_divergence/div/L271_taut_crash_absorption
desc: |
  L271 (taut-crash absorption / depth-uniform slack floor): exact
  crash tables -- odd n with v2(3n+c) = D form one class mod 2^{D+1},
  crash images the AP kappa_D + 6Z with kappa_D literally in {1,5},
  anti-aligned across signs; absorption at c = +1 under a certified
  basin bound V (2^32 and 2^40 machine-certified); contrapositive
  slack floor 3n+1 > V*2^D on basin-avoiding orbits; absorption FALSE
  at c = -1 for every V >= 5 (witness 7 -> 5), V_- = 3 maximal
  among odd bounds. Proved; map: T_c.
tags: []
sources: []
id: L271
statement: |
  Work with T_c(n) = (3n + c)/2^{v2(3n+c)} on odd n > 0, c in
  {+1, -1}, T = T_{+1}; D = v2(3n + c) is the pole depth of the odd
  step at n, and (3n + c)/2^D is its crash image (the next odd
  iterate). An orbit reaches 1 if some T_c-iterate equals 1;
  otherwise it is basin-avoiding. Call V >= 1 a certified basin
  bound at c if every odd u with 1 <= u <= V reaches 1 under T_c.
  Then for every D >= 1: (i) the odd n with v2(3n + c) = D form
  exactly one residue class n = n_D mod 2^{D+1}, where
  n_D = (2^D - c) * 3^{-1} mod 2^{D+1}, and
  m |-> (3(n_D + m 2^{D+1}) + c)/2^D = kappa_D + 6m is a bijection
  from m >= 0 onto the AP kappa_D + 6 Z_{>=0}, where
  kappa_D = (3 n_D + c)/2^D at the least positive member n_D lies
  literally in {1, 5}, with closed form: at c = +1, kappa_D = 5 for
  D odd and 1 for D even; at c = -1 anti-aligned, kappa_D = 1 for D
  odd and 5 for D even. (ii) Let V be a certified basin bound at
  c = +1: if n is odd, D = v2(3n + 1), and (3n + 1)/2^D <= V, then
  the T-orbit of n reaches 1. (iii) Contrapositively,
  depth-uniformly: every odd element n of a basin-avoiding T-orbit
  at c = +1 satisfies 3n + 1 > V * 2^D at D = v2(3n + 1);
  equivalently its crash-cell offset obeys m > (V - kappa_D)/6;
  equivalently, in integers, 3n >= V * 2^D. (iv) Part (i) holds
  verbatim at c = -1; part (ii) is FALSE at c = -1 for every
  V >= 5 -- the depth-2 taut visitor n = 7 has crash image 5, and
  {5, 7} is a T_{-1}-cycle, so 5 never reaches 1 -- while V_- = 3 is
  a certified basin bound at c = -1, maximal among odd bounds (every
  V >= 5 fails).
status: proved
tier: 0
lean: Collatz.L271.claim
depends_on: []
created: 2026-07-23T22:30:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/g2_divergence/div/L271_taut_crash_absorption

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L271_taut_crash_absorption/_proof|_proof]]: Complete self-contained proof of L271: 2-adic inversion for the
crash tables (i), the one-step pullback for absorption (ii),
tail-closure for the depth-uniform slack floor (iii), the witness
computation for the c = -1 falsification (iv), plus Corollary B
(cycle pricing, control stratum) and Corollary C (depth-indexed
floor comparison; kept content = LP row R3).

[[theory/g2_divergence/div/L271_taut_crash_absorption/evidence/_index|evidence/]]: Machine evidence for L271: crash tables across D <= 60 both signs
(exhaustive for D <= 14), the c = -1 witness chain and maximality
of V_- = 3, a fresh inductive-descent basin grounding, exact
recomputation of the two certified-sweep peak fingerprints, the
slack-floor form equivalences and Corollary C margins, Corollary B
cycle controls, and the row-form one-liner certificates. Exact
arithmetic only.

[[theory/g2_divergence/div/L271_taut_crash_absorption/row_form|row_form]]: The welded LP row form built on L271: the row set R1-R7, the three
assembly lemmas (wedge transport to 3x-1; basin-avoidance dichotomy
with min-anchored windows and exact masks; window corridor forms
with their parametric vacuity), and the honest record of the
28-LP assembly at c = +1 -- all FEASIBLE, no kill obtained.

***

**Significance.** This claim is the exact-rational, twin-falsifiable
ROW FORM behind the welded basin-avoidance LP program: (i) is the
complete 2-adic bookkeeping of pole depths (one residue class per
depth, crash images an explicit arithmetic progression with a
two-valued leading term), (iii) is the depth-coupled slack floor that
a basin-avoiding orbit must pay at every odd step (LP row R3), and
(iv) is the sign control that keeps every row honest -- the same
table machinery holds at c = -1 while absorption fails there by
witness, so any row derived from this page can be tested against the
(5, 7) twin cycle before it is relied on. The assembly of these rows
into window LPs, and the lemmas that make the assembly legal, are on
[row_form.md](row_form.md).

**Honesty: elementary by design.** Part (ii) is a one-step pullback
of "every odd iterate of a basin-avoiding orbit exceeds V", and part
(i) is 2-adic inversion. The value is the row form (depth-coupled,
exact-rational, twin-falsifiable), not depth of proof. Nothing here
is claimed from labels ({1, 5} sets, words, congruence classes); the
sign content of (iv) is the realized forward FATE of the taut crash
images (at c = +1 the taut image 5 satisfies 3*5 + 1 = 2^4 -> 1; at
c = -1 the taut cells ARE the twin cycles) and the SIZE of the
certifiable parameter V, never a label.

**Certified basin bounds (named constants; provenance).** V is a
parameter everywhere in the statement; the values this corpus
records as machine-certified are:

- c = +1: V = 2^32 (2147483647 odds swept, 0 failures, 0 undecided)
  and V = 2^40 (549755813887 odds, 0 failures, 0 undecided), by an
  inductive-descent sweep (every odd 3 <= u <= V has a T-iterate
  < u, which grounds "reaches 1" by strong induction from
  T(1) = 1) in overflow-guarded 128-bit C with fail-loud step caps
  and ascending certified-through watermarks, cross-checked in
  exact big-int arithmetic. Two exact excursion fingerprints of
  those sweeps are recomputed from scratch by `evidence/main.py`:
  the pre-halving peak of n = 1410123943, which the 2^32 sweep
  records as the maximal one below 2^32, is 7125885122794452160, and
  the 2^40 run's ledger peak is 400558740821250122033728 at
  n = 871673828443 (the script recomputes the two peaks, not their
  maximality).
- c = -1: V_- = 3, certified AND maximal among odd bounds -- the
  same sweep engine run to 2^24 fails descent exactly at n = 5 and
  n = 17 (the twin-cycle and 17-cycle minima), so every V >= 5 is
  uncertifiable; `evidence/main.py` re-certifies V_- = 3 directly.

External verification records (~2^71, literature) are cited as
nothing more than potential larger V inputs slotting into the same
parametric statements. The one recorded route to such an input is
cross-area:
[[research/g0_cycles/rc0_statement_l367/doors/h_2e74_purchase/_index|RC-0's
h_2e74_purchase door records a published, semantics-pinned floor raise
to 2^74 - 1]] whose G0 targets (the live odd-count singleton, the
m = 92 clearing threshold, the all-upper subclass through m = 98,
with the m = 94 spine duty as a rider) already motivate it -- the same
floor serves this claim, since a floor certified at 2^74 - 1 slots
here as a basin bound roughly 8x those records, and the semantics pin
that door demands (falls-below-start composing to converges-to-1
below the floor) is exactly the reaches-1 reading a certified basin
bound requires.

**Non-strengthening record.** Two corpus families were examined for
conjunction with (iii) and found non-strengthening, which is why
this claim carries no dependencies: the mu tables (registry rows
L224/L245) constrain q = 3 INTO-1 chains -- objects that reach 1 by
definition, domain-disjoint from basin-avoiding orbits, so no mu row
enters the basin-avoidance polytope; and the d1 valuation ladder
(registry row L108) lives on the class n = -1 mod 2^{K+1}, exactly
the c = +1 ghost-anchor class, whose value-floor content (the class
minimum 2^{K+1} - 1) is already the ghost row -- conjoining n > V
yields only forms entailed by the two rows jointly. The kept
non-entailed content is exactly row R3: 3n + 1 > V * 2^D at depths
D >= 2 (at D = 1 the depth-indexed floor is weaker than the trivial
floor n > V; the honest combined row is the maximum of the two --
exact comparison in [_proof.md](_proof.md), Corollary C).

**Disposition of the LP program: no kill obtained.** The row form was assembled
into 28 window LPs at c = +1 (V in {2^32, 2^40}, two assembly variants, orbit
types P/D, window sizes {16, 64, 256}, plus a closed cycle stratum) and every
one was FEASIBLE with an exact-rational ghost point -- the surviving ghost is
the constant-itinerary single-cell spiral of
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] shape (that claim is
why the survivor was recognized as the corpus's own S* ghost ray rather than new
structure), and its entire pricing reduces to floors this page already carries.
The twin gate was mechanical: the (5, 7) occupation point was verified
row-by-row on every c = -1 type-P LP before any c = +1 verdict was read, and no
wall violation occurred. The verdict record is
[[theory/g2_divergence/div/L278_welded_lp_feasibility_verdict/_index|L278]]. What
survives for successors is recorded as doors: the named next-row families, each
with its honest limitation and, where one was computed, its exact margin (the
BS-4 cadence door has none) -- two walled by the realization
argument
([[research/g2_divergence/div/taut_crash_absorption_l271/doors/run_cap_rows/_index|run_cap_rows]]
and
[[research/g2_divergence/div/taut_crash_absorption_l271/doors/occupation_refinements/_index|occupation_refinements]]:
occupation rows clean the ghost's representation but can never produce c = +1
infeasibility), one open, one dormant.

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained: 2-adic inversion for (i), the one-step pullback for
(ii), tail-closure for (iii), and the witness computation for (iv),
plus Corollaries B (cycle pricing -- control stratum) and C (the
depth-indexed floor comparison). `evidence/main.py` re-checks, in
exact integer/Fraction arithmetic: the crash tables across
D <= 60 both signs (exhaustive over full periods for D <= 14), the
AP image bijection, the c = -1 witness chain and the maximality of
V_- = 3, a fresh small-scale inductive-descent grounding, the two
sweep-peak fingerprints, the slack-floor comparisons, the Corollary
B control identities, and the one-integer-comparison certificates
that the row-form page consumes.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L271 as the row form of its basin-avoidance LP lane: exact crash
tables, the depth-uniform slack floor every avoiding orbit pays, and
the twin falsifier that keeps each row honest]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The declaration named in the `lean:` field,
`Collatz.L271.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded (tier 0). The
statement is parametric in V throughout -- nothing is claimed past
the certified watermarks quoted above, and the c = -1 parameter
V_- = 3 keeps the statement sign-honest.

The claim is recorded by its author (tier 0). This card describes a
fresh-context refutation review that ran a clause-by-clause silent-drift hunt
over all four parts, which came up empty, verified the E4 rider and the
V-certificate provenance faithfully carried with the honest no-sweep-rerun
disclosure, and matched the LP-program disposition to the old record;
re-derived the proof in full by hand (the 2-adic inversion with automatic
oddness, the kappa in {1, 5} forcing, the mod-3 closed form at both signs, the
one-step pullback and tail closure, the (5, 7) witness chain, and both
corollaries' exact arithmetic); found both evidence modes green with two
mutation probes convicting red, fast, and precisely; verified all four door
statuses against the record including run_cap's honest prose-judgment label;
and mounted an original five-leg attack -- crash tables by brute enumeration
(no inversion formula) over all odd n <= 2^22 at D <= 20 both signs, a c = -1
descent census to 2^20 with failures exactly {5, 17}, both sweep-peak
fingerprints recomputed independently, a fresh V = 2^20 descent certificate
with absorption verified on 178 constructed large-n cases plus the never-tested
prime V = 977, and the Corollary B cycle identity cross-checked against L172's
realization table -- that failed to refute the claim, with zero precision
findings. The review's harness is retained verbatim under
[[theory/g2_divergence/div/L271_taut_crash_absorption/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier.

## Roadmap

- [ ] Tier 1 needs a retained record under `evidence/verify/` of an
  independent fresh-context refutation review (subject paths and date,
  verdict) graded by a separate grader; the retained reviewer harness under
  `evidence/verify/` is a leg, not a report.
- [ ]
  [[research/g2_divergence/div/taut_crash_absorption_l271/doors/corridor_anchoring/_index|corridor_anchoring]]
  (open): the one recorded row shape that can kill, since it consumes
  whole-orbit structure.
- [ ]
  [[research/g2_divergence/div/taut_crash_absorption_l271/doors/bs4_cadence/_index|bs4_cadence]]
  (dormant): the BS-4 cadence instrument row, named only, necessary-only rider
  attached.
- [ ] The evidence page gives the rerun line as bare `python3 main.py` from
  the evidence folder. `main.py` imports the shared `tools` package, so that
  line runs only where the repository environment is active. Giving it as
  `uv run --no-sync python <path to main.py>` from the repository root, as
  L325's evidence page does, would close this.

**Next:**
1. Push
   [[research/g2_divergence/div/taut_crash_absorption_l271/doors/corridor_anchoring/_index|corridor_anchoring]]:
   a mechanism bringing the min-anchored corridor demand (first nonvacuous near
   w ~ 2^40.5 at V = 2^32) down to exactly-solvable window sizes.
2. Slot a larger certified basin bound into the parametric
   statement: the external ~2^71 verification records are cited as
   exactly such V inputs -- every row sharpens with V, and
   [[research/g0_cycles/rc0_statement_l367/doors/h_2e74_purchase/_index|RC-0's
   h_2e74_purchase door]] records the route to the next one, a floor
   raise to 2^74 - 1.
3. Develop
   [[research/g2_divergence/div/taut_crash_absorption_l271/doors/bs4_cadence/_index|bs4_cadence]]
   only as a schedule cutter: its satisfaction admits nothing, per the rider.

## Research

Approaches and exploratory work concerning L271 are collected in
[[research/g2_divergence/div/taut_crash_absorption_l271/_index|its research collection]].
