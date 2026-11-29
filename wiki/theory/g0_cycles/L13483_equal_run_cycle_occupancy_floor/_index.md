---
name: theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor
desc: |
  A positive cycle whose circuits all have k odd steps and one of the two
  gap lengths nearest the critical one has a large least element: its
  least circuit start has more than about j floor(k log2 3) bits for
  every j with 2^j below the number of circuits. The proof counts circuit
  starts by the residues that their next j gaps determine.
tags: []
sources: []
id: L13483
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  positive integers, fix an integer k >= 2 and put lam = floor(k log2 3),
  l = lam - k and eps = k log2 3 - lam, so that 0 < eps < 1 and l >= 1.
  Let a positive T-cycle have, over one least period, a parity word that
  is a concatenation of m circuits, each circuit being k odd steps
  followed by l or l+1 even steps. Its circuit starts are
  x_i = 2^k a_i - 1 with a_i odd (0 <= i < m); put a_min = min_i a_i, so
  that the least element of the cycle is x_min = 2^k a_min - 1. Then for
  every integer j with 1 <= j <= k and 2^j < m:
  log2(a_min + 1) > j lam - eps (1 - eps) (2^j + 1), and consequently
  log2(x_min + 1) > k - 1 + j lam - (2^j + 1)/4. The order of the two
  gap lengths along the cycle is arbitrary and m is unbounded. [map: T]
status: proved
tier: 1
depends_on: []
created: 2026-11-29T07:02:49Z
updated: 2026-11-29T08:16:58Z
---

# theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/_proof|_proof]]: Proof of the occupancy floor: the circuit recurrence, the address lemma
(the next j gaps fix a circuit start modulo 2^(j lam)), the occupancy
lemma, the walk lemma, and the count that combines them.

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/_index|evidence/]]: Exact checks of each step of the occupancy floor's proof, the circuit
recurrence, the address, occupancy and walk lemmas and the count, on
every integer cycle of the maps 3x+q with the claim's circuit
structure in a finite census, with one control.

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. In a cycle, a **circuit** is a maximal
run of odd steps followed by the maximal run of even steps after it. Fix
an integer `k >= 2` and put

    lam = floor(k log2 3),    l = lam - k,    eps = k log2 3 - lam,

so that `0 < eps < 1`, `3^k = 2^(lam + eps)` and `l >= 1`. The claim
concerns the positive cycles in which every circuit has exactly k odd
steps and either l even steps (a **short gap**) or l+1 even steps (a
**long gap**). These are the two gap lengths nearest the critical value
`k (log2 3 - 1)`. Let m be the number of circuits in one least period.

The circuit starts are `x_i = 2^k a_i - 1` with `a_i` odd, for
`0 <= i < m`. Put `a_min = min_i a_i`. The least element of the cycle is
`x_min = 2^k a_min - 1`.

**Claim.** For every integer j with `1 <= j <= k` and `2^j < m`,

    log2(a_min + 1) > j lam - eps (1 - eps) (2^j + 1),
    log2(x_min + 1) > k - 1 + j lam - (2^j + 1)/4.

Nothing is assumed about the order in which the two gap lengths occur,
and there is no upper bound on m.

**Size of the bound.** When `m > 8 lam` and `k >= 6`, a choice of j with
`4 lam <= 2^j < 8 lam` is allowed and gives
`log2(x_min + 1) > lam (log2 lam + 1) + k - 5/4`, about
`1.585 k (log2 k + 2.3)` bits for large k. The [proof](_proof.md)
derives this.

**Standing and dependencies.** Proved, tier 1. The proof uses no other
claim and no published result: it is elementary arithmetic on the
circuit recurrence. On 2026-11-29 a fresh-context reviewer (Claude Opus
5.5), not the author and given only its assignment, the review contract
and a frozen extraction of this claim, was charged to refute it and
returned the verdict **refutation-failed**. A separate fresh-context
grader (Claude Opus 5.5), distinct from the author and the reviewer,
graded the report **pass**, accepted that verdict and asserted tier 1
as of 2026-11-29 on the conditions its grade lists.
[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/_index|The filed record]]
holds the report, the grade and their programs. The reviewer and the
grader were each shown, unasked, a general instruction file for agents
that carries no mathematics and nothing about this claim; the grader
ruled that exposure immaterial. No Lean declaration covers the claim.

**Where the text differs from the reviewed text.** The review read the
statement field and the Statement section of this page, the proof page,
the evidence index and the evidence program as they stood on
2026-11-29; the record keeps a snapshot. The statement field is
unchanged. The grade made four corrections a condition of its tier and
offered four more, each word for word and none in the statement field.
All eight are made, and no other reviewed text has changed:

- evidence index, item 2: a passage added, saying that on its census
  neither the count check nor the Lemma 2 check meets a case in which
  it could fail;
- evidence index, item 3, and the evidence program's account of its
  control (its docstring and one comment): the control has content for
  run lengths 2 and 3 only;
- proof page, last sentence: the evidence checks the count's form for
  the maps `3x+q` "only vacuously";
- evidence index and the program's docstring: "exactly one such cycle"
  became "exactly one such cycle with elements prime to q";
- evidence index, "Why the maps `3x+q`": the proof's steps are said to
  carry over to those maps only up to the bound `N <= 2^j`;
- this page, "Size of the bound": `(log2 k + 1.7)` became
  `(log2 k + 2.3)`, "for large k".

**Significance.** The bound is uniform in the number of circuits and in
the order of the gaps, on a family with up to `2^m` gap words for each
pair (k, m). It is a statement about this family only.
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] is
context, not an input or a conclusion.
[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/_index|L13484]]
gives a stronger floor, quadratic in k, for the same family by a
different argument, and
[[theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling/_index|L13485]]
combines both with an upper bound for the least element.

**Relation to the literature.** A search on 2026-11-29 of the held
papers on cycles and of the web found no source that states this bound,
a stronger lower bound for the least element of these cycles, or the
family itself. Two ingredients are standard. The circuit recurrence is
[[../library/simons_de_weger_2010_mcycles_bounds/_index|the chain equation of Simons and de Weger]]
with equal run lengths, and Lemma 1 is the correspondence between parity
vectors and residues that goes back to
[[../library/terras_1976_stopping_time_problem/_index|Terras]]. The
count over the circuit starts of one cycle was not found. Published
results exclude these cycles when they have at most 91 circuits
([[../library/hercher_2023_no_mcycles_91/_index|Hercher's Theorem 23]]).
For `k <= 8` the computation reported by
[[../library/barina_2025_improved_verification_limit/_index|Barina]],
convergence of every start below `2^71`, is a stronger floor than this
bound at any level; from `k = 9` on, level 6 passes it. Steiner's 1977
paper on cycles with one circuit was not read; it is known here through
later papers that restate it.

**How to verify.** Read [_proof.md](_proof.md): the circuit recurrence,
three lemmas, and a count. Then rerun the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/main.py

The [[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/_index|evidence index]]
states what the run checks. No positive cycle in the family is known, so
the run checks the recurrence and the three lemmas on the integer cycles
of the maps `3x+q` that have the same circuit structure. On its census
no cycle reaches the case in which the count of the proof has content,
and the evidence index says so. Those finite checks accompany the proof;
they do not replace it.

## Roadmap

No mathematical gap remains in this bound. Two limits are on record:

- The evidence does not exercise the count on an instance. In its
  census, and in the wider searches of the filed review, no integer
  cycle of the maps `3x+q` with this circuit structure has
  `a_min + 1 <= 2^(j lam)` at a level j with `2^j < m`. A cycle of that
  kind, if one exists, would test the count.
- The address lemma is not sharp. The filed review shows that the next j
  gap letters fix a circuit start modulo `2^(M + l)`, not only modulo
  `2^(M + 1)`. A floor that used those bits would be a new claim; it is
  not asserted here.
