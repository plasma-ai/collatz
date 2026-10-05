---
name: theory/spine_potential/L62_t_gauge_capstone
desc: |
  L62 (t-gauge capstone): no schema-v2 certificate exists for
  n^alpha g(t(n)) under symbol-reading stopping rules -- global or
  class-adaptive, over any finite residue partition of any moduli,
  and over the admitted memoryless/uniform-family scopes. Mechanism:
  in-class expanding words plus a case dichotomy (never fires: L39's
  two-pronged kill, density prong L31-conditional; fires: outright
  (O2) violation on a realized window). Residual gaps stated on-page.
  Proved; map: Syr.
tags: []
sources: []
id: L62
statement: |
  t-gauge capstone. Let (P) be the schema-v2 potential family
  Phi(n) = n^alpha g(t(n)), alpha > 0 rational, g any gauge with
  inf g = g_min > 0. No valid schema-v2 certificate (in the sense of
  L38) for (P) exists in either scope:
  (I) GLOBAL RULES -- one symbol-reading rule S for all classes,
  paired with (I.a) a partition into finitely many residue classes
  of ANY moduli (2-power, odd, or mixed; Lemma B' + CRT), or (I.b)
  any admitted partition scope (K) including parametric families,
  whenever S is MEMORYLESS (its stop decision reads only the current
  block, e.g. the give-back rule) or the certificate's family-side
  firing data is uniform in the family parameter; and for
  history-reading S over parametric families carrying per-member
  firing bounds, the FIRING direction (case ii) still kills with no
  partition hypothesis at all.
  (II) CLASS-ADAPTIVE RULES -- per-class symbol-reading rules S_c
  paired with a partition into finitely many residue classes of ANY
  moduli (2-power moduli by the phase-cycle argument, arbitrary
  moduli by Lemma B').
  "No valid certificate" is two-pronged: every candidate either
  violates (O2) outright on an explicitly realized window (case ii),
  or carries a firing obligation (O1) whose finitely checkable
  bounded form is false at every bound and whose unbounded form is
  undischargeable from congruence or prefix-density data (case i,
  the L39 phrasing; the density prong conditionally on L31).
  Mechanism: every residue class hosts an in-class expanding word
  (Lemma A) and the rule's phase behavior on it splits into the two
  cases. This closes L39's route 1 (class-adaptive escape) for
  finite residue partitions of any moduli. Residual gaps, stated and
  not claimed: (1) class-adaptive rules over UNBOUNDED parametric
  families; (2) history-reading rules over parametric families
  carrying PER-MEMBER firing bounds (the never-firing direction;
  under L38's settled (O1) convention -- per-member finiteness
  discharged uniformly, no uniform bound demanded -- such bounds are
  admissible certificate data and the gap is genuine, not
  definitional). [map: Syr]
status: proved
tier: 0
depends_on: [L24, L26, L31, L37, L38, L39]
created: 2026-07-23T13:20:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L62_t_gauge_capstone

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L62_t_gauge_capstone/_proof|_proof]]: Proof of L62 (t-gauge capstone): periodic (v, t)-words and their
shadow cylinders (both directions of the cylinder fact), Lemma A
(an expanding word planted inside every residue class), the case
dichotomy with an explicit realization chain for the (O2)
violation, Lemma B' (single-orbit form for arbitrary moduli, with
the CRT planting note), and the gaps closed by name.

[[theory/spine_potential/L62_t_gauge_capstone/evidence/_index|evidence/]]: Machine evidence for L62: the Lemma A sweep with shadow
realization, exact case-ii window data on both recharge-cycle
words, case-i give-back silence, the distance-family member kill,
the CRT planting facts behind Lemma B', the scattered-rule
reachability witness, the density-window integer equivalence, the
tiling-bound repair witness, and mutation falsifiability legs.

***

**Significance.** L62 is the capstone of the t-gauge route: it closes
the schema-v2 program for every potential of the form
n^alpha g(t(n)) against every symbol-reading stopping rule over every
finite residue partition -- global or class-adaptive, any moduli --
and over the admitted family scopes listed in (I.b).
[[theory/spine_potential/L38_schema_v2_reduction/_index|L38]] built the
certificate schema and localized the arithmetic wall into its firing
obligation (O1);
[[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]] killed the
give-back rule on the finite-residue
fragment by negative-cycle shadows; L62 generalizes the shadow
mechanism from the two recharge cycles to an expanding word PLANTED
INSIDE EVERY RESIDUE CLASS (Lemma A), and pairs it with a case
dichotomy that leaves no symbol-reading rule standing: a rule either
goes silent at some reachable phase (case i -- L39's two-pronged
(O1) kill, now in every class) or fires around a closed phase cycle
whose window ratios multiply to the word's expansion (case ii -- an
outright (O2) violation on an explicitly realized integer window).
What survives the kill is stated on the page, by name: two residual
family gaps, and every potential or rule that reads more than the
t-symbol stream.

**Scope honesty.** The quantifier scope of the statement is exact and
load-bearing. (I.a)/(II) cover finite residue partitions of ANY
moduli -- the 2-power case by the effective phase-cycle argument, the
odd/mixed case by the single-orbit Lemma B' (2-adic shadow data never
pins an odd-modulus residue, so the pigeonhole step genuinely needs
the repair). (I.b) covers parametric families only under one of two
hypotheses: a memoryless rule, or family firing data uniform in the
parameter; and the firing direction alone (case ii) needs no
partition hypothesis whatsoever. The residual gaps (1) and (2) in the
statement are honest boundaries, not oversights: gap (2) turns on a
convention question in L38's (O1) -- (O2) carries an explicit
family-uniformity clause while (O1) does not, and exactly that
asymmetry is what a scattered-witness rule exploits (the evidence
realizes one: a rule firing from phase 0 yet dead at a reachable
nonzero phase). L38's settled reading (its _proof.md Remark 4) demands
per-member finiteness discharged uniformly and no uniform bound, so
per-member bounds are admissible certificate data and gap (2) is
genuine, not definitional. Potentials reading more than t (e.g.
positional or mixed 2-adic/3-adic statistics) and rules reading the
VALUE rather than symbols are outside (P)/(S) by definition and are
untouched -- they are the live design space after L62. The dichotomy
is sign-blind: every ingredient runs verbatim on the 3n-1 side, with
its positive cycles as shadow germs.

**How to verify.** Re-derive the statement against [_proof.md](_proof.md):
Lemma A (the in-class expanding-word construction), the cylinder fact
(both directions), the dichotomy theorem with its realization chain
(explicit witnesses above every threshold via the dip constant c_W),
Lemma B' with the CRT note, and the gaps-closed-by-name section. Then
run the machine legs: `python3 evidence/main.py --quick` (~0.1 s) or
in full mode (no flag, ~0.1 s; wider Lemma A sweep). The evidence
covers the Lemma A sweep with shadow realization, both case-ii demos
with exact window data, the case-i give-back silence, the
distance-family member kill, the CRT planting facts behind Lemma B',
the scattered-witness reachability probe, the density-window integer
equivalence, the tiling-bound repair witness, and mutation legs.

**Standing.** Proved; the proof is [_proof.md](_proof.md) and the
machine legs are green in both modes. Author-recorded at tier 0. An
independent fresh-context refutation review -- Lemma A rebuilt on
258 residue classes (every odd class mod 2 through 2^8 plus deep
specials, periods up to 113) with in-class shadow members realizing
whole periods at exact affine growth; the cylinder converse and its
tightness checked at 28,969 congruences over both signs, with a
control confirming the t-read hypothesis is load-bearing exactly for
its bits (v-sharing pairs with differing t-reads are incongruent at
the tight modulus); a dichotomy battery of 65 rule-configurations
(never-fire, fire-after-two, give-back, scattered, and
reachability-trap rules crossed with constant, 2^t, and adversarial
gauges at alpha in {1, 1/2, 3}) over 13 classes, every configuration
landing in exactly one case, 234 (O2) witnesses realized above
N* = 10^9 by direct Syracuse iteration, case-ii window ratios
multiplying exactly to the word's expansion with gauges telescoping
to 1, and the trap rule (firing at phase 0, dead at a reachable
nonzero phase) correctly landing case i; an
empirical-versus-symbolic case-assignment leg walking the windowing
along actual integer orbits and agreeing with the symbolic
assignment on every configuration; a class-adaptive mod-8
end-to-end run; and a tiling round on a deep-dip word
(c_W = 9/4096 < 1/R) where the dip-corrected bound holds exactly at
every offset and length while the naive whole-period bound fails
31,026 times, a padding gadget correctly rejected by the
admissibility checker (a blinded mutant accepts it -- the
biconditional is load-bearing), and CRT planting of 78 members into
odd and mixed moduli verified by direct iteration -- is described
here as having failed to refute the claim; no report, grade or
verification record of that review is retained in this repository, so
it warrants no tier, and the claim stands as author-recorded until a
record is filed under `evidence/verify/`. [_proof.md](_proof.md)
carries the domain remark at
-1 (t is undefined there; a -1-landing pair is forced equal, so the
cylinder converse never reads it). No Lean declaration for this
claim exists in this tree, and no tier is asserted on kernel
grounds. The claim consumes
[[theory/spine_potential/L37_vt_transition_structure/_index|L37]] (transition
constraints and landing classes),
[[theory/spine_potential/L38_schema_v2_reduction/_index|L38]] (the schema
under attack),
[[theory/spine_potential/L26_schema_v1_reduction/_index|L26]] (affine
window forms),
[[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]] (shadow
forcing and the two-pronged (O1) phrasing),
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]] (the
schema frame), and
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]]
only through the
case-i density prong it inherits from L39 (conditional there,
conditional here). The route-2 open question -- a genuinely new
pointwise exit bound discharging (O1) -- lives on L39's page and is
not resolved by L62; the doors record what was attacked and what
remains open.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the certificate stratum's capstone: the
impossibility that closes symbol-reading rules over every finite
residue partition, leaving the family gaps and the
more-than-symbols design space as the live directions]].

## Roadmap

- [x] Proved; the proof is [_proof.md](_proof.md) and the machine legs
  are green in both modes.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes (Lemma A
  rebuilt on 258 classes, a 65-configuration dichotomy battery, tiling
  and CRT planting attacks) left none.
- [x] L39's route 1 (class-adaptive escape) is closed for finite residue
  partitions of any moduli; the adversarial battery is preserved as evidence
  legs behind the walled
  [[research/spine_potential/t_gauge_capstone_l62/doors/refutation_probes/_index|refutation_probes]]
  door.
- [ ] Residual gap (1): class-adaptive rules over unbounded parametric families
  --
  [[research/spine_potential/t_gauge_capstone_l62/doors/adaptive_unbounded_families/_index|adaptive_unbounded_families]].
- [ ] Residual gap (2): history-reading global rules over families carrying
  per-member firing bounds --
  [[research/spine_potential/t_gauge_capstone_l62/doors/history_reading_bounded_families/_index|history_reading_bounded_families]].

**Next:**

1. Push the history-reading door: force the never-firing prong against
   per-member bounds B(k), or realize a scattered-witness certificate
   that survives -- the (O1)/(O2) family-uniformity asymmetry is the
   exact pressure point.
2. Push the adaptive-unbounded door: find a pinning mechanism replacing
   the finite pigeonhole when an unbounded family slices the shadows
   across ever-later classes.
3. Map the design space the kill leaves live: potentials reading more
   than the t-symbol stream and value-reading rules, outside (P)/(S)
   by definition and untouched by L62.

## Research

Approaches and exploratory work concerning L62 are collected in
[[research/spine_potential/t_gauge_capstone_l62/_index|its research collection]].
