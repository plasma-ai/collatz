---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/evidence
title: Exact controls for literal span separation
desc: |
  Signed finite cylinders, full binary border lattices, integral root
  stripping, and projected-error cases test the same-row consumer.
  A proper complete periodic span tests its collinear branch.
  No uniform binary supplier is asserted.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T12:34:00Z
---

# Exact controls for literal span separation

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/evidence/main.py|main.py]]: ...

***

The [entry point](main.py) checks the finite interfaces of
[literal span separation](../_index.md). Its explicit inputs are in
[fixtures.json](assets/fixtures.json); the periodic control is defined
by its complete word formula in the checker. All work is author-recorded
by Plasma AI.

The signed finite cylinders have M=8, L=5, d=6 and choices
01111100. Four height-two integer rows determine a real projected
direction. The check selects an original integer generator with nonzero
literal form for both a positive and a negative compatible finite tail.
It verifies every finite depth, the full cleared denominator, valuation,
original height bound, and integer weight lift. A bounded negative
rational comparison annihilates the same wide span and fails the
separation inequality, guarding the essential growth hypothesis.
Neither finite tail is an asserted infinite fixed-denominator seed.

For the new binary border control, the retained five-row and four-row
bases satisfy every contact equation. Exact rational tail ranks and
integer right inverses prove that they are the entire integer lattices.
Their heights are at most four, so their real spans are the full
affordable spans. Exact projections verify the lost factor despite
unchanged minimum valuation, and the full new span has independent
evaluated pairs. A changed numerator and a doubled unsaturated basis
are rejected by the corresponding checks.

Formula-defined constant and all-one words test every step of the
contracting common-root operation, both coefficient price and actual
integer weight membership. A separate valid contact row has Q(q)=0
and P(q)!=0. These controls exercise the two direct-separation cases
and the collinear scalar case without numerical rank tolerances.

The masked constant pair uses n=11, d=17, k=2048,
M=1928, L=1205 and multiplicity 482. It fits the actual plateau,
has the stated coefficient price, and fails even the upper-expansion
width test on its supplied one-dimensional span. Its exact projected
error ratio remains small. The checker also confirms the available
cheap primitive row. The example is not a failure of the full
affordable span.

For a full collinear span, the checker reconstructs the retained
M=128, L=80 periodic input with transitions from (1^23 0^25).
It calls the declared
[complete-prefix implementation](../../affordable_lattice_width/evidence/main.py)
to verify saturation, reduction and the last admissible cutoff at
H=3^192. The kernel has rank 34, the selected prefix rank 33,
and all its generators already fit H. The two prefix inclusions
therefore certify equality with the actual affordable span. Every
one of those generators has the same bounded periodic comparison.
This checks composition on the complete span, without promoting the
finite case to a uniform model-supply theorem.

From the repository root:

```sh
uv run --no-sync python -B -O wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/evidence/main.py
```

Default and `--quick` run the same finite controls. Arithmetic is exact
Python integer and Fraction arithmetic; the declared complete-prefix
input also uses one python-flint thread. The shared Checker and parser
are used, all failures remain active under optimized Python, and no
files are written. Expected runtime is a few seconds. The
[runtime closure](assets/runtime_closure.json) records the observed
repository imports, mathematical inputs and environment files by path.
It is an input inventory, not a cached-success certificate.

The uniform implications are proved in the owning pages. These finite
checks do not establish the cofinal width bound, the collinear scalar
bound, the whole-plateau selector, or L527. No independent verification
tier is conferred.
