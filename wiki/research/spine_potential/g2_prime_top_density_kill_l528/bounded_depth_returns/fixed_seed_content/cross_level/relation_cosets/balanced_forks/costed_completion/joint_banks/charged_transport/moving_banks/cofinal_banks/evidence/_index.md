---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/evidence
title: Cofinal-bank exact evidence
desc: |
  Reconstruct full contents, rank and saturation formulas, charged price minima, delayed failures and controls.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:32:04Z
---

# Cofinal-bank exact evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/evidence/main.py
```

Expected runtime is several seconds to a minute. The full check uses integer
and rational arithmetic with the repository's SymPy dependency. It reconstructs
all inputs from the source integers and finite ranges in `util/`; no cached
success or scratch input is read. Disposable results go only to ignored `output/`.
The entry point uses `tools.Checker`; explicit helper exceptions remain active
under optimized Python.

The helpers import the retained arithmetic, kernel and lattice implementations
from `moving_banks/evidence/util/`, resolved relative to these files. The
universal proofs are L4334--L4337. These computations check finite formulas
and the exact counterexamples; no tested nonperiodic prefix is asserted to
diverge or to satisfy the full-future H2 condition.

- `transport.py` reconstructs 9605 triple banks, 1712 tied identities, 3018 mixed-tie valuations, 2083 exchanges and 10415 common-shift identities, plus signed and quinary controls.
- `rank_forcing.py` checks 32 unique-minimum image indices, 79 dyadic separation selections and 17 real separation selections against saturated integer kernels.
- `four_exit.py` has 77 prescribed cases: 32 complete original-price enclosures, with ten improvements, and 45 explicit enclosure skips. Only the complete cases support optimum claims.
- `dominance.py` is a finite quinary control of the conditional fixed-front asymptotic direction; its approximate diagnostics are not proof inputs.
- `side_tests.py` checks qualified residue inequalities, rational and periodic controls, finite climbing minima and inverse trees.
- `lattice_transport.py` reconstructs 58 main-map and 15 control banks, coefficient and image defects, and exact split minima.
- `output_transport.py` and `direction_transport.py` each complete 24 price comparisons. The latter includes every integral scalar of a primitive output direction.
- `delayed_failure.py` has 36 cases: 35 constructed odd genuine banks and one explicitly exhausted finite exit list. Imposed vanishing, actual failures, dyadic contents and cycle controls are checked.
- `delayed_short.py` completes fifteen full-kernel odd genuine price minima and compares each with its exact source-zero direction minimum. These are price minima, not maximum-Q assertions.
- `accounting.py` reconstructs the weights and checks the gain identity at 72 nonzero first and later shifts.

A failed identity, content, integrality, guard, named optimum or declared complete
enclosure fails the program. A documented exploratory skip is not a negative
mathematical verdict. The three-map positive cycle and signed cycle can have
genuine forms with every shifted evaluation zero; the five-map uses the changed
correction and shifted residue class. These controls prevent finite evidence
from replacing the ordinary-integer occurrence hypotheses.
