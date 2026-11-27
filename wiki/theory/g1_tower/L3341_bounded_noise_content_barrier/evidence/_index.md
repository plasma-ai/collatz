---
name: theory/g1_tower/L3341_bounded_noise_content_barrier/evidence
desc: |
  Exact cofactor induction checks and direct rational constant determinants for bounded binary noise, with multiplier and sign controls.
tags: []
sources: []
created: 2026-10-26T15:41:08Z
updated: 2026-10-26T15:41:13Z
---

# theory/g1_tower/L3341_bounded_noise_content_barrier/evidence

[[theory/g1_tower/L3341_bounded_noise_content_barrier/_index|..]]

[[theory/g1_tower/L3341_bounded_noise_content_barrier/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3341_bounded_noise_content_barrier/evidence/main.py
```

The driver uses the installed python-flint and tools.Checker, with no
external inputs. It constructs the two binary sequences modulo 3 and 5,
checks both determinant cofactor identities and prefix consistency,
checks B_N through N=80 and A_n through n=81, and compares the formula
with independently expanded rational moment determinants at n=3,...,12
for both offset signs. A ramp control verifies that the leading minor
test distinguishes a structurally different tape. Expected runtime is
a few seconds. Every failed check returns a nonzero exit, also under
Python optimization.

These are finite algebra checks. The infinite induction and formal H1
argument are in the proof; this driver proves no integer realization,
all-prime gcd rate, or asymptotic primitive margin.
