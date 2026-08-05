---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/one_defect_uck_rung/evidence
desc: |
  Machine evidence for the one-defect rung: the identities the route
  consumes, re-verified on freshly generated data (block identity,
  six-monomial collapse, the (7,11) twin), the infinite-tail and
  cyclic-invariance lemmas that make a bounded enumeration
  exhaustive, the five-step exclusion battery at small cells, the
  size step's soundness checks, the exact scan reproducing the
  one-defect census with the K-bounded-domain infiniteness witness,
  and the exact negative-conductor m-bound check behind S3.
tags: []
sources: []
created: 2026-07-29T23:09:21Z
updated: 2026-08-05T21:00:58Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/one_defect_uck_rung/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/routes/one_defect_uck_rung/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/one_defect_uck_rung/evidence/m_bound_negative_conductor/_index|m_bound_negative_conductor/]]: Exact check of S3, the negative-conductor m-bound: over the census
tuple rule at K = 2..40 (5,705,210 tuples), every D(C) < 0 tuple has
D(C') > 0 and m - 1 <= M(k,h,k',h'), with zero violations, the bound
attained on 39,048 tuples, and max m = 20 in the stratum. RESULT
SOUND.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/one_defect_uck_rung/evidence/main.py|main.py]]:
Nine exact-integer checks -- the four identities the route consumes, the two
lemmas that bound the enumeration, the battery run exhaustively at `K <= 14`,
and the two soundness checks on the size step's sufficient conditions; exit 0
= every check passes; writes `output/results.json`.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/one_defect_uck_rung/evidence/parameter_bounded_scan/_index|parameter_bounded_scan/]]: Exact scan reproducing the one-defect census (52,921 configurations,
zero positive integral hits), verifying the infinite fixed-K family
(1, h+1, h+1) over its first 100 members, and reconstructing the twin
fixture (K,A,Delta,S) = (7,11,-139,2363), mirrored minimum 17.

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

Two lemmas make a bounded enumeration exhaustive over an unbounded family,
and both are checked here rather than assumed. The **infinite-tail lemma**:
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

`parameter_bounded_scan/` is the earlier, independent scan of the same
census ground: it reproduces the 52,921-configuration census and exhibits
the infinite fixed-K family that makes a K-bounded cover table ill-posed.

Integers only, standard library only, deterministic, under a second.

`m_bound_negative_conductor/` is the runnable exact check behind the
route page's statement S3 (the negative-conductor m-bound): over the
census tuple rule at `K = 2..40` it asserts, on every `D(C) < 0` tuple,
both `D(C') > 0` and `m - 1 <= M(k, h, k', h')`, and counts where the
bound is attained. Same contract, its own receipt files, a few minutes
at the receipt bounds.
