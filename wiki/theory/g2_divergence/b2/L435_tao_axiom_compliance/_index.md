---
name: theory/g2_divergence/b2/L435_tao_axiom_compliance
desc: |
  L435 (Tao-axiom compliance): the per-member verdict table for the
  Tao-grade axioms Ax4/Ax5 of L433 -- genuine T, T_minus, and every
  j = 1 Level-M member with offset prime to 3 satisfy both as
  THEOREMS with tight constants (CRT); T_3 provably admits NO unit
  phase; j >= 2 mixed offsets fail Ax4 (two instances killed
  unconditionally per L436), with the all-unit-menu relaxation Ax4^M
  a theorem and [GAP-J2b] open; S* and S_W comply in full, the ghost
  concentrating in one box per depth. Proved.
tags: []
sources: []
id: L435
statement: |
  Setting: axioms Ax4 (3-adic phase, unit offset beta) and Ax5
  (joint boxes) with derived structure per L433; Level-M systems T_b
  (modulus 2^j, odd offsets b(r) over odd residues r mod 2^j, with
  (WD), and (Nd) for j >= 2) and T_minus per L33; the witness S*
  (genuine T plus ghost ray) per L34; the two-track witness S_W per
  L49. All shortcut normalization; s = id and pi = parity on
  arithmetic members; theta_m(n) := n mod 3^m under the canonical
  phase theta = id. Verdicts: (a) genuine T (j = 1, b = 1), T_minus
  (j = 1, b = -1), and every j = 1 Level-M member T_b with 3 not
  dividing b satisfy Ax4 as a THEOREM (theta = id, beta = b) and Ax5
  as a THEOREM in tight form: |count(w, c, N) - N 2^(-k) 3^(-m)| <= 3
  for ALL k, m, w, c, N -- O(1) slack, no range restriction. (b)
  every Level-M member (any j, any odd offsets) satisfies Ax5 in
  tight form with error <= 2^j + 1, all k and m, range-free. (c) T_3
  (j = 1, b = 3) admits NO pair (theta, beta) with unit beta -- Ax4
  is IMPOSSIBLE, as a theorem -- while Ax5 still holds in tight form
  via theta = id; the exclusion is principled: every odd step of T_3
  lands in 3 Z, and offset functionals with 3 | beta collapse into
  3 Z/3^m (L433 (L1c)). (d) j >= 2 mixed-offset Level-M systems fail
  Ax4 as stated: no single beta works through theta = id, and the
  j = 2 instance with offset menu (1, 5), and the map of the same
  form with menu (1, 7), which fails L33's (Nd) and so lies outside
  Level M, admit NO (theta, beta) whatsoever, exotic phases included
  (L436, finite certificates); the relaxation Ax4^M -- odd-branch rule
  theta(Tx) = (3 theta(x) + beta(x))/2 with beta(x) = b(x mod 2^j)
  read from a finite menu of UNIT offsets -- is a THEOREM
  (theta = id) for every Level-M system whose offsets are all prime
  to 3; under Ax4^M the composition algebra survives with offset
  sequences and stabilization survives verbatim, but the offset
  functionals become an inhomogeneous family indexed by offset
  words, for which no cited character-decay result exists
  ([GAP-J2b]). (e) S* satisfies BOTH axioms: on the N-part,
  theta = id, beta = 1 (theorem); on the ghost ray, theta is fiat
  equipment via theta(g_0) := 0 and the forced recursion
  theta(g_{i+1}) := (3 theta(g_i) + 1)/2, under which
  v3(theta(g_i) + 1) = i exactly -- the ghost phase converges to -1
  (the unique fixed point of X -> (3X + 1)/2 in Z_3) regardless of
  the seed; Ax5 holds with C4 = 13 for all k and m; and the ghosts
  with index i >= m all lie in the SINGLE box (1^k, -1 mod 3^m), so
  that box carries ghost excess >= (17/10) log2 N - 6 - m for all
  N >= 4. (f) S_W satisfies Ax4 as a THEOREM: theta = the index
  conjugacy (theta(5n) := n on the F-track, theta(g(n)) := n on the
  G-track), beta = 1, under which theta(T x) = T0(theta(x)) exactly;
  and Ax5 in tight form with error <= 7, all k and m, range-free.
  [map: verdicts about model systems in shortcut normalization --
  the Level-M family and T_minus per L33, S* per L34, S_W per L49;
  nothing here asserts anything about the charter map C]
status: proved
tier: 0
depends_on:
  - L433
  - L434
  - L436
  - L32
  - L33
  - L34
  - L49
created: 2026-07-23T22:55:00Z
updated: 2026-10-07T22:49:58Z
---

# theory/g2_divergence/b2/L435_tao_axiom_compliance

[[theory/g2_divergence/b2/_index|..]]

[[theory/g2_divergence/b2/L435_tao_axiom_compliance/_proof|_proof]]: Proof of L435 (Tao-axiom compliance): theta = id verification plus
CRT tight counting for the arithmetic members, cycle-plus-preimage
constraint propagation for the T_3 impossibility, the Ax4^M
relaxation theorem with its surviving algebra for mixed menus, the
forced ghost recursion with the C4 = 13 split count and the
envelope concentration bound for S*, and the index-conjugacy
verification with the two-population count split for S_W.

[[theory/g2_divergence/b2/L435_tao_axiom_compliance/evidence/_index|evidence/]]: Machine evidence for L435: exhaustive tight joint box counts for
genuine T, T_minus (error <= 3) and S_W (error <= 7) at sampled
(k, m); the theta = id evolution; the T_3 orbit facts; and the S*
ghost certificates -- forced phase v3 identity, box membership,
envelope, C4 = 13 slack, and the concentration floors -- all in
exact arithmetic.

***

**Significance.** The Tao-grade axioms of
[[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433]] are only worth
their weight if the systems that matter actually satisfy them; this
claim is the audit. The headline: every system the b2 atlas names
complies IN FULL -- genuine T, T_minus, the unit-offset Level-M
family, and above all the witnesses S* and S_W -- except two
principled exclusions where the failure is real degeneration, not
axiom artifact (T_3, whose odd branch genuinely destroys 3-adic
structure, and mixed-offset menus, where no single-offset phase can
exist). For the arithmetic members the axioms are theorems with O(1)
constants and no range restriction, far stronger than Ax4/Ax5
require -- exactly mirroring how Ax1-Ax3 relate to the Level-M family
via Lemma M on
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]]. The
witness verdicts feed the boundary capstone of the cluster: S*
satisfying the full Tao-grade set (verdict (e), with the single-box
concentration fact) is what turns "Tao's mechanism at class level"
into a no-go for divergence-set emptiness, and S_W (verdict (f), per
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]]) shows the same
at positive bad-set density with O(1) discrepancy.

**The two exclusions are the boundary of the axiom, drawn correctly.**
T_3's impossibility proof (a two-line constraint propagation around
the cycle {3, 6} and its odd preimage 1) shows the unit condition on
beta cuts exactly where the real degeneration sits --
[[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433]] (L1c)
already showed non-unit offsets collapse the residue law into
3 Z/3^m. For mixed offsets the same constraint-propagation idea,
industrialized as the decision procedure of
[[theory/g2_divergence/b2/L436_forced_phase_procedure/_index|L436]], kills
the two named j = 2 instances unconditionally; the general
classification is that claim's open door ([GAP-J2a']). The
relaxation Ax4^M recovers a true theorem for all-unit menus, and what
it does NOT recover is precisely quantified: the universal offset
functional becomes an inhomogeneous family, and character-sum decay
for that family is uncited and unproved -- the open door [GAP-J2b]
below, the exact missing piece for running Tao's mechanism on
mixed-offset systems (the import of
[[theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434]] covers only
constant-offset laws).

**Fiat versus theorem, tagged honestly.** Ax4 for S*'s ghost ray is
FIAT equipment: the axiom asks existence of a phase, and the ray --
acyclic, never merging with the N-part
([[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]) -- admits
one by fiat with exactly one 3-adic degree of freedom (the seed).
What is NOT fiat is the tail: the forced recursion drives
v3(theta(g_i) + 1) = i + v3(theta(g_0) + 1) whatever the seed, so
convergence of the ghost phase to -1 is rigid, and the single-box
concentration of verdict (e) is a structural fact about S*, not an
artifact of the chosen seed. By contrast S_W's phase is a THEOREM:
theta is constructed from the system's own defining data (the index
conjugacy), and Ax4 is the two defining equations read off exactly.

**Boundary significance of S_W, at provable strength.** S_W satisfies
the full Tao-grade set with tight constants while its bad set
contains the F-track (lower density >= 1/5,
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]]). The consistency
shape: log-almost-every F-point attains almost bounded values (Tao's
Theorem 1.3, arXiv 1909.03562, transported through the track conjugacy --
the capstone claim makes this precise), and every such dip bottoms
out at or above the planted floor 5 (F = 5 Z_{>=1} is T-invariant,
so no F-value is ever smaller) and never at 1; a dip below 15, if
one occurs, is a visit to the planted cycle, since the only F-values
below 15 are the cycle points 5 and 10. Whether the a.e.-guaranteed
dips REACH the cycle is NOT claimed: that statement is equivalent to
log-almost-every index reaching the trivial cycle -- open, strictly
stronger than the transported theorem. "Every F-orbit dips" is
likewise NOT claimed (read universally it is the full Collatz
conjecture on the index set). What the axioms fail to see is
attractor identity, exactly as with T_minus -- but now at positive
density with O(1) discrepancy.

**How to verify.** [_proof.md](_proof.md) proves each verdict
self-contained: the one-line theta = id verification and the CRT
tight count for (a)/(b), the cycle-plus-preimage propagation for
(c), the Ax4^M theorem and its surviving algebra for (d), the forced
ghost recursion, the C4 = 13 split count, and the envelope-based
concentration bound for (e), and the conjugacy verification with the
two-population count split for (f). `evidence/main.py`
machine-checks the load-bearing computations: exhaustive joint box
counts for T and T_minus (error <= 3) and S_W (error <= 7) at
sampled (k, m), the theta = id evolution for several offsets, the
T_3 orbit facts behind the impossibility, the ghost v3 identity, box
membership iff i >= m, stabilized value -1, the envelope and the
count bounds behind C4 = 13 and the concentration floor, and the S_W
conjugacy and track facts.

**Dependency roles.**
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32 supplies Fact
0a's bound log2 3 < 317/200, consumed by verdict (e)'s single-box
concentration floor with no new non-rational inputs, and owns the
Ax1--Ax3 class-A axioms the compliance analogy is anchored to]].

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L435 as the compliance sweep of its Tao-grade layer: the witness
menagerie sorted member by member against the new axioms]].

**Standing.** Proved by the self-contained arguments in
[_proof.md](_proof.md). Tags are
explicit throughout: theorem for arithmetic members and S_W, fiat
(existence) for S*'s ghost phase, impossibility theorems for T_3 and
the two mixed instances. The Ax5 tight proofs consume Lemma M Step 3
([[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]]), which
requires (Nd) for j >= 2 (automatic for j = 1) -- the
hypothesis is carried, not hidden. The one open item is [GAP-J2b],
recorded as a door. Author-recorded (tier 0): no report, grade or
verification record of an independent review of this claim is
retained in this repository, so no tier is warranted; every declared
premise but L32, L33 and L34 (L433, L434, L436, L49) is author-recorded
as well; L32, L33 and L34 read tier 1 on the refutation reviews filed
under their `evidence/verify/`. Described scrutiny, none of it with a retained
record (revision, scope, verdict, grade): an independent fresh-context
refutation review confirmed the filed verdict table faithful to the
record row for row with the supersession history correctly reflected
and the fiat-vs-theorem tags explicit, re-derived every constant by
hand (the CRT count with its declared safety margin, the T_3
propagation genuinely covering all phases, the ghost identity giving
v3 = i exactly, the envelope induction, the 200/117-to-17/10 floor
arithmetic, C4 = 13 exact at its N = 1 corner, and the S_W
two-population split), ran both evidence modes green with all three
mutation probes convicting fast, and mounted an original attack (an
all-N extremal sweep computing exact deviation extremes over every
N <= 20000 at three (k, m) pairs for genuine T, T_minus, and S_W by
the occurrence-walk method -- worst deviations 0.9999 and 1.9993,
landing just under the sharp one-class and two-population ceilings,
so the stated constants 3 and 7 hold with the declared headroom at
every single N; ghost certificates recomputed via exact rationals
through i = 59 and counts to 10^6 with certified log brackets; and
the Ax4^M algebra probed directly on the mixed (1, 7) menu over 400
orbits) that failed to refute the claim, with no substantive
precision findings. That review left only its sweep harness,
retained verbatim under
[[theory/g2_divergence/b2/L435_tao_axiom_compliance/evidence/verify/_index|evidence/verify/]]
as a reviewer leg without a report or grade; it confers no tier. One
linkage is recorded honestly: verdict (d)'s unconditional no-phase
kills for the two mixed menus rest on
[[theory/g2_divergence/b2/L436_forced_phase_procedure/_index|L436]]'s finite
certificates, so L436's standing -- author-recorded (tier 0), its
certificates exact and re-run by its evidence and its retained
reviewer harness -- carries them. On 2026-10-07 proof step (e4) was
corrected from placing each ghost with index i >= m in the box
(1^k, -1 mod 3^m) only at depth pairs with k <= i to placing it there
at every depth k, since ghost itineraries are all-ones ((e3)); that is
what the stated floor (17/10) log2 N - 6 - m needs when k > m, and the
statement is unchanged. On 2026-10-07 the proof's (d) was corrected to
name the (1, 7) menu as a map of Level-M form that fails L33's (Nd),
per L436, and so lies outside Level M. On 2026-10-07 the statement's
verdict (d) was corrected from counting the (1, 7) menu among the
j = 2 Level-M instances to naming it a map of the same form that fails
L33's (Nd) and so lies outside Level M (source: L33's (Nd) clause;
L436 Part II); its no-phase verdict is unchanged.

## Roadmap

The six delivered verdicts and the described scrutiny are folded into
the standing prose. The record still owed, then the door:

- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the
  subject revision and paths, an independent fresh-context reviewer's
  report with its restatement, attacks and verdict, and a grade by a
  grader distinct from author and reviewer; the review this card
  recounts as history left only its harness there, a leg, not a
  report.
- [ ] Prove character-sum decay for the inhomogeneous offset-word functionals of
  the Ax4^M relaxation ([GAP-J2b]) --
  [[research/g2_divergence/b2/tao_axiom_compliance_l435/doors/inhomogeneous_character_decay/_index|inhomogeneous_character_decay]].

**Next:**

1. Attack [GAP-J2b]: control the character sums of the
   offset-word-mixture law -- closing it extends the Tao-grade
   layer's reach to the full all-unit Level-M family; leaving it
   open costs the cluster's boundary claims nothing.

## Research

Approaches and exploratory work concerning L435 are collected in
[[research/g2_divergence/b2/tao_axiom_compliance_l435/_index|its research collection]].
