---
name: theory/g2_divergence/zeta/L269_realized_zeta_atomicity
desc: |
  L269 (realized-zeta atomicity with determinant packaging): the
  realization zeta of T_c is a well-defined product over primitive
  realized necklaces; the census and the zeta determine each other
  (Mobius inversion along rays, corrected display); depth-certified
  twin products (r <= 26) and the +5 control; the cycle half of
  Collatz is exactly the identity zeta_{+1}^real = (1-uz^2)^{-1};
  and det(I - B_c) of the census automaton equals the truncated
  zeta^{-1} exactly. Proved; map: Syracuse-form T_c.
tags: []
sources: []
id: L269
statement: |
  Let T_c, words W = (a_1, ..., a_r), E, d(W) = 2^E - 3^r, R(W), and
  "realized" be as in L268 (chi-completeness for the Syracuse-form
  map T_c(x) = (3x + c)/2^{v2(3x + c)} on odd integers, c odd,
  c != 0). Write N_words(r, E) for the number of realized words of
  shape (r, E) and prim(r, E) for the number of primitive (not a
  proper power) realized rotation classes (necklaces) of shape
  (r, E). (a) Atomicity: realization is constant on rotation classes
  and on powers -- W = V^m is realized iff V is realized, with the
  same realizing value c R(V)/d(V) -- so the realization zeta
  zeta_c^real(u, z) = PROD over primitive realized necklaces N of
  (1 - u^{r(N)} z^{E(N)})^{-1}, a formal product over the atoms, is
  well-defined and carries the whole realized census:
  N_words(r, E) = r [u^r z^E] log zeta_c^real = SUM of r0 over atoms
  of shape (r0, E0) with (r, E) = m (r0, E0), and the atom counts
  are recovered by Mobius inversion along rays,
  r prim(r, E) = SUM over m | gcd(r, E) of mu(m) N_words(r/m, E/m).
  The zeta and the census determine each other. (b) Depth-certified
  products (certified data): zeta_{-1}^real =
  [(1 - uz)(1 - u^2 z^3)(1 - u^7 z^{11})]^{-1} on all cells with
  r <= 26; zeta_{+1}^real = (1 - u z^2)^{-1} on all cells with
  r <= 26; zeta_{+5}^real =
  [(1 - u z^2)(1 - u z^3)(1 - u^3 z^5)^2]^{-1} on all cells with
  r <= 8. (c) Reformulation of the cycle half: "T_{+1} has no
  positive cycle besides the trivial one through 1" holds iff
  zeta_{+1}^real(u, z) = (1 - u z^2)^{-1} identically, i.e. on all
  (r, E). (d) Determinant packaging: for any depth R*, let B_c be
  the weighted automaton with one state per (atom of depth r0 <= R*,
  position) and one edge per state to its cyclic successor with
  weight u z^{letter}; then det(I - B_c) = PROD over atoms with
  r0 <= R* of (1 - u^{r0} z^{E0}) = (zeta_c^real truncated at
  depth R*)^{-1} exactly; [u^n z^E] tr(B_c^n) = N_words(n, E) for
  every n <= R* and every E; and exp(-SUM_{n >= 1} tr(B_c^n)/n) =
  det(I - B_c) as formal power series. [map: Syracuse-form T_c on
  odd integers; words are tuples of per-step 2-adic valuations]
status: proved
tier: 0
depends_on:
  - L268
created: 2026-07-23T23:10:00Z
updated: 2026-10-07T20:12:43Z
---

# theory/g2_divergence/zeta/L269_realized_zeta_atomicity

[[theory/g2_divergence/zeta/_index|..]]

[[theory/g2_divergence/zeta/L269_realized_zeta_atomicity/_proof|_proof]]: Proof of L269: rotation and power stability of realization from
the L268 criterion (via R(V^m) d(V) = R(V) d(V^m)), the log-zeta
word count and Mobius recovery of the atoms (corrected display),
the depth-certified products, the cycle-half reformulation, and
the determinant identity det(I - B_c) = truncated zeta^{-1} by
the cycle-block Leibniz route and by exp-log (Bowen-Lanford).

[[theory/g2_divergence/zeta/L269_realized_zeta_atomicity/evidence/_index|evidence/]]: Machine evidence for L269: rotation/power stability probes with
corruption checks, fresh reduced-depth census bookkeeping (ray
counts, log-zeta coefficients, corrected Mobius display plus the
spurious-factor mutation check), and the determinant packaging by
two independent exact routes with trace and exp-log legs, on
fresh atoms and on the pinned full-depth atom sets.

***

**Significance.** This page packages the census of
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]] (the
dependency: its chi-completeness criterion is what makes realization
a finite divisibility test and supplies the certified atom data)
into a single generating object. Realization is a property of
primitive necklaces -- atoms -- and the realization zeta is the atom
product; the census and the zeta carry exactly the same information,
mechanically convertible in both directions. The payoff is part (c):
the cycle half of the Collatz conjecture (Syracuse frame; the
odd-restriction bijection carries it to the standard map) is
restated, with nothing lost, as one identity of formal power series
-- the +1 zeta has exactly one atom. Part (d) closes the bookkeeping
loop: the atom data, packaged as a weighted automaton, has
determinant exactly the truncated zeta inverse, with the trace side
regenerating the census word counts. Everything is exact and finite;
no analytic object is constructed anywhere on this page.

**Statement repair (recorded).** The Mobius display in part (a) is
the corrected convolution: an earlier circulated display carried a
spurious factor (r/m) inside the sum. The corrected display is what
the proof gives and what all machine legs (old and new) implement;
`evidence/main.py` includes a mutation check showing the spurious
variant fails on the actual census data (first failure at the cell
(r, E) = (2, 2), c = -1).

**Proved vs depth-certified (honesty).** Parts (a), (c), and (d) are
proved for all shapes, depths, and odd c != 0 -- (d) is finite
linear algebra valid for whatever atom set is fed to it. Part (b)
and the depth-26/26/8 determinant displays instantiating it are
DEPTH-CERTIFIED data: they quote the census recorded on
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]] (three
independent engine families at certification; re-derived freshly at
reduced depth by the evidence here). The certified depths are
base-case coverage, never evidence toward any infinite statement.

**Fence.** Nothing on this page excludes any cycle. Part (c) is a
reformulation -- an exact change of representation of the cycle
half, valuable because it moves the question into a generating
object with exact truncation bookkeeping -- not progress on its
truth. The analytic program one might hope to build on part (d) is
assessed on the door page: it is dormant, with the obstructions and
revival conditions named.

**How to verify.** [_proof.md](_proof.md) is the complete argument:
power/rotation stability from the L268 criterion via the identity
R(V^m) d(V) = R(V) d(V^m), the word-counting lemma, Mobius
inversion, the reformulation, and the determinant identity by the
cycle-block Leibniz expansion and by exp-log (Bowen-Lanford), with
Newton's identities as the evidence-side second route.
`evidence/main.py` re-derives the census at reduced depth, checks
every bookkeeping identity cell by cell in exact arithmetic, runs
the mutation probes, and verifies the determinant packaging both at
fresh depth and at the pinned full depth; `--quick` ~0.15 s, full
~0.5 s (documented in the script).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L269 as the atomicity theorem of its zeta lane: the realized zeta
factorized into atoms, restating the cycle half of Collatz as one
exact identity]].

**Standing.** Proved -- parts (a), (c), (d) by the self-contained
argument in [_proof.md](_proof.md), for all (r, E) and all odd
c != 0; part (b) is a depth-certified exact identity of recorded
census data at the stated depths. The statement is an expansion of
the row of record: the row carries parts (a)-(c); part (d) (the
determinant packaging -- det(I - B_c) equals the truncated inverse
zeta, the trace formula, and the exp-log identity) folds in the old
determinant-lane companion content, and this sentence declares that
fold.

Author-recorded (tier 0): the warrant on this page is the self-contained proof
in [_proof.md](_proof.md) and the machine evidence under `evidence/`; the
premise L268 reads tier 0 in the live ledger. This card describes a
fresh-context refutation review that matched parts (a)-(c) clause-by-clause to
the row of record and audited part (d) as a faithful fold (the Mobius-display
statement repair declared on-page and verified genuine both ways by hand at the
pinned first-failure cell); re-derived every step hostilely (the geometric-sum
identity, the r0-per-atom ray count, the log-zeta coefficient, the transported
Mobius inversion, part (c) both directions, part (d) by cycle-block Leibniz with
the sign checked, the trace formula, and the finite Bowen-Lanford regrouping);
found both evidence modes green with per-cell exact rationals over every window
cell, three independent determinant routes, negative controls, and red mutation
probes; and mounted two original attacks (fresh-c atomicity bookkeeping at five
moduli the evidence never touches, including a fresh multiplicity-2 shape; and a
FOURTH determinant route, algebraically independent of all three filed ones --
exact-fraction Gaussian elimination at a rational grid exceeding the degree
bounds, a polynomial identity by interpolation) -- that failed to refute the
claim. The review's two low findings are folded into the
operator_fredholm_promotion door (the Berg-Meinardus closure line; the
dormant-not-walled justification aligned with the corpus law), and its harness
is preserved verbatim under
[[theory/g2_divergence/zeta/L269_realized_zeta_atomicity/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report, grade or subject revision, so it confers
no tier: no verification record of an independent review of this claim is
retained in this repository. As of 2026-09-17 the card read tier 1 on that
description alone. On 2026-10-07 the proof's Route 1 cycle-block step was
corrected from a two-permutation Leibniz expansion at every block length to that
expansion for blocks of length n >= 2, with the length-1 block (a self-loop on
the diagonal, as for the atoms (1), (2) and (3)) argued separately as
det(1 - w_1) = 1 - w_1; the conclusion of part (d) is unchanged.

## Roadmap

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject date, paths
  and verdict, graded by a separate grader, with the premise L268
  reading tier at least 1 at filing (it reads tier 0 in the live ledger). The
  review described in Standing left only its harness there.
- [ ]
  [[research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion/_index|operator_fredholm_promotion]]
  (dormant) -- the analytic promotion of the finite determinant packaging,
  priced against the equidistribution gap and Diophantine-import risk, with
  three named revival conditions.

**Next:**

1. Extend part (b)'s depth certification (r <= 26 twins, r <= 8 for
   the +5 control) if a consumer needs deeper base-case coverage --
   the criterion makes each cell a finite exact decision.
2. [[research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion/_index|operator_fredholm_promotion]]
   revives only by meeting one of its three recorded conditions; nothing else on
   this card funds it.

## Research

Approaches and exploratory work concerning L269 are collected in
[[research/g2_divergence/zeta/realized_zeta_atomicity_l269/_index|its research collection]].
