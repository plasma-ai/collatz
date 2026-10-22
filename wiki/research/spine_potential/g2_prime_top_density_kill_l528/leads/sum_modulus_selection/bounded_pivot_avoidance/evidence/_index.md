---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/bounded_pivot_avoidance/evidence
desc: |
  Exact replay of the qualifying r=613 prefix and its bounded cyclic
  chart, prime character, ten-coordinate escaping minimum and lift.
  Integer inequalities certify the all-pivot volume comparison.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T20:34:58Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/bounded_pivot_avoidance/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/bounded_pivot_avoidance/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/bounded_pivot_avoidance/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/bounded_pivot_avoidance/evidence/main.py
```

The default and `--quick` run the same complete finite check, taking
about ten seconds. Arithmetic uses exact integers, polynomials and
prime fields, with python-flint on one thread. No files are written.

The driver first reruns the unchanged sibling
`restricted_minima/evidence/main.py` against its retained
`assets/interleaved.json`: all literal signs, the complete signed scan,
actual jump, independent recurrence minimality ranks, full/untrapped
ranks, primitive quotient and all-witness lower bound are rechecked.
That driver imports the unchanged sibling
`primitive_order_basis/evidence/util/primitive.py`. Both drivers use
the repository's `tools.Checker` and `evidence_parser`; their shared
implementation is `tools/core/harness.py`. These are the local input
and implementation dependencies; no child artifact, external paper,
cached result or private file is used.

The new computation reconstructs every polynomial remainder and every
pivot coefficient in formula (2), certifies the strict 8/5 bound,
checks the complete residue support and its total absolute value eight,
and reconstructs the balanced escaping vector. It checks exact
integrality, the original convolution equations, preservation of the
sum and reduction modulo G, all binary height inequalities, and the
integer inequality used in (5). It also compares a zero-residue free
unit with its actual lifted sum: the sum of free coordinates is not
the prime character.

The proof of the minimum in (4) uses the complete support and formula
(3), not a search through candidate vectors. Likewise (5) is a proved
consequence of the replayed all-witness bound and parity/Hadamard;
the program does not enumerate pivots. Perturbations of a residue and
of the final kernel vector must fail their exact guards. All failed
obligations give nonzero exit status, including under `python -O`.

The finite inputs are shared deliberately with their existing owner.
No old evidence is changed. These checks confer author standing only
and prove no unbounded-level selector estimate.
