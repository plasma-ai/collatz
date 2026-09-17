---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fibre_count_estimate/evidence
desc: |
  One driver plus a separate verifier for the folding fence: the two
  artificial-modulus fold exhibits (V_1 = V_2 = 2047 = 2^Delta - 1 at
  q = 2^17 - 1; V_1 = V_2 = 16383 at q = 2^22 - 1 with factor-local
  condition counts 2, 6, 6, 8 at local orders 2, 11, 11, 22), the
  exhaustive census of all 75 primitive supercritical {1,2}-patterns
  of length <= 8 with M > 1 (zero full-fold reduced conductors), and
  the fold audit |F_2 mod ord_q(2)| = 2L at all fourteen decided rows
  with order certificates.
tags: []
sources: []
created: 2026-08-01T01:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fibre_count_estimate/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fibre_count_estimate/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fibre_count_estimate/evidence/main.py|main.py]]: ...

***

The folding-fence battery: one driver and one independent verifier,
run together by main.py into a temporary directory and exiting 0
only when the two fold exhibits with their factor-local grading, the
75-pattern census with zero full-fold hits, and the fourteen-row
fold audit with order certificates all reproduce. No outputs are
committed; the fence figures regenerate on demand.

`util/fence_driver.py` and `util/fence_verify.py` import `numpy`,
which is not in the repository's dependency groups; `main.py` runs
both under its own interpreter, so supply it on the command line.
From the repository root:

```sh
uv run --no-sync --with numpy python collatz/research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fibre_count_estimate/evidence/main.py
```

The battery takes a few seconds.
