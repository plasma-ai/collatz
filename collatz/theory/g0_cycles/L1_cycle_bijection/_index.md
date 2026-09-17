---
name: theory/g0_cycles/L1_cycle_bijection
desc: |
  L1 (cycle bijection): explicit mutually inverse bijections between
  C-cycles (charter map) and T-cycles (shortcut map) on the positive
  integers, preserving odd elements exactly; trivial corresponds to
  trivial. Cycle exclusion and odd-element-count lower bounds
  transfer verbatim between the two conventions, while cycle lengths
  do not. Proved; map: C <-> shortcut T.
tags: []
sources: []
id: L1
statement: |
  Maps on the positive integers: charter map C(x) = x/2 for x even,
  3x + 1 for x odd; shortcut map T(x) = x/2 for x even, (3x+1)/2 for
  x odd. A cycle of a map is a finite nonempty set on which the map
  restricts to a cyclic permutation; the trivial cycles are
  {1, 4, 2} for C and {1, 2} for T. Define, for a C-cycle Gamma_C
  and a T-cycle Gamma_T: Phi(Gamma_C) := Gamma_C \ D with
  D := {3u + 1 : u in Gamma_C odd}, and Psi(Gamma_T) := Gamma_T
  union E with E := {3u + 1 : u in Gamma_T odd}. Then Phi maps
  C-cycles to T-cycles, Psi maps T-cycles to C-cycles, and they are
  mutually inverse bijections between the two sets of cycles.
  Corresponding cycles have exactly the same odd elements; a C-cycle
  of length p with w odd elements corresponds to a T-cycle of length
  p - w with the same w odd elements; the trivial cycles correspond.
  Consequently there are no nontrivial T-cycles on Z+ iff there are
  no nontrivial C-cycles on Z+, and any lower bound on the number of
  odd elements of a nontrivial cycle transfers verbatim between the
  two conventions. [map: C <-> shortcut T]
status: proved
tier: 2
lean: Collatz.L1.claim
depends_on: []
created: 2026-07-23T16:35:50Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L1_cycle_bijection

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1_cycle_bijection/_proof|_proof]]: Proof of L1 (cycle bijection) from the single fact that a map
restricted to its cycle has unique preimages inside the cycle.

[[theory/g0_cycles/L1_cycle_bijection/evidence/_index|evidence/]]: Machine evidence for L1: the Phi/Psi bridge verified on every
cycle found by exhaustive sweeps over positive and negative
starting ranges, plus structural and mutation checks.

***

**Significance.** This is the bridge that makes shortcut-map cycle exclusions
state charter-map conclusions. The whole cycle area works on the shortcut map
T, whose cycle equation
([[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]])
is the Diophantine engine; the charter conjecture is stated for C. The
bijection converts every T-side exclusion into a C-side exclusion verbatim,
and conversely. It also pins down exactly which quantities are
convention-independent: *odd-element counts* transfer unchanged (corresponding
cycles have identical odd elements), while *cycle lengths* differ (p versus
p - w). Bounds counted in odd elements -- such as the cycle-length floor of
[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4]], the
conditional cycle length floor -- therefore apply in both conventions
without translation, whereas any statement counted in total cycle length must
name its map. The literature states cycle bounds in both conventions; this
claim makes the distinction harmless for cycle exclusion.

**Kernel note.** The kernel form (the `lean:` declaration) packages:
Phi and Psi acting on cycles with odd-filter preservation and the length
arithmetic, the two round-trip identities, the trivial-cycle correspondences,
the nontrivial-exclusion equivalence, and the odd-count bound transfer, with
cycles as finite sets of naturals on which the map restricts to a cyclic
permutation. The cycle equation's kernel form
([[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]]) lives on the
integers via periodic points; chaining the two kernel statements requires a
bridging declaration identifying the two cycle encodings, which does not
exist in this tree -- recorded here so it is not forgotten.

**How to verify.** [_proof.md](_proof.md) is self-contained; the only tool is
that every element of a cycle has exactly one preimage inside the cycle.
`evidence/main.py` re-runs the bridge on every cycle it can find:
Psi-expansion and Phi-contraction round-trip on the trivial positive T-cycle
and on the three negative cycles (through -1, -5, -17; the construction is
map-generic and works verbatim on negative integers), exhaustive sweeps under
BOTH maps confirming these are the only T-cycles and the only C-cycles in the
searched ranges (with Phi bijecting the C-census onto the T-census directly),
odd-element and
length bookkeeping on each, and a mutation check that a corrupted insertion
rule is caught. Runtime is under a second (`--quick` and the full sweep
alike).

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md),
with green machine evidence. Holding at tier 2: an independent
fresh-context refutation campaign — an
independently rebuilt Phi/Psi pair censused over starts in [-60000, 60000]
(bijection, odd-set preservation, exact length arithmetic on all eight
known cycles of both signs), a 5n+1 cousin stress of the map-generic
mechanism, and the singleton and edge legs — failed to refute the claim;
and the declaration named in the `lean:` field exists in the Lean corpus,
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide), and renders the whole statement faithfully, confirmed by a
non-author statement audit. No record of that statement audit (revision,
scope, verdict) is retained in this repository; the tier rests on this
card's assertion until a record is filed under `evidence/verify/` or the
tier is revised.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the foundation stratum's map-convention anchor: the bridge
through which every shortcut-map exclusion states a charter-map
conclusion]].

## Roadmap

- [x] Proved by the self-contained argument in [_proof.md](_proof.md), with
  green machine evidence (the bridge re-run on every cycle found by
  exhaustive sweeps under both maps, plus mutation checks).
- [x] Tier 2: the kernel declaration `Collatz.L1.claim` passes the axiom
  audit and renders the whole statement faithfully (non-author statement
  audit); an independent fresh-context refutation campaign failed to refute.
  No record of that statement audit (revision, scope, verdict) is retained
  in this repository; the tier rests on this card's assertion until a
  record is filed under `evidence/verify/` or the tier is revised.
- [ ] Kernel-side bridge: a declaration identifying this claim's cycle
  encoding (finite sets) with the periodic-point encoding of
  [[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]], so the two kernel
  statements chain -- recorded in the kernel note above, absent from this
  tree.

**Next:**

1. Mint the L1/L2 encoding-bridge declaration in the Lean corpus -- the one
   missing link the kernel note records.
