---
name: theory/spine_potential/L26_schema_v1_reduction
desc: |
  L26 (schema v1 reduction): a schema-v1 certificate -- a finite,
  exactly-checkable list of residue-class window obligations for the
  gauged size potential, with verified base cases -- implies that
  every C-orbit reaches 1. The finite-obligation framework theorem.
  Proved; map: Syr -> C.
tags: []
sources: []
id: L26
statement: |
  A schema-v1 certificate consists of: a gauge depth tau >= 0; a
  table gamma of positive rationals on the odd residues mod 2^tau
  (read gamma as constantly 1 when tau = 0); a rational margin q
  with 0 < q < 1; and a finite list of classes (r_c, d_c) -- odd
  residues r_c mod 2^{d_c} -- with window lengths L_c >= 1, such
  that: (C1) the classes partition the odd integers; (C2) each
  class's first L_c Syracuse block valuations are class-determined,
  with total valuation s_c <= d_c - 1; (C3) d_c >= tau and
  d_c - s_c >= tau; (C4) the leading coefficient
  K_c = q * g_start(c) * 2^{s_c} - 3^{L_c} * g_end(c) is positive,
  where g_start(c), g_end(c) are the gamma values at the window's
  start and end residues mod 2^tau, with threshold
  N_c = max(1, ceil(rho_c * g_end(c) / K_c)); (C5) every odd n with
  1 < n < N** := max(max_c N_c, floor(gmax/gmin) + 1) has a
  Syr-orbit reaching 1, verified by direct finite computation. If a
  schema-v1 certificate exists, then for every n >= 1 the C-orbit
  of n reaches 1. [map: Syr -> C]
status: proved
tier: 0
lean: Collatz.L26.claim
depends_on: [L24, L25]
created: 2026-07-23T12:20:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L26_schema_v1_reduction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L26_schema_v1_reduction/_proof|_proof]]: Proof of L26 (schema v1 reduction): block algebra (B1)/(B2),
the certificate conditions, and the discretized-potential descent
argument instantiating L24.

[[theory/spine_potential/L26_schema_v1_reduction/evidence/_index|evidence/]]: Machine evidence for L26: block-algebra cross-checks over three
maps, a standalone exact-arithmetic certificate checker, threshold
exactness in both directions, stall-guard legs, and mutation
falsifiability.

***

**Significance.** This is the finite-obligation framework theorem for the
gauged size potential Phi(n) = n * gamma(n mod 2^tau): it converts a finite,
exactly-checkable certificate -- residue classes, window lengths, a
bounded-depth gauge, a rational margin, verified base cases -- into the full
charter conclusion. Every condition is decidable by exact integer and
rational arithmetic, so the certificate side is entirely mechanical; the
mathematics is concentrated here, verified once. The reduction pipeline
(discretize the rational potential, transfer descent, guard positivity,
instantiate [[theory/spine_potential/L24_windowed_descent_schema/_index|L24]],
finish through [[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]])
is a reusable template for richer certificate spaces.

**Honesty: the instance space of this schema is empty.**
[[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] proves that no
schema-v1 certificate exists for the potential family this schema is built
on -- the trailing-ones classes defeat every finite partition, window
choice, and bounded-depth gauge. The implication proved here is a theorem
regardless (a conditional with an unsatisfiable antecedent is still a
theorem, and the proof derives the conclusion from the certificate, never
from the conjecture); its standing value is threefold: the block algebra
(B1)/(B2) on the proof page, which
[[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] and
[[theory/spine_potential/L28_excursion_obstruction_105/_index|L28]] consume;
the reduction
template, reusable verbatim for certificate spaces with richer gauges or
stopping rules; and the precise schema definition that makes the emptiness
theorem [[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] possible
to state and prove at all.

**The base-case bound N** carries a stall guard.** (C5) demands base cases up to
max(max_c N_c, floor(gmax/gmin) + 1), not merely max_c N_c. The second term is
load-bearing: above it, Phi(n) >= n * gmin > gmax forces the discretized
potential to be positive, and without positivity the descent transfer yields no
strict decrease (see
[[research/spine_potential/schema_v1_reduction_l26/doors/psi_zero_stall/_index|the stall
door]]).

**How to verify.** [_proof.md](_proof.md) is self-contained given L24 and
L25: it proves the block determination and affine window facts (B1)/(B2),
defines the certificate exactly, and runs the descent argument.
`evidence/main.py` cross-checks (B1)/(B2) over three maps (3n+1, 3n-1,
5n+1) -- valuation sequences and landing residues both checked directly
against actual orbits -- implements the full certificate checker in exact
arithmetic
(recomputing windows from (B1), never assuming the certificate's own
claims), verifies threshold exactness in both directions, exercises the
stall guard, and proves the harness falsifiable by mutation.

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), and author-recorded at tier 0. An independent
fresh-context refutation review -- re-derivation of the proof against the
L24/L25 interfaces, block-algebra attacks on (B1)/(B2) including negative
lifts and dense exact-divisibility grids, forged certificates each
violating exactly one condition, exact-tie threshold and discretization
boundary probes, a stall-guard boundary check, and mutation tests of the
harness -- is described here as having failed to refute the claim; no
report, grade or verification record of that review is retained in this
repository, so it warrants no tier, and the claim stands as author-recorded
until a record is filed under `evidence/verify/`.

**Kernel surface.** The Lean triple `Collatz.L26.statement` /
`Collatz.L26.claim` (module `Collatz.SpinePotential.L26_SchemaV1Reduction`)
renders the whole statement in the equivalent universal form -- for every
gauge depth, gauge table, margin, and finite class list satisfying the data
shape and (C1)-(C5), the charter conclusion holds -- with the certificate
data as eight named parts (`gaugeTable`, `margin`, `classList`,
`partitionC1`, `windowsC2`, `gaugeLegibleC3`, `decreaseC4`, `baseCasesC5`),
and passes the axiom audit on the standard trio. Rendering conventions,
each licensed by the statement's own text: the "if a schema-v1 certificate
exists" reading is exhibited in the fidelity file as a definitional
consequence of the universal form; (C2)'s class-determined window data are
read off a computable (B1) iterator whose defining property -- on every
class member the iterator's valuations are the member's actual first-L_c
Syracuse block valuations, with the (B2) affine window identity -- is
certified against actual orbits; (C2)'s bound s_c <= d_c - 1 is rendered
literally, as the statement of record keeps it; the thresholds' ceiling and
the stall guard's floor are `Int.ceil`/`Int.floor` with `toNat` exact under
the shape conditions; "verified by direct finite computation" in (C5) is
the corpus evidence contract for exhibiting concrete certificates, not
additional mathematical content, so no Lean-side content corresponds to
it; the conclusion is Core's `CollatzConjectureC`, verbatim. The kernel
proof runs the proof page's route: the block algebra (B1)/(B2), the
discretized potential with its descent-transfer and positivity halves, the
(C4) obligation at threshold by cross-multiplication, and the L24
instantiation on the odd positives discharged through the Syracuse-side
certificate-transfer component of `Collatz.L25.claim` -- exactly the
prose's "Instantiating L24 ... L25 then gives the charter conclusion". The
kernel proof passes the axiom audit, but no independent whole-statement
fidelity audit of it is retained, so it does not raise the tier; the card
is author-recorded.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the certificate stratum's framework theorem: the
schema-v1 object whose block algebra and reduction template the
emptiness theorems consume]].

## Roadmap

Both doors walled, the card's standing value (the block algebra, the
reduction template, the precise schema definition) is delivered to its
consumers, and the kernel surface is landed; open only on standing, where
no verification record is filed.

- [x] Proved by the self-contained argument in [_proof.md](_proof.md).
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes left none.
  Tier 2 would further need an independent whole-statement fidelity audit
  of `Collatz.L26.claim` with its own record and grade.
- [x] Evidence green: the block algebra over three maps, the standalone
  exact-arithmetic certificate checker, threshold exactness in both
  directions, the stall guard, and mutation falsifiability.
- [x] Both doors walled:
  [[research/spine_potential/schema_v1_reduction_l26/doors/psi_zero_stall/_index|psi_zero_stall]]
  by (C5)'s N** term,
  [[research/spine_potential/schema_v1_reduction_l26/doors/threshold_slack/_index|threshold_slack]]
  by the two-directional (C4) equivalence.
- [x] The instance-space emptiness is disclosed on the card:
  [[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] proves no
  schema-v1 certificate exists; the implication stands as a theorem
  regardless.
- [x] Kernel surface: `Collatz.L26.statement` / `Collatz.L26.claim`
  render the whole statement (universal certificate form, eight named
  parts, the (B1) iterator's defining property certified against
  actual orbits in the fidelity file); the L24 instantiation is
  discharged through the Syracuse-side transfer component of
  `Collatz.L25.claim`, exactly the prose proof's route.

## Research

Approaches and exploratory work concerning L26 are collected in
[[research/spine_potential/schema_v1_reduction_l26/_index|its research collection]].
