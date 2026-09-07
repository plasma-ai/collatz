---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence
desc: |
  Rerunnable exact checks for the one-defect route: block and transfer
  identities, tail and cyclic transport, S1-S3, the original battery,
  uniform-closure constants, residue/CRT predicates, and canonical
  parameter-bounded coverage. The top-level entry point aggregates all
  probes and fails when any probe fails.
tags: []
sources: []
created: 2026-07-29T23:09:21Z
updated: 2026-09-07T11:36:01Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/m_bound_negative_conductor/_index|m_bound_negative_conductor/]]: Exact check of S3, the negative-conductor m-bound: over the census
tuple rule at K = 2..40 (5,705,210 tuples), every D(C) < 0 tuple has
D(C') > 0 and m - 1 <= M(k,h,k',h'), with zero violations, the bound
attained on 39,048 tuples, and max m = 20 in the stratum. RESULT
SOUND.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/main.py|main.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/parameter_bounded_scan/_index|parameter_bounded_scan/]]: Exact scan reproducing the one-defect census (52,921 configurations,
zero positive integral hits), verifying the infinite fixed-K family
(1, h+1, h+1) over its first 100 members, and reconstructing the twin
fixture (K,A,Delta,S) = (7,11,-139,2363), mirrored minimum 17.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/wronskian_transfer/_index|wronskian_transfer/]]: Exact transfer, depth, conductor and CRT checks; rational constants
for the uniform m >= 92 closure; negative-sign cycle controls; and
a cover table with one row per cyclic word in the stated union of
bounded domains. Inputs and expected counts are retained in assets.

***

`main.py` re-verifies rather than records. Every identity it checks is
regenerated from its parameters at run time, so no archived display is
trusted: the block identity on seeded random words plus the classical cycles
of both signs; the six-monomial collapse **display of record** against
`D(C) rho(w')` on the whole 8,010-configuration formal box and a seeded batch
outside it; and the `(K, A) = (7, 11)` twin reconstruction, which exhibits a
`Delta < 0` one-defect cell whose carry IS divisible (`2363 = 17 * 139`) and
whose orbit is the 17-cycle under `(3n-1)/2^v`. That last check is why every
statement on this route names its `Delta > 0` fence: the mirror statement is
false, with a witness.

The route proves the tail and cyclic lemmas algebraically; these checks
exercise their stated finite scopes. The **infinite-tail lemma**:
on a rotation carrying a maximum-excess block last, `2^max(h,h') >= 3^K`
forces `0 < rho < Delta`, so the excess parameters may be capped at
`floor(log2 3^K)` with nothing lost -- checked with its two intermediate
bounds, at and just past the cap. The **cyclic invariance** of
`Delta | rho(w_{b0})` across defect positions -- checked against literal
per-rotation carries, together with literal primitivity of every word.

The exclusion battery is then run exhaustively at `K <= 14`: zero
configurations have `Delta | rho`, and zero are left undecided by the five
steps (size bound, 3-adic pin, 2-adic pin, CRT join, head/pair fold). Note
what the battery's own bookkeeping means: the size step is evaluated on the
maximum-excess-last rotation and carried to the other defect positions by
cyclic invariance, so it decides those configurations without their
satisfying its inequality.

The last two checks concern the size step's reach. `3^K + V <= 2 Delta`, with
`V = SUM_{b<m} 2^{e_b+g_b} 3^{K-t_b}`, is sufficient for `0 < rho < 2 Delta`;
and when the repeated circuit's conductor `D(C) = 2^{k+h} - 3^k` is positive,
the bound on `V` telescopes to a form containing **no `m`** -- an inequality
in the cell data and the two circuit conductors alone. Both are checked never
to certify a configuration whose carry lies outside the band claimed; a false
certification is a defect in the inequality, and the check is the guard.

`wronskian_transfer/` is the probe of the decomposition of record
([wronskian_transfer.md](../wronskian_transfer.md)): the general Wronskian
identity and rotation congruence on seeded word pairs, the one-defect
specialization `D(C) rho = r_C Delta + 3^{(m-1)k} W` exhaustively on the
bounded-K core at `K <= 16` and outside it, nonvanishing and the 2-adic
valuation of `W`, Theorem A (`Delta > |W|` on every both-conductors-positive
tuple, a violation being a hard failure), Theorem B (the same above the sign
threshold of the `(+,-)` stratum), the twin and mirror controls on the
`Delta < 0` side where a genuine hit exists, and the cover table over the
union of the core and census box, one row per cyclic word. It also checks
the rational constants and conductor estimates in
[uniform_closure.md](../uniform_closure.md), and compares the exact CRT
interval predicate with direct signed-integer tests. Several seconds.

`parameter_bounded_scan/` is the earlier, independent scan of the same
census ground: it reproduces the 52,921-configuration census and exhibits
the infinite raw fixed-K family `(1, h+1, h+1)`; a bounded-K core under the
tail cap remains a legitimate finite domain. It exits nonzero on any
positive integral hit.

`main.py` aggregates all three sub-probes after its own nine checks and
fails if any sub-probe fails; the S3 driver runs there at `K = 2..30`, its
`K <= 40` receipt being documented on its own index. Several seconds in
all; exact integers and fractions; standard library plus `tools.Checker`;
deterministic. No cached receipt is used as an input.

`m_bound_negative_conductor/` is the runnable exact check behind the
route page's statement S3 (the negative-conductor m-bound): over the
census tuple rule at `K = 2..40` it asserts, on every `D(C) < 0` tuple,
both `D(C') > 0` and `m - 1 <= M(k, h, k', h')`, and counts where the
bound is attained. Same contract, its own receipt files, a few minutes
at the receipt bounds.
