---
name: research/g0_cycles/higher_support_literal_descent/evidence
desc: "Exact transport certificates, block checks, failed repairs, ordinary controls and the finite binary-placement census."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:34:45Z
---

# research/g0_cycles/higher_support_literal_descent/evidence

[[research/g0_cycles/higher_support_literal_descent/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/evidence/main.py
```

The full check takes a few minutes on a contemporary CPU, uses one
thread and well below 4 GiB, and writes no files. Add `--quick` for
the smaller census, which takes seconds. Both modes retain all
explicit witnesses, counterexamples, controls and finite block checks.
The shared `Checker` and explicit arithmetic guards remain active
under `python -O`; failure returns nonzero.

## Retained inputs and scope

`assets/witnesses.json` holds four transport certificates and four
binary-placement witnesses. These are inputs, not success logs.
Every carry, phase, literal valuation, final return, conductor,
mass row and primitive-rank comparison is recomputed. The coefficient
check evaluates the displayed rational coefficients rather than
trusting a prior matrix solve.

The checks supplement the written proofs of
[[theory/g0_cycles/L2530_corrected_full_row_transport/_index|corrected full-row transport]]
and [[theory/g0_cycles/L2531_dyadic_block_maximum_descent/_index|restricted dyadic descent]],
test the open
[[theory/g0_cycles/L2532_full_conductor_binary_placement/_index|placement claim]],
and supply the exhaustive 117-choice refutation of
[[theory/g0_cycles/L2533_positive_block_zero_sum_lift/_index|positive-block zero-sum lifting]].
They also recompute the singleton fibers, missing carry levels,
offset-59 minimum, fixed-slope translation obstruction, direct H
extension failures, expanding-block counterexample and grouped-reset
failures in the
[[research/g0_cycles/higher_support_literal_descent/repairs|repair analysis]].

All block compositions and all phase-envelope inequalities are checked
exactly for $2\le r\le101$. The all-r proof is written on L2531;
the finite range does not replace it. For every named ordinary
control, exact rational elimination solves the full-row matrix for
each eligible target. H is tested at every source phase. Binary
candidates use the control's actual multiplier, forcing, positivity,
integrality and primitive rank.

## Full census domain

The V sources use positive run lengths of sum R, up to rotation, and
only primitive source run words are admitted. The cells are:

- N in $\{2,4,6,8\}$, R a positive multiple of three at most 18,
  with $R\ge N$ and $D=2^{3R+2N}-3^{2R+N}>0$.
- N equal to 10 and R in $\{12,15,18,21,24\}$.

Sources whose reverse dictionary already preserves the conductor are
removed. The remaining 89,312 singular sources are tested against
all 6,007,232 binary target necklaces in these cells, allowing zero
runs and repeated targets. All admit a target retaining their full G
and lowering the original primitive rank. The checker also verifies
that none of these sources has $G=D$.

`--quick` omits the five N=10 cells: its exact totals are 2,564
singular sources and 90,705 targets. It is not a full-census warrant.

Target run necklaces are enumerated as positive compositions of
$R+N$ into N parts, then one is subtracted from each part. Their
count is checked separately in every cell by Burnside's formula

$$
\frac1N\sum_{d\mid\gcd(R,N)}\varphi(d)
\binom{(R+N)/d-1}{N/d-1}.
$$

Small cells are independently enumerated as compositions and compared
with the necklace generator. The encoding is unambiguous: each 1
and its following 2 form P, and all remaining twos are E. Thus a
run period p gives binary-word primitive period $Kp/N$. The V cuts
are uniquely marked by exponent 3, so primitive source run words
give primitive source exponent words. Hard witness periods are also
checked directly on the expanded words.

Maximum comparisons use the integer carry recurrence
$n_{i+1}=(3n_i+D)/2^{e_i}$, with divisibility, parity and closing
guards. No floating-point trajectory decisions enter the census.
Targets are enumerated once per cell and minimized separately for
each G, then all sources with that G are compared with the minimum.
Expected counts detect omitted or duplicated cells.

## Limits

These are author checks, not independent verification or Lean
certification. A successful finite census does not prove L2532.
Ordinary offset controls are distinguished from unit forcing, and
no tested rational source is the hypothetical ordinary unit source.
No computation establishes arbitrary-source grammar coverage.
