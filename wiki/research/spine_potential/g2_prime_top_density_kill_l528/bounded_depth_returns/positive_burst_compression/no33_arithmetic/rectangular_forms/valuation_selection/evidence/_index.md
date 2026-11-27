---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/evidence
title: "Exact valuation-selection evidence"
desc: "Original-form witnesses, complete quotient indices, exhaustive order-two panels, and multiplier and sign controls."
tags: []
sources: []
created: 2026-10-28T05:03:04Z
updated: 2026-10-28T05:06:14Z
---

# Exact valuation-selection evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/evidence/main.py|main.py]]: ...

***

This entry point checks finite evidence for
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/_index|the valuation-selection sketch]] and its
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/limits|failure scopes]]. It supports the computations attached
to L9933, L9935, L9936, L9937 and L9939; it does not establish either
open cofinal assertion L9934 or L9938, or L528.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/evidence/main.py
```

The default run takes a few minutes, uses one FLINT thread and less than
4 GiB. `--quick` reduces the three panels described below and is not a
substitute for the full census. The checker also works with `python -O`:
all failure guards use explicit exceptions, not Python assertions.

## Inputs and certificates

`assets/witnesses.json` retains 38 complete integer vectors with their
binary prefixes, three expensive same-word prefix witnesses, and six
extremal inputs from the exhaustive order-two panels. The carry vectors
were obtained by integral congruence-kernel reduction. Their acceptance
uses direct replay of the original rational equations and evaluations,
not a saved success flag or a heuristic interpretation of a reduced basis.
The existing `refinements/evidence/assets/cone.json` holds the separate
$n=6$ cone-failing witness; it is read directly, without copying it.

`util/forms.py` constructs finite rational partial sums and retains the
unreduced denominator $3^E$. Saturation and image bases are certified by
unimodular Hermite transformations. The common zero fibre is removed by
an exact Schur complement. Every congruence-image index is computed and
charged before exact Gauss reduction of the binary Gram form. The reduced
form certifies a shortest projected norm, not a short integral representative.
The shared `rectangular_forms/evidence/util/rectangular.py` supplies matrix
and word construction; original-equation witness replay is separate.

## Declared finite coverage

| Check | Default scope | Quick scope |
| --- | --- | --- |
| Original vectors and zero-pair factor repair | 38 vectors; all 20 zero pairs repaired; retained $n=6$ witness | Same |
| Reverse decoder | All 4096 prefixes of the order-two retained witness, three same-word witnesses, all 64 local short-vector windows | Same |
| Quotient cuts | Center and Thue--Morse, $n=3,4,6,8,10$, six cuts: 60 forms | $n=3,4$: 24 forms |
| Direction change | Center, Thue--Morse, pure ramp, period two, $n=4,6,8,10$: 16 tests | $n=4$: 4 tests |
| Local windows at $n=2$, $j=6$ | All $2^{12}=4096$ windows | Every 64th binary code: 64 windows; retained extremes also replayed |
| Complete early prefixes at $n=2$ | All 4096 prefixes for each of two local words: 8192 cases | Every 64th code: 128 cases; retained extremes also replayed |
| Pencil prices and multiplier controls | Exact power comparisons through $n=16$; ternary and quinary area identities; six native cycles | Same |
| Content and nonunit-index failures | Four support/content tests, $n=8,12$; the center-defect ladder at $n=3$ | Same |

The word families are defined by the held helper: the center word has
its single defect at $M$, the ramp is zero, period two is $i\bmod2$,
and Thue--Morse is $\operatorname{popcount}(i)\bmod2$.
Only the center defect moves with the order; it is a stress family.
All reported inequalities use integer or rational comparisons. Decimal
logarithms in the research discussion are explanatory and do not decide a test.

The quinary control charges $5^E>2^V$. The signed and multiplier controls
reconstruct native cycles for $3x-1$ and $5x+1$. Neither real convergence
nor the formal area identity is treated as an orbit exclusion.

## Reproduction boundary

A successful run verifies precisely these finite inputs and algebraic
identities. The uniform mathematical implications require reading the
linked proofs. No independent review, Lean proof or new verification tier
is supplied by this checker. Its files and mathematical inputs are all
within the repository; it reads no private scratch data or historical revision.
