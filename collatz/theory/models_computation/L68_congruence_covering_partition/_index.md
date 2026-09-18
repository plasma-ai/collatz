---
name: theory/models_computation/L68_congruence_covering_partition
desc: |
  L68 (congruence-covering partition): residues mod 2^k partition
  exactly into first-dip classes at the Beatty levels plus the
  never-dipped set ND_k, machine-certified to k <= 22/12/12 on the
  rigs (3,+1), (3,-1), (5,+1), with lattice DP to k = 40; the sign
  of b enters the partition SETS (numerics alone are b-blind) and
  layer 2: full rays for b = +1 (first-dip slack <= 1), ray
  covering failing on 1,755 finite pieces for (3,-1). Map: shortcut
  T_{m,b}, LSB-first fixed-length residue words.
tags: []
sources: []
id: L68
statement: |
  Fix the shortcut (T-form) map of odd step data (m, b), m odd,
  b odd: T_{m,b}(x) = x/2 for even x, (m x + b)/2 for odd x, and
  the three rigs (m, b) in {(3, +1), (3, -1), (5, +1)}. A residue
  class c mod 2^j has a well-defined odd-step count a_j (the
  parities of the first j T-steps agree across the class, by the
  affine identity T^j(c + t 2^j) = T^j(c) + t m^{a_j}); the class
  DIPS at level j iff 2^j > m^{a_j}, first-dips at j iff j is its
  least dip level, and is never-dipped through k iff it has no dip
  level j <= k. Encode classes c mod 2^k as words of EXACTLY k
  letters over {0, 1}, the LSB-first base-2 digits of c -- all 2^k
  words are in the domain (residues with leading zeros, NOT
  canonical integer encodings). THEN, per rig and per level k up to
  the horizon -- k <= 22 for (3, +1), k <= 12 for (3, -1) and
  (5, +1) -- the following are machine-certified: (P1) the residues
  mod 2^k partition exactly into the first-dip classes at levels
  j <= k and the never-dipped set ND_k, presented as fixed-length
  automata; (P2) the partition is exact by measure: the per-level
  class counts g(j) and the survivor count N(k) satisfy
  sum_{j <= k} g(j) 2^(k-j) + N(k) = 2^k as exact integers; (P3)
  the levels with g(j) > 0 are exactly the Beatty staircase
  {j : exists a >= 0 with 2^(j-1) <= m^a < 2^j} (finite-data, in
  range); (P4) N(k) and g(j) equal the output of an independent
  lattice DP over (level, odd-step count), which for m = 3 runs to
  k = 40 and reproduces the recorded survivor table -- including
  N3(19) = 14,990, N3(20) = 27,328, N3(21) = 46,611,
  N3(22) = 93,222 (enumeration-grade and automaton-grade
  CONFIRMATION of recorded values, not first computation) and
  N3(40) = 6,402,835,000 -- and the minimal ND_k automaton sizes
  are the exact sequence 3, 4, 5, 7, 10, 11, 15, 24, 25, 39, 40,
  74, 111, 112, 220, 322, 323, 582, 583, 1117, 1581, 1582
  (m = 3, k = 1..22). LAYER 2 (sign-consuming, member thresholds):
  writing T^j on a class as n -> (m^{a_j} n + rho_j)/2^j, for
  b = +1 every rho_j >= 0, so the members of a drift-dipped class
  that dip at its level form a full ray
  {n in the class : n >= threshold}; per FIRST-DIP class, evaluated
  at its first-dip level, the folded effective threshold satisfies
  lo(c) <= 1 with max exactly 1 (m = 3 to k <= 18, m = 5 to
  k <= 12; the max is attained exactly by the classes whose
  representative is a T^j fixed point). For (3, -1) ray covering
  FAILS on finite pieces (levels j with 2^j < m^{a_j} and
  rho_j < 0, where exactly the members 1 <= n <= U dip): the
  inventory is exactly 1,755 level-(j <= 12) piece entries, first
  witness at level 3, class 2 mod 8, U = 9. Layer 1 is identical
  for (3, +1) and (3, -1) per k <= 12 in its NUMERICS -- counts
  g(j) and N(k), staircase occupancy, and minimal automaton sizes
  -- but NOT as a set system: the partitions themselves differ from
  k = 2 on (residue 1 mod 4 first-dips at level 2 under (3, +1)
  and never dips through k = 12 under (3, -1); ND_2 already
  differs as a language, {'11'} vs {'10'}; the definitional
  classification disagrees on exactly 2 / 4 / 2048 residues at
  k = 2 / 3 / 12). The numeric invariance is a parity-word
  phenomenon -- the drift condition reads only a_j, and parity
  words biject with classes (L21) -- not a residue-level one; the
  sign of b enters the sets at layer 1 and the member thresholds
  at layer 2. [map: shortcut T_{m,b}; fixed-length LSB-first
  residue words, leading zeros included]
status: proved
tier: 0
depends_on: [L20, L21]
created: 2026-07-23T17:30:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L68_congruence_covering_partition

[[theory/models_computation/_index|..]]

[[theory/models_computation/L68_congruence_covering_partition/_proof|_proof]]: Proof of L68: well-definedness of the class data (affine step
identity), the exact partition of residues mod 2^k into first-dip
classes and ND_k, the staircase identity for nonempty first-dip
levels, the layer-2 ray/piece dichotomy from the sign of rho, and
the reduction of the per-k automaton and count content to the
machine checks the evidence re-establishes on every run.

[[theory/models_computation/L68_congruence_covering_partition/evidence/_index|evidence/]]: Machine evidence for L68: alive-class enumeration with exact
orbit data, recorded survivor tables and exact |ND_k|min,
staircase and partition arithmetic, definitional oracle to
k = 10, lattice DP to k = 40, layer-2 dichotomy (per-first-dip
lo sweep with T^j-fixed-point attainers, coverage sweep, 1,755
pieces), the set-level partition diff between the b signs
(2/4/2048 residues at k = 2/3/12), and mutation probes. Exact
integer arithmetic; quick ~0.1 s, full ~0.4 s.

***

**Significance.** This is the class-level presentation of the descent
frontier: it names, per modulus 2^k, exactly which congruence classes
are already forced to dip by class drift alone and which survive, and
it ships the survivor set as a minimal automaton with exact counts.
Two structural facts carry the weight. First, the partition layer's
NUMERICS are blind to the sign of b -- counts, staircase occupancy,
and minimal automaton sizes are identical for (3, +1) and (3, -1) --
so no coverage argument built from partition counts alone can
distinguish 3n+1 from 3n-1. The invariance is a parity-word fact,
not a residue fact: the drift condition reads only the odd-step
count a_j, and parity words biject with classes
([[theory/models_computation/L21_fixed_level_obstruction/_index|L21, whose
Terras-bijection convention and survivor tables this page consumes]]),
but a_j itself depends on b through the orbit parities, and the partitions
differ as set systems from k = 2 on (1 mod 4 separates the signs;
the evidence pins the exact diff counts). An argument consuming the
partition SETS can therefore see the sign; one consuming only the
counts cannot, and must consume the layer-2 member thresholds
(rho_j >= 0 for b = +1 gives full rays; rho_j < 0 instances for
b = -1 produce the finite-piece failures) or it proves too much.
Second, the survivor counts
tie the automaton presentation to the independently derived
obstruction ledger: the counts here cross-validate the survivor data
of L21 (and the b = +1 threshold-slack datum re-derives
[[theory/models_computation/L20_dk_exactly_regular/_index|the M_c in
{0, 1} boundary fact of L20]]) through a DP that shares no code or
representation with either. The dip condition depends on a class
only through its odd-step count, so survivors are counted by a
pure lattice walk -- that collapse from residue enumeration to a
two-parameter DP is what makes the k = 40 cross-check cheap and
exact.

**Conventions.** ND_k and the first-dip families are languages of
words of exactly k letters over {0, 1}: the LSB-first base-2 digits
of the residue c mod 2^k, leading zeros included. These are RESIDUE
encodings -- all 2^k words are in the domain, and no canonicity
restriction applies (unlike the canonical integer encodings of L67).
Automaton sizes are states of the minimal complete DFA (dead sink
included). Class language: a class dips when its drift forces every
sufficiently large member below itself within k steps; ND_k says
nothing beyond level k, and individual members of a never-dipped
class may still dip at horizons > k. All statements here are per
fixed k; observations across k carry the finite-data label.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the descent frontier this claim presents class-wise:
the partition layer whose sign split the area's coverage arguments
must respect]].

**How to verify.** Run `evidence/main.py` (`--quick` ~0.1 s;
default = full ~0.4 s measured). It expands alive classes
level-by-level carrying exact orbit values (asserting the affine
sibling identity against direct T-orbit simulation on every instance
with representative <= 2^14), rebuilds ND_k and its minimal sizes by
suffix-language hash-consing (cross-checked against generic Moore
minimization and exact path counts at k = 6), checks the partition
arithmetic and the Beatty staircase at every level, compares
membership against a definitional per-class drift oracle on all 2^k
residues (k <= 10), runs the independent lattice DP (m = 3 to
k = 40), sweeps ALL classes with exact (a_j, rho_j) for the layer-2
ray/piece dichotomy, sweeps every FIRST-DIP class at its first-dip
level for the statement's lo(c) <= 1 predicate (pinning the
T^j-fixed-point attainers and reconciling the sweep count with
sum g(j)), diffs the (3, +1)/(3, -1) partitions as set systems by a
definitional per-residue classifier (pinning the 2/4/2048 counts and
the 1 mod 4 witness), and runs two mutation-falsifiability legs. The
recorded N3/N5 survivor tables it pins are the data of L21.

**Standing.** The mathematical content is machine-certified structure at fixed
finite levels: what this page warrants is exactly what its evidence
re-establishes on every run -- the partition, the counts, the staircase, the
minimal automaton sizes, the DP agreement, and the layer-2 threshold dichotomy,
at the stated horizons. Author-recorded (tier 0): the retained verification
material is a reviewer harness -- the verifier's legs `l68.py` and `l68d.py`,
its automata toolkit `aut.py`, the gate wrapper `run.py`, its pinned
`expected_*.json` outputs and a provenance note -- kept verbatim under
[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/_index|evidence/verify/]]
as runnable legs without a report, grade or subject revision, so it confers no
tier. This card describes the fresh-context verification pass that produced it:
the pass REFUTED an earlier wording of this statement on two clauses while
confirming the load-bearing P1-P4 mathematics under its own legs: the layer-2
lo bound had been quantified over every drift-dipped class (false for m = 5 --
the class 80 mod 128 has per-level lo = 2; its member 208 is a T^7 fixed point
on the 5x+1 cycle), and layer 1 had been called IDENTICAL across the b signs
outright (false as a set system -- 1 mod 4 separates them). This page carries
the repairs -- the lo bound is per first-dip class, the layer-1 identity is
stated at the numeric level with the set-system difference pinned -- and the
two legs that found the defects are now permanent evidence legs. An earlier
attack had found the mathematics sound while refuting an ancillary novelty
clause (the N3(19)/N3(21)/N3(22) values were confirmations of an
already-recorded table, not new computations -- this page states them as such).
Both attacks are described on the
[[research/models_computation/congruence_covering_partition_l68/doors/refute_the_partition/_index|refute_the_partition]]
door as research narrative, not as verification records. The repaired statement
is described as re-verdicted NOT REFUTED by the same pass -- its
frozen-machinery attainer sweep matched the pinned attainer sets exactly
({(1,0), (2,1)} for m = 3, k <= 22; {(1,0), (5,1), (7,17), (7,13)} for m = 5,
k <= 12, legitimized by the statement's canonical-residue encoding under which
T(0) = 0), the numerics-scoped layer-1 clause matched its witnesses (the 1 mod
4 separator; ND_2 {'11'} vs {'10'}; set-system differences 2/4/2048 at
k = 2/3/12), the refinement counterexample (class 80 mod 128, member 208 on the
5x+1 cycle with 3*208 = rho_7 = 624) is recorded verbatim on _proof.md, and no
unqualified identity clause remains on any surface -- but no record of that
pass or its re-verdict (subject revision, scope, verdict, grade) is retained.
That attainer sweep is not among the retained legs: the layer-2 leg under
`evidence/verify/` is the all-class sweep whose pinned output records
lo_max = 2 for (5, +1), the result that refuted the earlier quantification;
the per-first-dip attainer check is author evidence, in `evidence/main.py`.
The ledger this card describes -- refuted at first landing, repaired, repair
not refuted -- is card and door prose, not a retained record. The proof of the
partition identity itself is elementary given the affine step identity (see
[_proof.md](_proof.md)); the per-k automaton and threshold content is finite
machine data, not a theorem quantified over k. No closed form is known for the
|ND_k|min growth (see the
[[research/models_computation/congruence_covering_partition_l68/doors/ndk_growth_law/_index|ndk_growth_law]]
door); the symbolic shelf holds the Ostrowski-automata line — [[library/hieronymi_terry_2014_ostrowski_addition_automata/_index|the Hieronymi-Terry adder]] and [[library/hieronymi_2021_decidability_sturmian_words/_index|the Sturmian decidability layer]] — as held inputs for that door, not grounding consumed by
this page. No Lean declaration exists for this claim in this tree.

## Roadmap

- [x] Machine-certified at the stated horizons (k <= 22/12/12, lattice
  DP to k = 40): the exact partition P1-P4, the layer-2 ray/piece
  dichotomy, and the numeric-vs-set-system sign split.
- [x] Author-recorded (tier 0) with a described adversarial ledger:
  refuted at first landing on two statement wordings, repaired, repair
  described as re-verdicted NOT REFUTED; the two refuting legs are
  permanent evidence legs and the second route is preserved runnable
  (a leg, not a record).
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review of the repaired
  statement naming its subject revision, paths and verdict, graded by
  a separate grader. The pass described in Standing has none; the
  retained verifier legs and gate wrapper are a leg, not a report.
- [x] The attack surface of both described attacks is cataloged and
  walled --
  [[research/models_computation/congruence_covering_partition_l68/doors/refute_the_partition/_index|refute_the_partition]]
  (research narrative, not a verification record).
- [ ] A growth law for the minimal ND_k automaton sizes --
  [[research/models_computation/congruence_covering_partition_l68/doors/ndk_growth_law/_index|ndk_growth_law]]
  (open; no closed form or asymptotic law is known).

**Next:**

1. Probe the near-stall law |ND_{k+1}|min = |ND_k|min + 1 at non-Beatty
   levels by an explicit state bijection-plus-one (the door's sketch
   (i)).
2. Transfer-matrix the alive trie quotient between Beatty levels, where
   the drift condition is frozen (sketch (ii)).

## Research

Approaches and exploratory work concerning L68 are collected in
[[research/models_computation/congruence_covering_partition_l68/_index|its research collection]].
