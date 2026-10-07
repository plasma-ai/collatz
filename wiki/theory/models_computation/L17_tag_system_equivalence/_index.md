---
name: theory/models_computation/L17_tag_system_equivalence
desc: |
  L17 (tag system equivalence): De Mol's 2-tag system D (P(a) = bc,
  P(b) = a, P(c) = aaa) run from a^n computes the shortcut map T
  segment-by-segment -- exact word inventories, n steps per even
  segment, n+1 per odd, halt word "a" -- and halts iff the T-orbit
  (equivalently the charter C-orbit) of n reaches 1. The area's
  bridge claim: dependents quantify over D-trajectories through this
  inventory. Proved; map: T native, C bridged.
tags: []
sources:
  - "De Mol, Tag systems and Collatz-like functions, Theoret. Comput. Sci. 390 (2008)"
id: L17
statement: |
  Conventions: a 2-tag system over an alphabet Sigma with production
  map P halts on any word of length < 2; otherwise one step sends w
  to w[2:] followed by P(w[0]) (delete the first two symbols, append
  the head symbol's production at the tail). D is the 2-tag system
  with Sigma = {a, b, c}, P(a) = bc, P(b) = a, P(c) = aaa; the
  integer n >= 1 is encoded as the word a^n. T is the shortcut map
  (T(n) = n/2 for even n, (3n+1)/2 for odd n); C is the charter map
  (C(n) = n/2 for even n, 3n+1 for odd n); seg(v) = v for even
  v >= 2 and v+1 for odd v >= 3. Claims: (i) for even n = 2m >= 2
  the run of D from a^n reaches a^(T(n)) = a^m in exactly n steps,
  with the word after k steps equal to a^(n-2k) (bc)^k for
  0 <= k <= m and (bc)^(m-k) a^k at step m+k for 0 <= k <= m, no
  halt and no pure-a word strictly inside the segment; (ii) for odd
  n = 2m+1 >= 3 the run reaches a^(T(n)) = a^(3m+2) in exactly n+1
  steps, with the word after k steps equal to a^(n-2k) (bc)^k for
  0 <= k <= m, then c (bc)^m at step m+1, then c (bc)^(m-k) a^(3k)
  at step m+1+k for 0 <= k <= m, then a^(3m+2) at step 2m+2, same
  side conditions; (iii) for every n >= 1, with n_0 = n and
  n_(j+1) = T(n_j): the run of D from a^n halts iff some n_j = 1,
  in which case the halting word is exactly "a", the pure-a words
  visited are exactly a^(n_0), ..., a^(n_r) in order (r minimal with
  n_r = 1), and the total step count is the sum of seg(n_j) over
  j < r; when no n_j = 1 the run is infinite; (iv) 1 is in the
  T-orbit of n iff 1 is in the C-orbit of n. Corollary: D halts from
  a^n iff the charter orbit of n reaches 1. [map: T computed
  natively by D; bridge to C in clause (iv)]
status: proved
tier: 0
lean: Collatz.L17.claim
depends_on: []
created: 2026-07-23T16:30:00Z
updated: 2026-10-07T22:41:48Z
---

# theory/models_computation/L17_tag_system_equivalence

[[theory/models_computation/_index|..]]

[[theory/models_computation/L17_tag_system_equivalence/_proof|_proof]]: Proof of L17 (tag system equivalence): per-phase inductions for
the even and odd segment inventories, segment composition with an
exhaustive halt-location analysis, and the T/C orbit interleaving
decomposition for the charter bridge.

[[theory/models_computation/L17_tag_system_equivalence/evidence/_index|evidence/]]: Machine evidence for L17: word-by-word inventory falsification
with phase-overlap consistency, endpoint drift hunt, composition
against exact T-orbits (halt word, observed checkpoints, exact
step counts), the charter-bridge interleaving decomposition on
full orbits, an independent-stepper cross-check on an exhaustive
word corpus, and mutation falsifiability of the harness.

***

**Significance.** This is the bridge between the Collatz maps and the
models-of-computation area: it exhibits the shortcut map T as a
step-counted 2-tag computation, exactly. Every claim in the area that
quantifies over D-trajectories -- step-closed languages, termination
measures, trajectory-forcing and impossibility results such as
L18, L41, and L51 -- consumes this inventory: the per-phase word lists of
(i)/(ii) are the raw material for reachability invariants, and the
exact step counts make "D halts from a^n" literally equivalent to the
charter conjecture at n. The direction of the bridge matters: D
natively implements T, not C -- the odd segment lands on
a^((3n+1)/2) without ever passing through a^(3n+1) -- and clause
(iv) is what transfers reaching-1 between the two conventions. Any
consumer that silently substitutes the shortcut map for the charter
map without citing (iv) is out of contract.

**Sharpness of the conventions.** The halting convention (halt iff
length < 2, delete-two-then-append otherwise) is part of the
statement: append-then-delete agrees with it on words of length >= 2
and differs only where the claim declares a halt. The encoding a^n
and the production table are pinned; the claim is about this D, not
about 2-tag systems generally.

**How to verify.** [_proof.md](_proof.md) is the complete argument:
per-phase inductions for (i) and (ii), segment composition with an
exhaustive halt-location analysis for (iii), and the orbit
interleaving decomposition for (iv), self-contained.
`evidence/main.py` rebuilds the claimed inventories and compares
every step of the actual run against them, hunts endpoint drift
beyond the inventory zone, replays composition against exact
T-orbits (halt word, checkpoint sequence, exact total step count),
checks the interleaving decomposition of (iv) on full orbits --
the bare iff would be vacuously true on any convergent range --
cross-checks two independent steppers on an exhaustive word corpus,
and proves the harness falsifiable by mutation (four perturbed
systems must and do break the inventory). Measured runtime ~0.7 s
(`--quick`), ~16 s (full).

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the tag-system lane this claim opens: every
D-trajectory dependent in the area quantifies through this bridge's
inventory]].

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md);
De Mol's three-symbol construction, parity displays and stated step counts
appear in section 2.1 of the held 22 October 2007 manuscript (PDF pp. 7-8).
The [[../library/de_mol_2008_tag_systems_collatz/theorem_2_1|page-located source account]]
records claims-checked provenance (source proofs not verified). It distinguishes
the printed name C from its own interpretation of the displayed outputs as
C-prime (= corpus T), and derives its n = 1 halt-endpoint qualification from
the source's length convention (PDF p. 2). Those identifications and endpoint
qualifications are interpretations, not additional printed theorem clauses.
That page's comparison of this attribution against all 17 pages of the held
file confirms this reading: the paper prints the construction, the displays and
the n / n+1 counts (pp. 7-8), but not the identification of the displayed
outputs with C-prime, not a halting convention applied to its T_C (whose
terminal condition it states as reaching the word alpha, p. 8), and not the
n = 1 case; those are this claim's own pinning, credited as such in Remark 1 of
the proof.
This is not a proof dependency: the exact word inventories, first arrivals
and composition are supplied by the self-contained argument here. Machine evidence green in
both modes. Author-recorded at tier 0. An independent fresh-context refutation
review is described here as having run its own raw 2-tag simulator
(list-plus-head-pointer semantics, distinct from the author engine)
word-by-word to n <= 2000 with per-step invariants, re-checked the composition
clause to n <= 1000 plus the classical flyers, and machine-checked the T/C
interleaving decomposition to n = 200,000 — ten times the page's range —
hand-deriving both directions of the iff, with the author proof matching at
all three declared joints and the statement carrying the old row without
deviation; no report, grade or verification record of that review is retained
in this repository, so it warrants no tier, and the claim stands as
author-recorded until a record is filed under `evidence/verify/`. The
refutation program run to ground against the claim is recorded at the
[[research/models_computation/tag_system_equivalence_l17/doors/refute_the_simulation/_index|refute_the_simulation]]
door. The kernel declaration `Collatz.L17.claim` described below exists and
passes the axiom audit; no independent whole-statement fidelity audit of it
is retained, so it does not raise the tier.

**Kernel surface.** The Lean triple `Collatz.L17.statement` /
`Collatz.L17.claim` (module
`Collatz.ModelsComputation.L17_TagSystemEquivalence`) renders the whole
statement as six named parts (`stepLaw`, `evenSegment`, `oddSegment`,
`composition`, `charterBridge`, `haltIffCharter`) and passes the axiom
audit on the standard trio. Rendering conventions, each licensed by the
statement's own text: the machine is rendered concretely (the
three-letter alphabet, the pinned production table, the
delete-two-append step returning `none` exactly on words of length
< 2, the run as an `Option`-valued iterate) with the Conventions
sentence certified against the rendering by the dedicated part
`stepLaw`; T and C are Core's `collatzT` and `collatzC`, and "1 is in
the orbit" is Core's `ReachesOne`; "reaches a^(T(n)) in exactly n
steps" is arrival at step n plus the stated side conditions (no halt
and no pure-a word strictly inside), which together force first
arrival; "the pure-a words visited are exactly a^(n_0), ..., a^(n_r)
in order" is the checkpoint inventory at the seg-sum boundary times
plus an exactness part (every pure-a configuration is one of the
checkpoints); "total step count" is the halting word a^1 carried at
the boundary-time sum with the run `none` strictly after. The fidelity
file pins the production table, the halting convention on concrete
words, both segment inventories and the full composition replayed on
concrete runs (n = 2, 3: pivot word, arrival words, seg-sum 24, halt
at 24, over at 25), and the two orbit conventions' step counts from
n = 7 (11 shortcut iterates vs 16 charter iterates to 1).

## Roadmap

- [x] Proved by the self-contained argument in
  [_proof.md](_proof.md) (De Mol's simulation re-derived in full for
  the exact inventory, conventions, and counts).
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  paths and the UTC date of the examination, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes (its own raw
  simulator, matched at all three declared joints, interleaving checked
  to n = 200,000) left none. Tier 2 would further need an independent
  whole-statement fidelity audit of `Collatz.L17.claim` with its own
  record and grade.
- [x] Machine evidence green in both modes, with mutation
  falsifiability of the harness.
- [x] Refutation program run to ground and walled at
  [[research/models_computation/tag_system_equivalence_l17/doors/refute_the_simulation/_index|refute_the_simulation]].
- [x] Kernel surface: `Collatz.L17.statement` / `Collatz.L17.claim`
  render the whole statement (six named parts: the certified
  conventions, both segment inventories with their side conditions,
  the composition with checkpoint exactness and the infinite branch,
  the charter bridge, the corollary), passing the axiom audit on the
  standard trio — the D-trajectory dependents (L18, L41, L51 — bare
  ids, interpretive context) have their bridge available in the
  kernel.

The area's bridge claim, consumed through its statement by the
D-trajectory dependents.

## Research

Approaches and exploratory work concerning L17 are collected in
[[research/models_computation/tag_system_equivalence_l17/_index|its research collection]].
