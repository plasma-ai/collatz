---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/finite_tests
title: "Exact finite tests of later depth selection"
desc: "Finite selectors, inverse trees, delayed exits and complete original-source price words with their precise scope."
tags: []
sources: []
created: 2026-10-27T01:30:50Z
updated: 2026-10-27T01:30:50Z
---

# Exact finite tests of later depth selection

***

The local selector imposes more than the future-exit requirement. For

    x=32q-1,  y=17q-1,  q positive odd,  D(x)=15,

ask for a synchronous cut s with D(T^s y)<=15,
K_y(s)/K_x(s)<=9/10, and (T^s y+1)^2>=y+1. The original pole ratio is
17/32. `direct_depth_local_test.py/json` checked all odd q<65536:
32768 inputs, 32700 qualifying full pd inputs, 31844 immediate successes,
856 successes requiring a later cut, and no failures. All those paths were
verified to enter the 1,2 cycle. The finite test does not assert divergence
or a uniform stopping theorem.

`direct_depth_inverse_stress.py/json` builds complete high-D inverse trees
from all 1022 qualifying depth-six boundary roots 64q-1 with odd q<2048.
It visits 4804 vertices, with maximum inverse depth 16 and no truncation.
The independently fixed random sample in `direct_depth_inverse_stress_large`
uses seed 5284560 and 4096 odd 48-bit parameters: 4086 qualifying roots,
19218 vertices, maximum inverse depth 16, no truncation, no selector
failure on qualifying 17/32 pairs. The bounds are measurements only.

The engineered inputs are

    y=2^{r+7}-2, x=32(2^{r+7}-1)/17-1,
    r in {1,9,17,33,65,129,257,513}.

Every tested x has full D=15. The first qualifying output cut is r+2,
with D=15, still within the paid cap and before any input prefix multiplier
falls below one. These finite examples refute an inference of a small
uniform delay from the inverse samples. No all-r full-envelope assertion is
made. Their exact inputs and results are in `direct_depth_engineered.json`;
the reproducer is `direct_depth_engineered.py`.

Under L4563, the square-root height and same-cut budget gates are
diagnostics, not consumer requirements. Passing them on convergent histories
does not establish future exit existence on a hypothetical divergent companion.

## Complete-price controls

`depth_price_roundtrip.py` checks the valuation congruence in
[[theory/g2_divergence/L4565_full_price_depth_obstruction/_proof|L4565's proof, equation (2)]]
by modular exponentiation, retaining K
as an exponent. It does not allocate the enormous 2^K. It also constructs
small ordinary instances directly: choose odd h with
v_3(2048h-1)=r, verify the full root envelope by the proved finite horizon,
and check every literal inverse edge, every prefix price, the independently
computed full endpoint envelope, and every forward completion budget. The
small roots are also followed exactly to one; their termination counts are
retained. Their convergence is not inferred from a finite depth cutoff.

For r=10,12,16,24,32,40,64,96,128 the tests pass. At r=40 the root is
77 bits, the final price is about .5994, the final D is 72, and the
cubic-price potential gain is about 8.10. At r=128 the root is 214 bits,
the final price is about .8615, D is 232, and the gain exceeds 10^14.
Exact roots, sources, prices, costs and gains are retained in the JSON.

L4565 proves the all-parameter convergent family. The small
instances independently check the same finite-word algebra. Their varying
roots are not one common positive integer. All examples eventually have
shallow exits, so none refutes the desired future-exit supplier.

## Original-source word replay

The credit estimate is checked on the eight retained inverse words for
original input1173343695007 and companion938243579647, and on L4515's
separate expensive-excursion word: 186 vertices in nine words. The
root normalization uses the exact endpoint ratio and retains every
original input prefix multiplier. It does not rerun the earlier
positive-gap optimization or inverse-tree search. The separate word
starts at37179/16384, reaches51/2, and ends at139264/177147.

All helper names refer to this owner's evidence/util/ and their generated
JSON files to ignored evidence/output/. The exact sample and ordinary
price witnesses are retained in evidence/assets/. Read
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/evidence/_index|the complete rerun contract]].
