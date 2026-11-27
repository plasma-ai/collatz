---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/evidence
desc: |
  Exact replay of two-contact images, both boundary characters, legal
  positive lifts, Schur counterexamples and shadow/descent controls.
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:10:52Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/evidence/main.py|main.py]]: ...

***

Run the complete check from the repository root:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/evidence/main.py

The expected runtime is several minutes with peak memory below
4 GiB. The inputs are the explicit parameter tuples in the helpers,
not saved output. Dependencies are the repository environment,
Python integer and rational arithmetic and python-flint.
The same command with Python's -O flag keeps every mathematical check
active. A failed obligation raises or gives a nonzero exit.
There is no reduced default or success-cache input.

The finite coverage is:

- The endpoints helper checks matching orders 1 through 16, 24,
  32 and 40; endpoint reversal, odd interior arithmetic, both
  characters, the monomial cross determinant, raw full-prefix prices,
  scalar Schur counterexamples, and orders four and eight at $q=2/5$.
- The images and boundaries helpers check exact coefficient contacts
  and reflections, three matching image witnesses and the six boundary
  cuts in [the price table](../binary_price.md). Every original
  prefix is rebuilt, every primitive content is computed, and both
  Cramer denominators are checked to be odd. Each reported positive
  saving is checked by a strict integer inequality.
- The controls helper checks independent small evaluations of the
  defining bank sum, the complementary affine-core collapse, the
  Fourier-tail arithmetic, rational displacement rank lower bounds
  from invertible reduction modulo 1000003, and positive-bank index
  countermodels including the seed-seven value.
- The free-coefficients and multiplier-kernel helpers check the ten
  completed free-width kernels and the multiplier-only order-32
  kernel. Hermite transforms, equation membership, both characters,
  full prices and the negative price outcome of every returned
  primitive row are checked. Basis reduction is a deterministic
  finite construction, not certification of a global minimum.
- The structured helper checks 80 finite shadow identities; exact
  quadratic, Thue and full h=3 Gaussian tests at $j=24,36,48,60$;
  full-column modular certificates against the stated additive and
  multiplicative corrections; the trace identity through degree
  10000; exact norm descents at $j=24,25,36,48,60$ with actual
  contact, residual order and complete finite gcd accounting.
- The shadows and digits helpers check four exact digit-bank cuts,
  the normalized real-shadow bounds, the $3x-1$ cycle, the
  seed-seven dyadic source and a multiplier-five cyclic identity.

The dyadic bank is evaluated modulo $2^C$ using every defining term
of order below $C$. The omitted terms have order at least $C$,
and every reported residual order is checked to be strictly below
$C$. The Gaussian source products similarly retain every term
needed below their precision cutoff. Thus the residual checks are
for the infinite dyadic values at the specified finite precision.

Logarithmic margins and displayed real norms are explanatory
approximations. Claimed positive savings, negative finite graph
outcomes, modular ranks and valuations use exact comparisons.
The real spectral inequality and the cofinal matching image follow
from L3324's written proof, not this finite domain. A cofinal price
bound, an arbitrary-H1 transfer and a squarefree supplier are not
checked or claimed.
