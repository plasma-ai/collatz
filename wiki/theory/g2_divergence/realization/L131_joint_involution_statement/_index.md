---
name: theory/g2_divergence/realization/L131_joint_involution_statement
desc: |
  L131 (joint involution statement): one negation involution, three
  formalisms -- L16's backward class negation, the forward state
  transport phi(A, u) = (A, A - u), and the chain-constant form
  c -> -c proved here. Count identity at every depth; mod-2^j
  deviations obey a one-point boundary law whose cells are window
  congruences on chain data; the 12-cell table (l <= 22, j <= 8,
  all Delta = +1) derived in all three formalisms; L106's
  trichotomy predicts the m = 5 sign flip. Proved; map: Terras.
tags: []
sources: []
id: L131
statement: |
  Work with the shortcut Terras maps T_eps(n) = n/2 (n even),
  (3n + eps)/2 (n odd), eps in {+1, -1}. For depth l >= 1 each
  class s in [0, 2^l) follows a parity word w in {E, O}^l with
  a odd steps at 0-indexed positions i_1 < ... < i_a; its chain
  constant is c_eps(w) = eps * sum_{r=1}^{a} 3^(a-r) 2^(i_r), the
  class following w is the unique solution s = s_eps(w) of the
  mixed congruence 3^a s + c_eps(w) == 0 (mod 2^l), and the depth-l
  state is (3^a, u_eps(w)) with u_eps(w) = (3^a s + c_eps(w))/2^l
  = T_eps^l(s); S_eps(l) is the set of states of length-l words.
  ONE NEGATION INVOLUTION, THREE FORMALISMS: negation of the input
  class, nu_l : s -> (-s) mod 2^l, induces compatible involutions
  of the three presentations of the depth-l coding data of T_+1 vs
  T_-1: (i) backward residue systems -- class negation a -> -a on
  Z/(2^j 3^k) transports (3,+1) backward counting data to legal
  (3,-1) data and back (the negation-transfer isomorphism L16,
  consumed as context, not as a step); (ii) chain constants
  (proved here, Lemma 1): constant negation c -> -c is a
  word-fixing bijection of chain data that induces nu_l on classes
  and, away from the all-E fixed point (1, 0), the state involution
  phi(A, u) = (A, A - u); (iii) the forward state rig: nu_l
  transports parity words (3,+1) -> (3,-1) fixing the word, and
  states through the same phi away from the fixed point (the
  forward-side originals are the negation pairing law d2_6 = L70
  and the involution-interface conjugation identity d2s1_3, cited
  not consumed; the transport is proved here as a corollary of
  Lemma 1 under the affine identity T_eps^l(s + 2^l t) = 3^a t + u).
  CONSEQUENCES: the unreduced state counts agree at every depth,
  |S_-(l)| = |S_+(l)|, and the mod-2^j refined counts deviate
  exactly by the one-point boundary law at the negation fixed
  point: Delta(l, j) = |pi_j(S_-(l))| - |pi_j(S_+(l))| =
  [(1,0) in pi_j(S')] - [(1,1) in pi_j(S')] with
  S' = S_+(l) \ {(1,0)}, so |Delta| <= 1. In c2-native form the
  deviation cells are window congruences on chain data (a, c)
  alone: the multiplier condition ord_{2^j}(3) | a with a >= 1
  (whence the SUPPORT LAW: no cell in column j below
  l = ord_{2^j}(3) = 1, 2, 2, 4, 8, 16, 32, 64 for j = 1..8), and
  the window condition u == r (mod 2^j), r in {0, 1}, as the
  level-2^(l+j) congruence 3^a s + c == r 2^l (mod 2^(l+j)).
  INSTANCE TABLE: on l <= 22, j <= 8 the deviation set is EXACTLY
  the 12 cells (1,1) (2,2) (2,3) (3,2) (3,3) (4,4) (5,4) (6,4)
  (8,5) (9,5) (16,6) (17,6), all Delta = +1, derived independently
  in all three formalisms (forward state machine to l = 24, mirror
  algebra to l = 18, chain constants to l = 22), with the count
  identity at every l and count prefix |S_+(l)| = 2, 4, 7, 12, 21,
  38 (l = 1..6). PREDICTION LEG: the column-opening trichotomy
  (L106) derives forward sign data through the backward dictionary:
  at l = ord_{2^j}(m) the unique qualifying state has closed-form
  u*, and Delta is +1 / -1 / 0 as u* mod 2^j is 0 / 1 / neither;
  for m = 3 every column opens with Delta = +1 (all 12 cells
  above); for m = 5 the first cell is (1, 1) with Delta = -1
  (u* = 3 == 1 mod 2) and j = 2 is silent (u* = 3 neither 0 nor 1
  mod 4) -- a backward-window computation determining a forward
  state-count sign. The claim concerns depth-l coding data only:
  no orbit, cycle, or density content. [map: shortcut Terras
  T_eps, both signs]
status: proved
tier: 0
depends_on: [L16, L106]
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T22:41:59Z
---

# theory/g2_divergence/realization/L131_joint_involution_statement

[[theory/g2_divergence/realization/_index|..]]

[[theory/g2_divergence/realization/L131_joint_involution_statement/_proof|_proof]]: Proof of L131: the chain-transport lemma (constant negation fixes
the word, negates the class, transports states through
phi(A, u) = (A, A - u) away from the all-E fixed point, with the
2-adic valuation argument), the count identity and one-point
boundary law, the window-congruence form of the deviation cells
with the support law, the 12-cell instance table, and the
column-opening trichotomy prediction leg (m = 3 all-plus
openings; the m = 5 first-cell flip).

[[theory/g2_divergence/realization/L131_joint_involution_statement/evidence/_index|evidence/]]: Evidence for L131: congruence-native derivation of the deviation
table (prefix recursion on chain data, classes through the mixed
congruence, never orbit iteration, each sign independent) with
the chain transport, count identity, boundary and support laws,
column openings, and the m = 5 first-cell flip all checked; the
12-cell table on l <= 22, j <= 8 reproduced exactly. Exact
integer arithmetic; ~0.2 s quick, ~18 s full.

***

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L131 as the calibration node of its deviation-cell machinery: the
12-cell table derived independently in three formalisms and matched
exactly]].

## Standing

Proved. The load-bearing content is Lemma 1 (_proof.md): constant
negation c -> -c on chain data fixes the parity word, induces class
negation nu_l, and transports states through the involution
phi(A, u) = (A, A - u) away from the all-E fixed point — proved
through the mixed congruence in a few lines, with the one
subtlety (only the all-E word solves to class 0) closed by a 2-adic
valuation argument. Everything else is bookkeeping the lemma makes
exact: the count identity at every depth, the one-point boundary
law for mod-2^j refined counts, the support law, and the
window-congruence form of the deviation cells. The 12-cell instance
table on l <= 22, j <= 8 is an exhaustive computation
(`evidence/main.py`, ~18 s full, --quick trims to l <= 14 and holds
10 of the 12 cells), and the same table is derived independently in
the forward state-machine and mirror-algebra formalisms, whose
originals live outside this area (plain-text ids: d2_6 = L70,
d2s1_3, e2_7 = L64, with the tag-system bridge d1_5 = L42).

The claim's role in this theme is vocabulary, not force: it asserts
nothing about orbits, cycles, divergence, or density, and upgrades
nothing in the barrier chain. What it fixes is the negation
involution that the barrier claims consume sign-symmetrically —
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]
is the counting-data isomorphism whose depth-graded, state-level
instance Lemma 1 is (L16 is context here, neither consumed nor
re-proved), and the certificate-transfer arguments of
[[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]]
part (d) ride that same isomorphism. The prediction leg consumes
the column-opening trichotomy of
[[theory/g2_divergence/c1/L106_deviation_cell_derivation/_index|L106]]
(proved there for every odd multiplier), which turns the backward
dictionary into forward sign predictions — the m = 5 first-cell
flip is derived, not observed.

The claim is recorded by its author (tier 0). This card describes a
fresh-context refutation review — the filed statement matched to the registry
row in every load-bearing clause (the mixed congruence, the three formalisms,
the boundary law, the window-congruence cells, the support thresholds, the 12
pinned cells, the count prefix, and the repaired m = 5 prediction form with the
earlier audit's repair carried verbatim), the declared dependency narrowing
verified accurate and flagged on-page, everything re-derived hostilely (the
chain-constant recursion, the telescoping congruence equivalence, Lemma 1 in all
three parts including the 2-adic fixed-point uniqueness, the boundary-law double
count both signs, the window form, the m = 3 and m = 5 openings in closed form;
no circularity through L106 or L16), both evidence modes green with four
red-fast mutation probes, and an original fourth-route attack — direct orbit
iteration over all 2^l classes both signs, a formalism-free route none of the
three filed formalisms take — reproducing the full l <= 22, j <= 8 table by
brute force and pushing m = 5 beyond the evidence range to l = 12 (flip,
silence, and the general-m support law all hold) — that failed to refute the
claim. The review's one hardening finding is applied (the level sweep
asserts shift integrality, matching solve_state), and its orbit-iteration
harness is retained verbatim under
[[theory/g2_divergence/realization/L131_joint_involution_statement/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier.

## Honesty

- The 12-cell table is exhaustive on l <= 22, j <= 8 — a certified
  finite computation, not a for-all-l theorem. Theorem-grade at
  every l: the count identity, |Delta| <= 1 (boundary law), the
  support law, and the column-opening signs via the trichotomy.
- The forward-rig and mirror-algebra derivations of the same table
  (to l = 24 and l = 18) are cross-area results credited to their
  own pages; this page's evidence re-derives the table only in the
  chain formalism, congruence-natively.
- The m = 5 content is exactly two facts, the l = 1 openings of
  columns j = 1 and j = 2 (first cell (1,1) with Delta = -1; no
  (1,2) cell), predicted by the trichotomy and machine-corroborated
  here; no fuller m = 5 table is claimed here (L106's evidence
  records one on l <= 12, j <= 5).

## Roadmap

- [ ]
  [[research/g2_divergence/realization/joint_involution_statement_l131/doors/general_m_instance_tables/_index|general_m_instance_tables]]
  — derived deviation-cell tables at general odd m, matched across formalisms,
  beyond the m = 5 l = 1 openings of columns j = 1 and j = 2 (L106's
  evidence already records an m = 5 table on l <= 12, j <= 5).
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject paths, date, verdict) and
  a distinct grader's grade retained under `evidence/verify/`; the reviewer
  harness retained there is a leg, not a report.

**Next:**

1. [[research/g2_divergence/realization/joint_involution_statement_l131/doors/general_m_instance_tables/_index|general_m_instance_tables]]
   — the chain recursion is multiplier-generic, so deeper m = 5 sweeps and other
   multipliers are a parameter change, not new machinery; the matched
   forward-formalism derivation is the real work.

## Research

Approaches and exploratory work concerning L131 are collected in
[[research/g2_divergence/realization/joint_involution_statement_l131/_index|its research collection]].
