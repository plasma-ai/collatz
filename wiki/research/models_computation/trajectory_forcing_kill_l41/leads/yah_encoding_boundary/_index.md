---
name: research/models_computation/trajectory_forcing_kill_l41/leads/yah_encoding_boundary
desc: |-
  Open lead: Yolcu-Aaronson-Heule's automated-Collatz program
  (JAR 2023; CADE-28 2021) SAT-searches interpretation classes
  among those L41's ladder empties -- additive weights, natural
  and arctic matrix interpretations -- but over mixed
  binary-ternary encodings, not L17's a^n, so the kills do
  not yet cover its search space. Either the kills transport (a
  published-search-futility fence for beyond_the_five_classes) or
  the mixed-base encoding escapes Lemma N -- a live door and a new
  L42-style rig.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/trajectory_forcing_kill_l41/leads/yah_encoding_boundary

[[research/models_computation/trajectory_forcing_kill_l41/leads/_index|..]]

***

**Status: open.**

**Where it points.** A published program -- Emre Yolcu, Scott
Aaronson, Marijn J. H. Heule, "An Automated Approach to the Collatz
Conjecture", Journal of Automated Reasoning 67, article 15 (2023);
conference version in Proc. CADE-28, LNCS 12699, Springer (2021),
pp. 468-484 -- searches for automated termination proofs of
Collatz-encoding rewriting systems using interpretation classes of
the shape
[[theory/models_computation/L41_trajectory_forcing_kill/_index|L41]]'s
kill ladder empties on the De Mol encoding -- linear/additive
weights, natural matrix interpretations, and arctic (max-plus)
matrix interpretations, the shapes of L41's (C1)/(C3)/(C4); the
ladder additionally empties (C2) compositional monotone algebras
and (C5) tropical, which the paper does not search. It reports
success on weakened variants (e.g. a Collatz variant proved
terminating via arctic interpretations found by SAT) and failure
on the full conjecture. L41's theorem says that failure is
NECESSARY for those classes over the D/a^n encoding, uniformly --
but the paper's mixed binary-ternary string encodings are not the
L17 encoding, so the corpus kills do not yet cover their search
space. The paper is tier-0 context: cited from print, unaudited
here; it is carded at
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu-Aaronson-Heule (2021/2023)]]
with
[[../library/yolcu_aaronson_heule_2021_automated_collatz/theorem_3_17|Theorem 3.17]]
(the termination equivalence),
[[../library/yolcu_aaronson_heule_2021_automated_collatz/theorem_3_10|Theorem 3.10]]
(no natural matrix interpretations for Zantema's unary system) and
[[../library/yolcu_aaronson_heule_2021_automated_collatz/theorem_4_10|Theorem 4.10]]
(the mod-8 residue classes) transcribed -- claims checked on the
arXiv v3 and CADE copies, no proof or SAT certificate verified --
and the card, not the citation above, is the full pointer.

**What it rests on.** On the corpus side, the kill ladder:
[[theory/models_computation/L41_trajectory_forcing_kill/_index|L41
empties the five per-step certificate classes -- additive weights,
compositional monotone algebras, standard matrix-N, arctic,
tropical -- on the De Mol encoding]], with
[[theory/models_computation/L43_affine_measure_unsat/_index|L43's exact
affine-cone UNSAT (the mod-2 instance)]],
[[theory/models_computation/L51_per_residue_affine_impossibility/_index|L51's
per-residue-affine impossibility (every finite modulus)]],
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90's
per-residue-polynomial lift (any degree, any modulus)]], and
[[theory/models_computation/L137_macro_step_cone/_index|L137's macro-step
cone UNSAT]] the affine/polynomial/macro-step rungs -- all posed
over
[[theory/models_computation/L17_tag_system_equivalence/_index|L17's tag
system D and unary encoding a^n, the encoding every kill
quantifies over]]. On the tooling side, the paper's SAT-driven
natural/arctic matrix-interpretation prover over string rewriting
is the nearest published genre to the tuple-mode nu2-native
termination prover
[[research/g0_cycles/marf_checker_benchmarks_l179/doors/nu2_native_termination/_index|L179's
nu2_native_termination door names as its owed positive lane]] --
string-mode rather than tuple-mode nu2-native. This lead is the
corpus's record of the encoding mismatch: outside L41's subtree
the paper is named on the pages the card lists (L568's
yah_termination_certificates route, L527's
termination_certificate_reading lead and L566's
certificate_class_strictness note; the corpus's other Aaronson is
Jon Aaronson, ergodic theory -- the Aaronson/Atkinson fences on
the spine),
[[research/models_computation/immortal_tag_configurations_l19/doors/novelty_against_the_literature/_index|L19's
novelty door still holds the tag-system immortality /
mortality-problem-tradition literature search open]], and the two
dormant door leads that presuppose exactly this SRS genre --
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/unexplored_leads_cycles/_index|L526's
depth-budget relative-termination ladder over the known 11-rule
string-rewriting system]] and
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_shallow_hover/_index|L528's
fuel-labeled dependency pairs with arctic search]] -- carry no
citation and record different connections. Both should read Nashida's
unrefereed 2026 arctic-barrier preprint first, which
[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/_index|the
yah_termination_certificates route records]]: on the eleven-rule
system T it claims that arctic interpretations over the naturals with
finite top-left entries, applied alone, make no progress in any
dimension, also in relative and dependency-pair form, with the
dependency-pair barrier holding after root labelling and full tiling
of widths 2 and 3 (that last part computer-assisted), and that
monotone natural-number matrix interpretations in the
Endrullis-Waldmann-Zantema form make none either. It leaves open rule
removal with integer arctic matrices and semantic labelling by general
finite models, and it does not cover polynomial interpretations.

**What it buys.** The models_computation fence inventory, by
dichotomy. Either the kills transport to the paper's encodings --
a citable published-search-futility fence, strengthening
[[research/models_computation/trajectory_forcing_kill_l41/doors/beyond_the_five_classes/_index|L41's
beyond_the_five_classes door, the open boundary of the five
kills]] -- or the mixed-base encoding escapes L41's Lemma-N
per-residue-affine trajectory forcing, naming a genuinely live
certificate door and a new rig for
[[theory/models_computation/L42_cousin_kill_rig/_index|L42's cousin-rig
family, the house genre for imported kill rigs with sign gates]].
Either verdict is citable inventory; the boundary stands undecided
on both sides.

**Upgrade condition.** Import the paper's rewriting systems as
rigs (the L42 genre), prove or refute that their
termination-certificate trajectories factor through
per-residue-affine/polynomial normal forms on encodings of n, and
file the verdict either as a kill-transport fence or as a new open
door. The paper's SAT-search harness doubles as a positive-control
battery for
[[theory/g0_cycles/L179_marf_checker_benchmarks/_index|L179's
exact-arithmetic certificate checker]].
