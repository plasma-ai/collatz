---
name: research/models_computation/nine_row_independence_l11447
title: Eventual independence through nine rows
desc: "Reported nine-row independence for the cutoff-two matrix of L11447 above an explicit large cutoff. Author-recorded, awaiting independent mathematical review, with no Lean verification. L11447 remains open."
tags: []
sources: []
created: 2026-12-28T06:12:29Z
updated: 2026-12-28T06:12:29Z
---

# Eventual independence through nine rows

[[research/models_computation/_index|..]]

[[research/models_computation/nine_row_independence_l11447/evidence/_index|evidence/]]: Stage M numerical certificate for the reported nine-row independence bound: kernel, trigonometric majorant, Fourier estimates, residual direct averages and an independent audit. Exit 0 means those checks passed. Runtime about half a minute.

[[research/models_computation/nine_row_independence_l11447/stage_c|stage_c]]: At large multiplicative order, every set of at most three rows is independent, and four-row relations are tightly constrained.

[[research/models_computation/nine_row_independence_l11447/stage_d|stage_d]]: A diagonal-class argument extends the sparse-relation restrictions of stage C.

[[research/models_computation/nine_row_independence_l11447/stage_e|stage_e]]: Local rank certificates and spacing bounds for small row supports.

[[research/models_computation/nine_row_independence_l11447/stage_f|stage_f]]: Exact grid spacing and an eventual four-row independence cutoff.

[[research/models_computation/nine_row_independence_l11447/stage_g|stage_g]]: Allowed rotations, Fourier tests, and certified pair costs for six and seven rows.

[[research/models_computation/nine_row_independence_l11447/stage_h|stage_h]]: A seven-row certificate and the resulting cutoffs for supports eight through thirteen.

[[research/models_computation/nine_row_independence_l11447/stage_i|stage_i]]: An eight-row independence argument at an explicit large cutoff.

[[research/models_computation/nine_row_independence_l11447/stage_j|stage_j]]: A nine-row reduction that leaves three exceptional rotation families open.

[[research/models_computation/nine_row_independence_l11447/stage_k|stage_k]]: The signed window test and exclusion of ordinary rotations at nine rows.

[[research/models_computation/nine_row_independence_l11447/stage_l|stage_l]]: Uniform large-prime bounds and restrictions on the remaining exceptional grids.

[[research/models_computation/nine_row_independence_l11447/stage_m|stage_m]]: A common rotation law that excludes the last exceptional families and gives nine-row independence above an explicit cutoff.

***

**This page reports a partial result on
[[theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index|L11447]].**
For primes $p>3$ whose multiplicative order of $8/9$ exceeds $2n$,
and for every binary tape of that claim, the argument gives
independence of every nine selected rows above the explicit large
cutoff in [[research/models_computation/nine_row_independence_l11447/stage_m|stage M]].
A nonzero row relation in that range would then need at least ten
terms. The cutoff is far too large for a practical exhaustive scan.
Smaller sizes, relations with larger support, and full L11447 remain
open. The Collatz conjecture is unresolved by this work.

**Standing.** The statement is reported from the Stage C–M notes
retained here. Those notes record a computer-assisted argument that
was checked locally by its author. The argument awaits independent
mathematical review and has no Lean verification. This page does not
derive the proof afresh and files no independent review, so the
report has no claim tier. The source notes treat the numerical work
as author-recorded. Nothing here promotes L11447, which stays open
on its claim card.

The search behind that open standing used the strings `L11447`,
`ord_p(8/9)`, `cutoff two` and `nine rows` in `wiki/lemmas.md`,
`wiki/research/`, `wiki/theory/` and `library/`. The ledger row for
L11447 is open. The native-arithmetic page that introduced the
matrix records finite tests and failed repairs. No claim card in
the tree states the nine-row partial result.

## What the argument claims

Take the L11447 matrix at cutoff two. Assume $p>3$ and
$\operatorname{ord}_p(8/9)>2n$. Stage M claims that every nine
selected rows are independent once $n$ is at least the displayed
cutoff built from the earlier stage constants. The numerical core
is a common distribution on allowed rotations for the three
remaining exceptional parameter pairs $(m,f)=(4,1)$, $(4,3)$ and
$(12,1)$. The certified upper mean is below $0.777559$ per gap, so
the expected total of 36 gap costs is below $27.992124$, against
the necessary lower bound $28$ for a failure.

The earlier stages supply the reductions this last step uses:
sparse-relation restrictions, grid and lifting arguments, the
eight-row result, the nine-row reduction, the window estimate, and
the large-prime bounds. Each stage note states its own scope and
limits.

## Stage notes

- [[research/models_computation/nine_row_independence_l11447/stage_c|Stage C]],
  [[research/models_computation/nine_row_independence_l11447/stage_d|stage D]]
  and [[research/models_computation/nine_row_independence_l11447/stage_e|stage E]]
  restrict sparse relations.
- [[research/models_computation/nine_row_independence_l11447/stage_f|Stage F]],
  [[research/models_computation/nine_row_independence_l11447/stage_g|stage G]]
  and [[research/models_computation/nine_row_independence_l11447/stage_h|stage H]]
  develop the grid, lifting and rotation arguments.
- [[research/models_computation/nine_row_independence_l11447/stage_i|Stage I]],
  [[research/models_computation/nine_row_independence_l11447/stage_j|stage J]],
  [[research/models_computation/nine_row_independence_l11447/stage_k|stage K]]
  and [[research/models_computation/nine_row_independence_l11447/stage_l|stage L]]
  give the eight-row result, the nine-row reduction, the window
  estimate and the exceptional-grid restrictions.
- [[research/models_computation/nine_row_independence_l11447/stage_m|Stage M]]
  assembles the nine-row argument.

## How to verify

The Stage M numerical certificate is the entry point
[[research/models_computation/nine_row_independence_l11447/evidence/_index|evidence]].
From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nine_row_independence_l11447/evidence/main.py
```

A successful run rebuilds the kernel, transforms, Fourier bounds,
residual direct averages and the independent audit, then checks the
declared counts and peaks. It uses only the repository Python
environment. The earlier stage programs and their exact inputs are
retained beside that entry point. Running them does not replace a
mathematical review of the reductions.

The existing finite all-prime tests on the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/span_and_native_prices/native_arithmetic|native construction]]
remain finite evidence for small orders. They are a different
check from this large-cutoff argument.

## What this does not give

The argument does not prove L11447, does not treat nine-row
relations below the cutoff, and does not treat supports larger
than nine. It does not bound prime multiplicities or the required
odd representative in the native consumer toward L528. Independent
mathematical review is still required before any stronger standing
is recorded.
