---
name: theory/g1_tower/L3449_paid_positive_coset/evidence
desc: Exact positive-cone, compatibility, sign and Gaussian counterexample replays.
tags: []
sources: []
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# theory/g1_tower/L3449_paid_positive_coset/evidence

[[theory/g1_tower/L3449_paid_positive_coset/_index|..]]

[[theory/g1_tower/L3449_paid_positive_coset/evidence/main.py|main.py]]: ...

***

The default checks nine retained integral cone witnesses, their actual
contact and evaluations, and independently reconstructed l1 affine and
Gram-Schmidt bounds. The windows are alternating, seeded and binary at
(D,L,J)=(80,153,0),(80,157,0); binary at (160,309,0),(160,317,0);
and the nonword rational control at (80,145,8). The binary generator is
deterministic and checks every required mod-three determinant choice.

Additional checks rebuild the specified primitive compatibility pivots,
six degree-160/320 zero-free-variable specializations, five Gaussian
sign/lift examples, four constant-one binary representatives, the finite
real-gap counterexample, two prefixes of the infinite real-gap control,
eight rational periodic finite realizers, and coupled Gaussian orders
4,8,12,16,20 with a proved infinite-tail cutoff. The exact restricted
constant-one cover is checked at (160,289,16) and (320,577,32).
Unrestricted witnesses lacking a retained homogeneous basis receive no
covering verdict. The negative results concern only their stated families.

Required witnesses live in assets/. The Gaussian lift reconstruction uses
the pure algebra functions in the existing L3442 evidence entry point by
repository-relative path. Other helpers are local under util/. Arithmetic
uses Python integers and fractions and python-flint from the repository
environment. No floating-point comparison decides a mathematical check.
The checker works with Python optimization enabled. This is author
evidence, not independent review and not an asymptotic supplier proof.

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3449_paid_positive_coset/evidence/main.py
```

The full replay takes seconds to a few minutes depending on hardware.
`--quick` omits degree-320 compatibility/unit tests, Gaussian sign orders
6,8,12 and all coupled Gaussian systems; it does not certify the full grid.
Reconstructed outputs go only to ignored output/. A failed obligation exits
nonzero, including under `python -O`.
