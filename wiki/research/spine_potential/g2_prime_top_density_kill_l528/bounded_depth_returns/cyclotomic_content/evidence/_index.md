---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content/evidence
desc: Exact finite composition census, symbolic Phi4 checks, complementary calibration, and arithmetic counterexamples.
tags: []
sources: []
created: 2026-10-25T02:44:37Z
updated: 2026-10-26T04:56:27Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content/evidence/fixed_seed/_index|fixed_seed/]]: Finite boundary-family replay, exact signed switches and endpoints, integer controls, and explicitly scoped dyadic lifts.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content/evidence/main.py
```

The deterministic checker uses exact integers, the standard library and the
shared Checker harness. It takes seconds, writes no files, and checks all
ordered pairs of the 128 declared three-run pieces, with proper powers
excluded. It checks exact positive surplus, numerical and symbolic Phi4
divisibility, the stated witness words, every complementary half-word of
lengths 2 through 6, and the character-order and numerical-product
counterexamples. Its source contains all inputs. It does not test infinite
orbits, cofinal occurrence, arbitrary H2 excursions, or the symbolic lemma
outside the finite Phi4 examples. Those scopes remain in the written argument.
