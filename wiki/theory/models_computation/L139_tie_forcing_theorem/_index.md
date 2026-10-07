---
name: theory/models_computation/L139_tie_forcing_theorem
desc: |
  L139 (tie-forcing theorem): every weakly T-monotone
  A: Z_{>=1} -> Q_{>=0} that is eventually per-residue polynomial
  (any modulus, any degrees) ties exactly, A(n) = A(n/2), on every
  edge of a realized halving cycle of classes == 0 mod W, with
  full-AP-tail instances n == 0 mod 8 carrying flat 2-adic data. No
  3-adic input, no strictness. Corollary S: no strictly T-monotone
  map is eventually per-residue polynomial. Proved; map: shortcut T.
tags: []
sources: []
id: L139
statement: |
  Let T be the shortcut map on Z_{>=1}: T(n) = n/2 for even n,
  (3n + 1)/2 for odd n. A map A: Z_{>=1} -> Q_{>=0} is weakly
  T-monotone if A(n) >= A(T(n)) for every n >= 2, and eventually
  per-residue polynomial if there are a modulus M >= 1, a threshold
  N0, and for each residue r mod M a polynomial P_r in Q[x] with
  A(n) = P_r(n) for all n >= N0 with n == r (mod M). For an even
  modulus P, a realized edge mod P is a pair (class s, one of the
  two image classes T sends s to), together with the infinite AP of
  members of s realizing it; the realized digraph mod P has the
  classes as vertices and these edges. THEOREM (tie-forcing): let
  A: Z_{>=1} -> Q_{>=0} be weakly T-monotone and eventually
  per-residue polynomial with modulus M. Put P = lcm(4, M) = W P'
  with W = 2^v (v >= 2) and P' odd. Then the realized digraph mod P
  contains a cycle of classes W b_0 -> W b_1 -> ... -> W b_{t-1} ->
  W b_0 with b_{i+1} = 2^{-1} b_i mod P', every edge of which
  consists of halving steps and is an eventual tie family of A: for
  every i and every sufficiently large instance n of the edge,
  A(n) = A(n/2), and the instances satisfy n == 0 (mod 2W) with
  W >= 4 — so n == 0 (mod 8), v_2(n+1) = 0 = v_2(n/2 + 1). In
  particular A(n) = A(n/2) holds on a full AP tail inside
  {n == 0 mod 8}. COROLLARY S (strict kill): no strictly T-monotone
  function Z_{>=1} -> Q_{>=0} (A(n) > A(T(n)) for all n >= 2) is
  eventually per-residue polynomial — any modulus, any degrees.
  COROLLARY MS: no macro-step certificate with values in Q_{>=0}
  (the MS class of L138) has an eventually per-residue-polynomial
  boundary trajectory. [map: shortcut T]
status: proved
tier: 0
depends_on: [L17, L18, L138]
created: 2026-07-23T17:30:00Z
updated: 2026-10-07T22:42:29Z
---

# theory/models_computation/L139_tie_forcing_theorem

[[theory/models_computation/_index|..]]

[[theory/models_computation/L139_tie_forcing_theorem/_proof|_proof]]: Proof of L139 (tie-forcing): degrees cannot survive the -1
self-loop of T, zero degree floods forward through the realized
digraph, an explicit CRT walk carries the flood from -1 into the
0-mod-W classes, and the halving cycles there (2 is invertible
mod the odd part) equalize the constants — forcing exact ties
with flat 2-adic data. With the corollaries S (strict kill) and
MS (no per-residue-polynomial MS boundary via L138).

[[theory/models_computation/L139_tie_forcing_theorem/evidence/_index|evidence/]]: Machine evidence for L139 (tie-forcing): the -1 self-loop, the
CRT walk, and the halving cycles with flat-v_2 witnesses on a
20-modulus grid (author-style plus attack-program moduli), the
weakness example A(n) = n [3 | n] to 10^6, the v_2-step facts
F1-F3 and key periodicity consumed by L140, and two mutation
probes (wrong CRT residue; 3n-1 sign swap). Exact integer
arithmetic; quick about 0.1 s, full about 1.2 s.

***

**Significance.** This is the load-bearing theorem of the MS
boundary cluster. The certificate-side layers reduce macro-step
questions to number theory —
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]
turns "MS certificate with boundary shape X" into "strictly
T-monotone map of shape X" — and this page is the number theory
that then decides the polynomial-shaped classes. Its mechanism is
deliberately minimal: no 3-adic structure, no primitive roots, no
value-injectivity along halving chains. That austerity is the
point, because value-injectivity is exactly what weak monotonicity
destroys (a weakly monotone map may be constant), and every prior
route through strictness dies there. The theorem instead locates
ties: any weakly T-monotone, eventually per-residue-polynomial map
must be exactly flat along the edges of a whole halving cycle of
residue classes, on full AP tails of instances whose 2-adic data is
trivial (n == 0 mod 8, v_2(n+1) = v_2(n/2+1) = 0). Corollary S
converts the located ties into the unconditional strict kill that
downstream pages consume:
[[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140]]
uses the flat-v_2 placement to empty
the lexicographic and v_2-keyed shapes (ties land precisely where a
v_2-built secondary cannot strictly drop),
[[theory/models_computation/L141_threshold_boundary_resolved/_index|L141]]
runs the kill
through its absorption lemma to empty the finite-bank threshold
shapes, and
[[theory/models_computation/L137_macro_step_cone/_index|L137]]'s
j%16 grid cell on D is decided by Corollary S through
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]
where its committed certificates carry no direct LP dual (the D' cell
by L138's D' corollary).

**Conventions.** The map convention is the shortcut map T
throughout. "Weakly/strictly T-monotone" and "eventually
per-residue polynomial" are exactly as in the statement; refining
the modulus (replacing M by a multiple) preserves the eventually
per-residue-polynomial form, each finer class inheriting the
polynomial of the coarser class containing it. Classes mod an even
modulus are pure-parity, which is what makes the realized digraph
well-defined; along every realized edge both n and T(n) tend to
infinity, so eventual per-residue values apply on a tail of every
edge.

**Scope.** The theorem and Corollary S are pure number theory: no
tag system, no machine class, no certificate layer appears in their
statements or proofs. Corollary MS is the one machine-facing
consequence and consumes
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]'s
localization (an MS certificate with values in Q_{>=0} restricts to
a strictly T-monotone boundary map). The conclusion is localized —
exact ties along one halving cycle — not a global rate collapse;
weakly T-monotone eventually per-residue-polynomial maps with
nonconstant classes exist (the evidence's example A(n) = n [3 | n]),
so tie location is the strongest available conclusion at this
hypothesis level, and it is what the downstream kills need.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the kill ladder's monotone flank this claim closes:
tie forcing empties the strictly T-monotone per-residue-polynomial
maps the macro-step grid reduces to]].

**How to verify.** Read [_proof.md](_proof.md); the proof is
self-contained elementary arithmetic (congruence classes,
polynomial growth, finite digraphs) and quantifies nothing by
computation. The machine evidence exercises every structural fact
the proof stands on, exactly: `python3 evidence/main.py` (full,
about 1.2 s) or `--quick` (about 0.1 s) — the -1 self-loop, the CRT
walk, the halving cycles with their witness 2-adic data on a
20-modulus grid (including seven moduli from the independent attack
program recorded at the doors), the weakness example, the v_2-step
facts F1-F3 and key periodicity consumed by
[[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140]],
and two mutation
probes (a wrong CRT residue and the 3n-1 sign swap are both
caught).

**Standing.** Proved (see [_proof.md](_proof.md)). The registry scoping for this
claim records dependence on
[[theory/models_computation/L17_tag_system_equivalence/_index|L17]] and
[[theory/models_computation/L18_regular_over_approximation/_index|L18]]; the theorem
and Corollary S use neither — they are self-contained elementary number theory,
and the recorded dependence is the context that makes Corollary MS meaningful
(the MS class is defined over L18's invariant language with L17's dictionary,
through [[theory/models_computation/L138_ms_localization_theorem/_index|L138]]). This
filing carries the tightened scoping: depends_on lists L17, L18, and L138, with
only Corollary MS load-bearing on any of them. The sign of the additive constant
enters the mechanism exactly once (the -1 self-loop, Step 1 of the proof); for
the 3n-1 rig's shortcut the self-loop sits at +1 and the identical argument runs
with +1 in place of -1 — the evidence's sign probe pins this. Author-recorded
at tier 0. An independent fresh-context refutation review is described here as
having re-derived the full proof by hand (the growth comparisons, the -1
self-loop degree kill's leading-coefficient
argument, the flood, the CRT walk induction), ran its own walkthrough on 29
moduli extending the committed 20-modulus grid (W up to 1024, odd parts up to
343), re-derived F1-F3 by hand with attainment witnesses and machine-checked
them to 10^6, audited Corollary S verbatim at every downstream consumption site
including the refinement-convention seam, and ran an original exhaustive LP
survivor search (empty at P = 4 and P = 8) plus a 3-divisibility consistency
probe on the weakness example, with zero findings on this claim's surfaces; no
report, grade or verification record of that review is retained in this
repository, so it warrants no tier, and the claim stands as author-recorded
until a record is filed under `evidence/verify/`. The prior
corpus recorded per-residue affine/polynomial impossibility results for strict
tag-step measures
([[theory/models_computation/L51_per_residue_affine_impossibility/_index|L51]],
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90]]) whose
conclusions overlap Corollary S at the boundary-trajectory level; nothing from
either is load-bearing here, and this proof's route (self-loop degree kill,
forward flood, CRT walk, cycle equalization) does not pass through their
machinery. An independent attack program against the theorem and Corollary S —
off-grid structural probes and a complete disjunct-enumeration LP search for a
strict per-residue-affine survivor — is recorded at the
[[research/models_computation/tie_forcing_theorem_l139/doors/refute_tie_forcing/_index|refute_tie_forcing]]
door; the naive strengthening "weak monotonicity forces all rates to zero" is
walled at the
[[research/models_computation/tie_forcing_theorem_l139/doors/collapse_all_rates/_index|collapse_all_rates]]
door by the weakness example. No Lean declaration exists for this claim in this
tree.

## Roadmap

- [x] Proved, self-contained elementary number theory (only
  Corollary MS consumes L138 and the tag-system context).
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject
  paths and date, an independent fresh-context reviewer's report with its
  restatement, attacks and verdict, and a grade by a grader distinct from author
  and reviewer; the review this card describes (full hand re-derivation, 29
  off-grid moduli, downstream Corollary S audits, zero findings) left none.
- [x] Evidence green in quick and full modes, including the v_2-step
  facts F1-F3 consumed by L140 and both mutation probes.
- [x] Attack program walled at
  [[research/models_computation/tie_forcing_theorem_l139/doors/refute_tie_forcing/_index|refute_tie_forcing]];
  the naive all-rates strengthening walled at
  [[research/models_computation/tie_forcing_theorem_l139/doors/collapse_all_rates/_index|collapse_all_rates]]
  by the machine-checked weakness example.

Closed on the mathematics — tie location is the strongest conclusion at
this hypothesis level, and both doors are walled; open only on standing,
where no verification record is filed.

## Research

Approaches and exploratory work concerning L139 are collected in
[[research/models_computation/tie_forcing_theorem_l139/_index|its research collection]].
