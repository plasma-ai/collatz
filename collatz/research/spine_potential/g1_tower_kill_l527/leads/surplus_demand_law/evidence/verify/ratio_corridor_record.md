---
name: research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/evidence/verify/ratio_corridor_record
desc: |
  Verification record of the bounded-gap ratio-corridor candidate
  (Theorem A, the open-corridor (log2 3, 5/3) word corollary, the
  Fibonacci family d_i = m F_{i+c}): two independent fresh-context
  adversarial cycles, both refutation-failed, with survived-clause
  inventories, fired rational-necessity controls, endpoint-fence
  constructions, and the L601 dual-reading fence. Both keeper legs
  adopted runnable beside this record. No tier is asserted.
tags: []
sources: []
created: 2026-08-05T20:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/evidence/verify/ratio_corridor_record

***

This is the verification record of the **ratio-corridor candidate** — the
corridor instance that the lead page's deduplication paragraph names as
folding in here. Two isolated, independent, fresh-context verifiers,
each charged to refute, each returned **refutation-failed**. This page is
the record of both cycles; the two structurally disjoint keeper legs are
adopted runnable beside it.

## The audited statement (as frozen)

**Theorem A (candidate).** Let `e_0 <= e_1 <= ...` be nonnegative integers
and `c_i` positive integers; put `l_i = e_i + v_2(c_i)` and
`S = sum_i c_i (2/3)^{e_i}` in `Q_2`. If (1) `l_i` is strictly increasing,
(2) the series converges in `Q_2`, (3) the corresponding positive real
series converges in `R`, and (4) with `lambda = log_2 3`,
`limsup_n (l_n - lambda e_{n-1}) = +infinity`, then `S` is irrational. The
real and 2-adic limits are never identified: real convergence only bounds
finite positive partial sums.

**Word corollary (candidate).** For a block word
`w = 1^{d_0} 0^{g_0} 1^{d_1} 0^{g_1} ...` with one fixed `G` satisfying
`1 <= g_i <= G` and ratio limit `d_{i+1}/d_i -> rho` in the **open**
corridor `log_2 3 < rho < 5/3`, the word satisfies `DIV*` and `WordH1` and
its 2-adic seed is irrational, with the exact seed expansion
`nu(w) = -1 - sum_i 2^{G_{i-1}} (2^{g_i} - 1) (2/3)^{D_i}`. Prefix
stability: prepending any finite parity word applies a nonconstant
rational affine map to the tail seed, preserving (ir)rationality.

**Fibonacci consequence.** For every `m >= 1`, `c >= 4`, the unit-gap word
`d_i = m F_{i+c}` lies in the open corridor (`log_2 3 < 8/5 < phi < 5/3`)
and its seed is irrational.

**Fences, retained by both cycles.** Nothing is asserted at either ratio
endpoint, for unbounded gaps, for the remaining L527 word classes, or for
L527 itself; the artifact labels all of it a candidate proof, tier 0.

## Custody

Both cycles audited the same frozen bytes, re-read immediately before
each verdict: the candidate proof `CANDIDATE_PROOF.md`, the author's
`output.json`, and the author checker `gap_criterion_audit.py`, with the
statement of record `ratio_corridor_tif_kill` as filed at commit
`02a6bcdb` and the corpus context at
`e6870cdc2986eeecde8f1314de3e7c2674313b85`. The candidate files and that
statement are not retained as corpus files in this repository; the keeper
legs below preserve the audited mathematics as runnable checks. The author
checker's clean copied-byte rerun printed 34,903 checks and regenerated
byte-identical `output.json` in both cycles (the commissioning metadata's
34,867 was wrong; the statement of record carried no count — a commission
provenance defect, not a row/proof mismatch).

## First cycle (vehicle `verify_ratio_corridor`) — refutation-failed

The tier-0 direct theorem survived the refutation charge. Re-derived
without a mathematical gap: the whole-run sign and boundary indices, the
unique first-tail valuation, the same-numerator Archimedean comparison,
the open-corridor irrationality, `DIV*`, `WordH1`, prefix stability, and
the full Fibonacci specialization. Exact near-endpoint, oscillatory,
rational-seed, and hypothesis-mutation attacks found no counterexample.
Both required rational-necessity controls fired:

- `e_i = i`: `sum 2^i (2/3)^i = -3` in `Q_2` while the real series
  diverges — deleting real convergence admits a rational sum;
- `e_i = 2i`: `sum 2^i (2/3)^{2i} = 9` in both completions with gap
  `-> -infinity` — deleting the limsup condition admits a rational sum.

Two non-refuting findings: the commission's check-count metadata was
wrong (above), and the L527-facing `TIF*` equivalence wrapper is only as
warranted as tier-0
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] — the direct
irrationality/corridor result does not consume that wrapper (the dual
reading, retained on this record).

## Second cycle (vehicle `verify_ratio_corridor2`) — refutation-failed

An isolated fresh-context verifier, blind to the first cycle, at the same
statement and corpus pins. **Statement-fidelity verdict:** the committed
row is a compressed but faithful statement of the frozen hypotheses and
consequences — no material lost quantifier; the row's suppression of the
normalization `e_0 >= 0` is not a mathematical strengthening (subtracting
`e_0` from every exponent restores it, scales the series by a nonzero
rational, and shifts the gap by a constant).

Re-derived and survived: the whole-run identity, the unique tail
valuation, the same-numerator Archimedean bound, the open-corridor
`DIV*`/`WordH1` derivation, prefix stability, the Fibonacci inclusion,
and both necessity controls. Strongest attack: 222 backward-generated
interior schedules with a 192-bit rational reconstruction hunt
(`|a| <= 4096`, odd `b <= 31`) — zero rational matches, all
Archimedean/valuation bounds separated by block 3. Both endpoint fences
were shown load-bearing by exact constructions: at the lower endpoint an
exact `W`-gap in `(-n-1, -n)` for `n = 1..15` (the ratio endpoint alone
does not imply Theorem A's limsup), and at the upper endpoint the anchor
descent fails from block 2. The L601 dual-reading note is retained
verbatim for the commissioner.

## Keeper legs (adopted runnable)

Both legs are standard-library Python, exact `int`/`Fraction` only, no
floating point on any verdict-carrying decision, no file writes; each
exits 0 only on all-green output.

- [ratio_corridor_independent.py](ratio_corridor_independent.py) — the
  first cycle's leg: generates the seed bit-by-bit from the cylinder-carry
  recursion (never by summing compressed block terms), reads tail
  valuations against a compressed prefix modulo `2^8192`, computes H1 by
  exhaustive suffix maxima, and runs a Fibonacci grid (`m = 9..13`,
  `c = 13..17`) disjoint from the author's; 39,985 checks, mutation teeth
  (strict-valuation, nondecreasing-exponent, positivity) built in.
- [ratio_corridor_audit.py](ratio_corridor_audit.py) — the second cycle's
  leg: six assertion-bearing legs, 27,403 checks; every leg's docstring
  names the input that turns it red, and `main()` refuses a leg without
  that contract.

Rerun: `python3 ratio_corridor_independent.py` and
`python3 ratio_corridor_audit.py` from this directory. The finite hunts
are attack evidence and exact reproductions only; the quantified warrant
is the candidate derivation, not the finite coverage.

## Standing (no tier asserted)

Neither cycle promotes the candidate: it remains a tier-0 ladder entry —
no ledger row, no tier motion. The decision-bearing fact this record
carries is the cycle count: the candidate has survived **two independent
fresh-context adversarial cycles** at the frozen candidate files named
under Custody. Grading, minting, and any fold-in of the corridor instance
into the lead page's family-kill record remain the owner's acts. The
`TIF*` wrapper stays exactly as fenced: only as warranted as L601, read
live.
