---
name: research/models_computation/odd_coset_residuals/evidence
desc: "Exact reconstruction, parity-gap searches, complete cousin repetitions, and finite checks of the one-block concentration bounds."
tags: []
sources: []
created: 2026-10-26T14:42:23Z
updated: 2026-10-26T14:42:23Z
---

# research/models_computation/odd_coset_residuals/evidence

[[research/models_computation/odd_coset_residuals/_index|..]]

[[research/models_computation/odd_coset_residuals/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/odd_coset_residuals/evidence/main.py
```

The deterministic entry point uses Python integer and rational arithmetic
and the shared `tools.Checker`. It needs no external files or numerical
tolerances and finishes in a few seconds. Failure returns nonzero,
including under Python optimization.

It reconstructs $(1,2,2)$ from each cyclic rotation, the full conductor,
and both block quotients; exhausts the distinct signed odd and even-sum
boxes; and checks the stated unit-shift witness. Both directions of
L5460 are exercised on the rotation and extended lists, with input
coefficient boxes $\{-1,0,1\}^N$ for the forward direction and
$\{-2,-1,0,1,2\}^N$ for the reverse.

The controls use the complete $3x-1$ word $(1,2)$ and $5x+1$
word $(1,1,5)$, repeated 1, 2, 3, 5, 8 and 20 times. Each list
is reconstructed over its own unreduced conductor. Dynamic programming
counts subset sums with cardinality parity, and computes the exact
nonzero same-parity gap, opposite-parity gap, maximal atom, collision
probability and nonzero same-parity difference probability below two.
The generalized block quotients are checked from their literal identities.
The twenty-entry unit list checks the sharp binomial point mass and
the boundary gaps one and two.

For every $2\le K\le14$ with
$2^{\lceil K\log_2 3\rceil}/3^K<3/2$, it reconstructs the
one-block word and checks positivity, the affine geometric formula,
fixed-cardinality subset-sum injectivity, and both concentration bounds
on both lists. The ceiling is computed by integer bit length. The
selected lengths are $3,5,6,8,10,11,13$. At selected lengths through
eight, exact lazy convolutions also check the general point bound at
$\mu=1/3,1/2,1$. A four-set family checks that Kleitman's
combinatorial contrapositive can return only even cardinality
differences.

These finite checks test the implementations and named witnesses.
The infinite proofs of
[[theory/models_computation/L5460_unit_shift_odd_residual/_index|the unit conversion]]
and
[[theory/models_computation/L5461_one_block_concentration_failure/_index|the concentration counterfamily]]
are in the claims. This entry point does not verify any source proof
or uniform residual selection for arbitrary words.
