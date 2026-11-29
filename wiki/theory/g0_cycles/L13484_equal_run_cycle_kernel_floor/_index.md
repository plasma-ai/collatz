---
name: theory/g0_cycles/L13484_equal_run_cycle_kernel_floor
desc: |
  A positive cycle whose circuits all have k odd steps and one of the two
  gap lengths nearest the critical one has a least element of more than
  about r floor(k log2 3) bits, for every level r up to about a quarter
  of floor(k log2 3). The proof evaluates a 2-adic series at one short
  kernel vector; a no-carry valuation argument and the periodicity of
  the cycle word make the evaluation nonzero.
tags: []
sources: []
id: L13484
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  positive integers, fix an integer k >= 2 and put lam = floor(k log2 3),
  l = lam - k and eps = k log2 3 - lam, so that 0 < eps < 1 and l >= 1.
  Let a positive T-cycle have, over one least period, a parity word that
  is a concatenation of m circuits, each circuit being k odd steps
  followed by l even steps (a short gap) or l+1 even steps (a long gap);
  let m1 be the number of long gaps, and read gcd(m, 0) as m. Let x_0 be
  a circuit start, let zeta_i in {0, 1} (i >= 0, continued with period
  m) be 1 exactly when the i-th circuit from x_0 has a long gap, and put
  z_j = zeta_0 + ... + zeta_(j-1). For an integer r >= 1 let Lam_r be the
  set of q = (q_0, ..., q_(2r)) in Z^(2r+1) with
  sum_{i=0}^{2r} q_i 2^(z_(n-i)) = 0 for n = 2r+1, ..., 3r, and for q in
  Lam_r put gamma_n(q) = sum_{i=0}^{2r} q_i 2^(z_(3r+1+n-i) - z_(n+r+1))
  (integers, n >= 0), Gamma(q) = max_n |gamma_n(q)| and
  |q|_1 = sum_i |q_i|. (i) If q in Lam_r is nonzero, Gamma(q) < 2^lam and
  2r < m / gcd(m, m1), then
  3^((2r+1)k) |q|_1 (x_0 + (2r+1) 2^(z_(2r))) > 2^(lam (3r+1) + z_(r+1)).
  (ii) If (2r+1)^2 16^r <= 2^lam and 2r < m / gcd(m, m1), then the least
  element x_min of the cycle satisfies
  log2(x_min + (2r+1) 4^r) > (lam - 2 - 2 eps) r - eps - 2 log2(2r+1).
  The order of the two gap lengths along the cycle is arbitrary and m is
  unbounded. [map: T]
status: proved
tier: 1
depends_on: []
created: 2026-11-29T07:02:49Z
updated: 2026-11-29T08:16:58Z
---

# theory/g0_cycles/L13484_equal_run_cycle_kernel_floor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/_proof|_proof]]: Proof of the kernel floor: the 2-adic seed identity for a circuit
start, the integer attached to a kernel vector, its size and its
valuation, the no-carry step, the rigidity of the periodic series, and
a pigeonhole bound for a short kernel vector.

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/_index|evidence/]]: Exact checks of each step of the kernel floor's proof, the seed
identity, the integer of a kernel vector with its size and valuation,
the no-carry step and rigidity, and of both claims in the form they
take on integer cycles of the maps 3x+d, with one control.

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
**long gap**). Let m be the number of circuits in one least period and
`m1` the number of long gaps among them; read `gcd(m, 0)` as m.

Fix a circuit start `x_0`. For `i >= 0` let `zeta_i = 1` when the i-th
circuit from `x_0` has a long gap and `zeta_i = 0` otherwise, continued
with period m, and let

    z_j = zeta_0 + ... + zeta_(j-1)    (z_0 = 0).

For an integer `r >= 1` the **kernel lattice** `Lam_r` is the set of
integer vectors `q = (q_0, ..., q_(2r))` with

    sum_{i=0}^{2r} q_i 2^(z_(n-i)) = 0    for n = 2r+1, ..., 3r.

For `q` in `Lam_r` and `n >= 0` put

    gamma_n(q) = sum_{i=0}^{2r} q_i 2^(z_(3r+1+n-i) - z_(n+r+1)),
    Gamma(q) = max_n |gamma_n(q)|,    |q|_1 = sum_i |q_i|.

The exponents are nonnegative, so each `gamma_n(q)` is an integer, and
the sequence is periodic in n, so the maximum exists.

**Claim (i), one kernel vector.** If `q` in `Lam_r` is nonzero,
`Gamma(q) < 2^lam` and `2r < m / gcd(m, m1)`, then

    3^((2r+1)k) |q|_1 (x_0 + (2r+1) 2^(z_(2r))) > 2^(lam (3r+1) + z_(r+1)).

**Claim (ii), explicit form.** If `(2r+1)^2 16^r <= 2^lam` and
`2r < m / gcd(m, m1)`, then the least element `x_min` of the cycle
satisfies

    log2(x_min + (2r+1) 4^r) > (lam - 2 - 2 eps) r - eps - 2 log2(2r+1).

Nothing is assumed about the order in which the two gap lengths occur,
and there is no upper bound on m.

**Size of the bound.** The condition `(2r+1)^2 16^r <= 2^lam` allows r
up to `lam/4 - O(log lam)`. With such r the right side of (ii) is
`lam^2 / 4 - O(lam log lam)`, quadratic in k. Claim (ii) also requires
`2r < m / gcd(m, m1)`, so its right side is below
`lam m / (2 gcd(m, m1))`: only cycles with `m / gcd(m, m1) > 2r` for r
near `lam/4` reach the quadratic size, and a cycle with
`m / gcd(m, m1) <= 2` gets no bound from claim (ii).

**Standing and dependencies.** Proved, tier 1. The proof uses no other
claim and no published result. The one auxiliary fact it needs, a small
integer solution of a linear system, is proved on the proof page by the
pigeonhole principle. On 2026-11-29 a fresh-context reviewer (Claude
Opus 5.5), not the author and given only its assignment, the review
contract and a frozen extraction of this claim, was charged to refute
it and returned the verdict **refutation-failed**. A separate
fresh-context grader (Claude Opus 5.5), distinct from the author and
the reviewer, graded the report **pass**, accepted that verdict and
asserted tier 1 as of 2026-11-29 on the conditions its grade lists.
[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/_index|The filed record]]
holds the report, the grade and their programs. The reviewer and the
grader were each shown, unasked, a general instruction file for agents
that carries no mathematics and nothing about this claim; the grader
ruled that exposure immaterial. No Lean declaration covers the claim.

**Where the text differs from the reviewed text.** The review read the
statement field and the Statement section of this page, the proof page,
the evidence index and the evidence program as they stood on
2026-11-29; the record keeps a snapshot. The statement field is
unchanged. The grade made eight corrections a condition of its tier and
offered one more, each word for word and none in the statement field.
All nine are made, and no other reviewed text has changed:

- this page, "Size of the bound", and the proof page, section 9: a
  passage added on the second hypothesis `2r < m / gcd(m, m1)`, without
  which claim (ii) gives no bound;
- proof page, section 10, "What is used": integrality enters through
  `x_0`, and the sign of the cycle is also used to make the least
  element a circuit start;
- proof page, last sentence: replaced by a list of what the evidence
  checks and what it does not;
- evidence index, Scope: a passage added, saying that on the cycles
  checked the two checks of the claims' own inequalities hold by one
  term alone and cannot detect an error in the proof's steps;
- evidence index, item 3: the 136 words show only that the lower bound
  of the rigidity step cannot be raised to m, not that the claim needs
  the factor `gcd(m, m1)`;
- evidence index, item 4, and the program's docstring: the control
  counts `I_0 = 0` or a valuation "different from" that of the first
  nonzero term, where the text said "above";
- evidence index, item 1, and the program's docstring: "two circuit
  starts each" became the least start and the start of index `m // 2`,
  one start when they coincide;
- evidence index, items 2 and 3: the counts up to rotation added.

The grade quotes the old text of the correction to item 3 with other
line breaks than the reviewed text has; the same words were replaced.

**Significance.** The floor is uniform in the number of circuits and in
the order of the gaps. It is a statement about this family only.
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] is
context, not an input or a conclusion.
[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/_index|L13483]]
gives a weaker floor for the same family with no condition on
`gcd(m, m1)`, and
[[theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling/_index|L13485]]
combines both with an upper bound for the least element. For comparison
only:
[[theory/g1_tower/L757_first_discrepancy_collision/_index|L757 uses the same kind of first-term valuation argument]]
for a different series, under a separation condition on its first
discrepancy; it is not an input here.

**Where the argument stops.** Claim (i) needs `Gamma(q) < 2^lam`. For a
kernel vector with larger `Gamma(q)` the evaluation can vanish only if
an integer sequence `t_0 = 0`,
`2^(lam + zeta_(N+r+1)) t_(N+1) = 3^k t_N + gamma_N(q)` exists for all
N, and nothing here excludes that. The
[proof page](_proof.md) states this in its last section.

**Relation to the literature.** A search on 2026-11-29 of the held
papers on cycles and of the web found no source that states these
bounds or the family, and no use, for cycles of this map, of a 2-adic
series with an auxiliary polynomial, of the pigeonhole construction of
a small solution, or of a no-carry valuation argument. The circuit
recurrence is
[[../library/simons_de_weger_2010_mcycles_bounds/_index|the chain equation of Simons and de Weger]]
with equal run lengths. Published results exclude these cycles when
they have at most 91 circuits
([[../library/hercher_2023_no_mcycles_91/_index|Hercher's Theorem 23]]).
For `k <= 15` the computation reported by
[[../library/barina_2025_improved_verification_limit/_index|Barina]],
convergence of every start below `2^71`, is a stronger floor than claim
(ii) at any level; from `k = 16` on, the largest level with
`(2r+1)^2 16^r <= 2^lam` passes it, for the cycles to which claim (ii)
applies at that level. Steiner's 1977 paper on cycles with one circuit
was not read.

**How to verify.** Read [_proof.md](_proof.md). Then rerun the evidence
from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/main.py

The [[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/_index|evidence index]]
states what the run checks. No positive cycle in the family is known, so
the run checks steps of the proof on integer cycles of the maps `3x+d`
with the same circuit structure. The evidence index and the last
section of the proof page say which steps it checks, which it does not,
and why its two checks of the claims' own inequalities cannot fail on
those cycles. Those finite checks accompany the proof; they do not
replace it.

## Roadmap

No mathematical gap remains in the two bounds. Three limits are on
record:

- Both bounds need `2r < m / gcd(m, m1)`. A cycle in which half the gaps
  are long has `m / gcd(m, m1) = 2` and gets no bound from this claim.
- The evidence tests the steps of the proof, not the claims' own
  inequalities: on the integer cycles of the maps `3x+d` those
  inequalities hold by size alone.
- For a kernel vector with `Gamma(q) >= 2^lam` the argument stops, as
  "Where the argument stops" says.
