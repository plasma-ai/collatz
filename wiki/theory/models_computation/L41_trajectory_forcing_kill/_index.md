---
name: theory/models_computation/L41_trajectory_forcing_kill
desc: |
  L41 (trajectory forcing kill): any strictly step-decreasing
  measure for D on a step-closed set containing the encodings must
  decrease across every odd segment and along the 2^k chain, so its
  encoding trajectory n -> mu(a^n) is neither eventually monotone
  nondecreasing nor eventually periodic. Empties five certificate
  classes: additive weights, monotone algebras, standard matrix-N,
  arctic and tropical (via Lemma N plus L51). Proved; map: shortcut
  T via the L17 bridge.
tags: []
sources:
  - "Baccelli, Cohen, Olsder, Quadrat, Synchronization and Linearity, ch. 3 (max-plus cyclicity theorem)"
id: L41
statement: |
  Conventions: D, the encoding a^n, and the shortcut map T are as in
  L17 (map: T computed natively by D via the L17 bridge; all segment
  facts consumed are L17 (i) and (ii)). A termination measure for D
  on a set S of configurations closed under the tag step is a map
  mu: S -> W into a well-founded strict order (W, <) with
  mu(step(w)) < mu(w) for every w in S with |w| >= 2; t(n) = mu(a^n)
  (n >= 1) is its encoding trajectory. S is any step-closed set
  containing every encoding a^n, n >= 1 (the two instances that
  matter: the invariant R of L18, and the reachable set of the
  encodings). Claims: for every such mu, (I) for every odd n >= 3,
  mu(a^n) > mu(a^(T(n))) even though T(n) = (3n+1)/2 > n; hence t is
  not eventually monotone nondecreasing; (II) for every k >= 1,
  mu(a^(2^k)) > mu(a^(2^(k-1))); hence t takes infinitely many
  distinct values on every tail of the 2^k chain and is not
  eventually periodic. Corollaries: no termination measure for D on
  S lies in any of: (C1) additive letter weights mu(w) = sum of
  wt(x) over letters x of w, wt: {a,b,c} -> N; (C2) compositional
  monotone algebras mu(w) = f_(w_1)(...(f_(w_k)(e))...) with each
  f_x: N -> N strictly increasing, e in N, or the mirror-composed
  variant; (C3) standard-form natural matrix interpretations
  mu(w) = (M_(w_1) ... M_(w_k) v)[1], M_x in N^(d x d) with
  M_x[1,1] >= 1, v in N^d, any dimension d; (C4) arctic naturals
  mu(w) = u ox M_(w_1) ox ... ox M_(w_k) ox v over
  (N u {-oo}, max, +), any dimension, values on nonempty words in N;
  (C5) tropical naturals, the same shape over (N u {+oo}, min, +).
  The (C4)/(C5) kills factor through Lemma N (on _proof.md): every
  finite arctic one-letter trajectory is eventually per-residue
  affine with rates among the cycle means, hence nonnegative
  rationals; L51 then excludes all eventually per-residue-affine
  encoding trajectories with values in Q_{>=0}.
status: proved
tier: 0
depends_on:
  - L17
  - L51
created: 2026-07-23T17:05:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/L41_trajectory_forcing_kill

[[theory/models_computation/_index|..]]

[[theory/models_computation/L41_trajectory_forcing_kill/_proof|_proof]]: Proof of L41 (trajectory forcing kill): the two forcing clauses
from the L17 segment inventories, the kills of the additive,
compositional, and standard-form matrix classes by forced
monotonicity, Lemma N (the per-residue normal form for arctic
one-letter trajectories, reducible case included, with the dim-3
sharpness witness), and the arctic/tropical kill by composing
Lemma N with L51.

[[theory/models_computation/L41_trajectory_forcing_kill/evidence/_index|evidence/]]: Machine checks for L41: segment facts with a mutation control, the
forced strict-decrease failures on sampled (C1)-(C3) members, the
(C4) dichotomy on single-rate arctic samples, Lemma-N per-residue
form detection with the pinned dim-3 witness, and the
rate-propagation arithmetic. Exact integers, deterministic;
~0.1 s --quick, ~0.4 s full.

***

## Significance

Existence of a termination measure for D on S is equivalent to
termination of D on S (forward: an infinite run would give infinite
descent; backward: map each word to its remaining step count), so the
content here is not existence but shape: (I) and (II) constrain the
encoding trajectory of every candidate measure at once, before any
class is chosen. The consequences split cleanly. Magnitude-only
measures are dead: by (I) the trajectory must dip across the growth
of every odd segment, so it cannot be eventually monotone.
Modularity-only measures are dead: by (II) the trajectory must
descend forever along mere repeated halving, so it cannot be
eventually periodic. A surviving measure must mix magnitude with
2-adic or structural information. The five corollary classes are the
standard certificate families of termination proving adapted to this
word setting, and all five are empty relative to S -- for (C1)
strictly stronger than the global kill in L19, whose immortal cycles
lie outside R.

The exact residual gap is part of the claim's value: any Collatz
monovariant presented through this encoding has a trajectory that is
simultaneously not eventually monotone, not eventually periodic, and
strictly decreasing along every segment chain. The minimal syntactic
family not excluded here is the per-shape affine family with
coefficients keyed on residues (killed for every finite modulus by
L51, and in the mod-2 instance by
[[theory/models_computation/L43_affine_measure_unsat/_index|L43]]'s
exact cone computation);
matrix-shaped measures without the standard-form convention
(permutation blocks realize exactly the mod-p refinements) and
non-per-step schemes (macro-step measures on T-segments, RFC-style
orders, match-bound certificates) are outside the statement -- see
the doors.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the termination-certificate kill ladder this claim
opens: trajectory forcing ahead of any class choice, with the
affine and polynomial rungs built on it]].

## How to verify

Re-derive (I) and (II) from
[[theory/models_computation/L17_tag_system_equivalence/_index|the L17
segment inventories, the only proof-level input to the two forcing
clauses]]: each is a
one-paragraph transitivity argument over an explicit segment. Check
Lemma N's proof on _proof.md against the max-plus cyclicity theorem it
cites (used only inside single strongly connected components, where
irreducibility holds by construction); the dim-3 witness on _proof.md
shows per-residue rates are genuinely necessary. The cited theorem is
carded at
[[../library/baccelli_cohen_olsder_quadrat_1992_synchronization_linearity/theorem_3_112|Baccelli-Cohen-Olsder-Quadrat, Theorems 3.109 and 3.112 with Theorem 3.23]]
(statements checked against the web edition, proofs not verified),
with an unresolved source-pointer flag recorded there: Lemma N step
(1) cites the ch. 3 cyclicity theorem for exact per-residue
periodicity (A_C^l)_{xy} = lambda_C l + phi(l mod gamma_C); the
exact-periodicity clause is Theorem 3.112 (p. 150), which requires
G(A) and G(A^rho) connected -- for cyclicity c > 1 (the dim-3 witness
block {1, 2}) G(A^rho) is not connected and the first clause gives
only asymptotic cyclicity; Theorem 3.109 covers rho = 1; the general
exact statement is standard (Heidergott-Olsder-van der Woude 2006,
Theorem 3.9, not held) via Theorem 3.109 blockwise, but is not
printed in BCOQ. The flag concerns which printed statement the
citation reaches, not Lemma N's mathematics; the proof, tier and
standing on this page are unchanged by it. The (C4)/(C5) kill
then composes Lemma N with
[[theory/models_computation/L51_per_residue_affine_impossibility/_index|L51,
which excludes every eventually per-residue-affine encoding
trajectory with values in Q_{>=0}]]. Run `evidence/main.py` (~0.1 s
--quick, ~0.4 s full): it re-verifies the segment facts with a
mutation control, exhibits the (I)-forced strict-decrease failure on
every sampled (C1)-(C3) member, checks the (C4) dichotomy on
single-rate arctic samples, detects the Lemma-N per-residue form
(reducible regime and pinned witness included) with a located
decrease violation per sample, and verifies the chain-family
arithmetic and the group fact -1 in <2> mod 3^B that the L51
composition consumes. The machine legs are illustrative; the proof
is the prose.

## Standing

Proved; the proof is self-contained on _proof.md given L17 (i)
and (ii) for the segment facts and L51 for the (C4)/(C5)
composition, with the classical max-plus cyclicity theorem cited for
the within-component normal form. Author-recorded at tier 0. An
independent fresh-context review is described here as having
re-grounded (I)/(II) with its own frozen RLE simulator for every n
in 2..2001, re-derived the C1 kill with its own encoder (838
distinct step pairs, exact LP over Q>=0 unsat with the Farkas
certificate verified by a standalone checker), re-run the C2 affine
grid and the C3 d = 2 grid in full with zero survivors, audited the
Baccelli cyclicity citation against its actual irreducibility
hypothesis and independently machine-verified the dim-3 sharpness
witness, and run an original arctic-semiring leg (exact d = 1 unsat
plus a 120k-candidate d = 2 search, zero surviving measures) that
corroborates (C4) without passing through Lemma N, with zero
precision notes; no report, grade or verification record of that
review is retained in this repository, so it warrants no tier, and
the claim stands as author-recorded until a record is filed under
`evidence/verify/`. No Lean declaration is planned for
this claim; nothing here has kernel status. A trap for a
hand-checker: a single-rate reduction does NOT suffice for the
(C4)/(C5) kill -- the reducible dim-3 witness on _proof.md refutes it,
and Lemma N's per-residue form is what the proof actually uses. The
direction of the L51 dependency is load-bearing here: L41's
(C4)/(C5) consume L51, not conversely. L51's main claim depends
only on L17 segment facts and step-closure (its `depends_on` lists
L17 and L18, while its (K2) remark cross-references the (C4)/(C5)
composition owned here), so the dependency graph is strictly acyclic.

## Roadmap

- [x] Proved on [_proof.md](_proof.md): the forcing clauses (I)/(II)
  from the L17 segment inventories, the (C1)-(C3) kills by forced
  monotonicity, and the (C4)/(C5) kills by Lemma N composed with L51.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject's
  paths and the review date, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes left none.
- [x] The single-rate route refuted (reducible dim-3 witness) and walled by
  Lemma N at
  [[research/models_computation/trajectory_forcing_kill_l41/doors/single_rate_reduction/_index|single_rate_reduction]].
- [ ] The boundary of the five kills:
  [[research/models_computation/trajectory_forcing_kill_l41/doors/beyond_the_five_classes/_index|beyond_the_five_classes]]
  -- matrix shapes without the standard-form convention, targets not factoring
  through Q_{>=0} (less the lexicographic pairs with a v_2(n+1)-keyed
  secondary, which
  [[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140]]
  empties through L138's localization), and non-per-step schemes.
- [ ] Kernel: no Lean declaration exists for this claim, and the
  blocker is content — the statement quantifies over measures into
  arbitrary well-founded orders, the (C4)/(C5) legs rest on Lemma N,
  whose proof cites the classical max-plus cyclicity theorem
  (Baccelli-Cohen-Olsder-Quadrat), unformalized mathematics outside
  the corpus's kernel surfaces, and the composition consumes L51,
  not in the kernel. The forcing clauses consume L17's segment
  inventories, which the kernel carries (the `Collatz.L17` package);
  a forcing-clauses fragment ((I)/(II)) is renderable against them
  and would be a disclosed partial warrant, never whole-statement
  coverage.

**Next:**
1. Work the beyond_the_five_classes boundary: the three still-live
   families (the non-Q_{>=0} targets less the v_2(n+1)-keyed
   lexicographic pairs L140 empties), each constrained by the
   residual gap (trajectory non-monotone, non-periodic, strictly
   decreasing along every segment chain).
2. For non-standard matrix shapes specifically, start from the
   door's observation that permutation blocks realize exactly the
   mod-p refinements -- the family adjacent to the L51 ladder.

## Research

Approaches and exploratory work concerning L41 are collected in
[[research/models_computation/trajectory_forcing_kill_l41/_index|its research collection]].
