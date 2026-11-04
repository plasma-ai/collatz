---
name: research/models_computation/ct_finite_orbits/evidence
title: Evidence for class-transposition finite-orbit arguments
desc: |
  Finite exact checks of finite computation components, the class-transposition
  graph compilers, exceptional payloads, the ten- and twelve-generator counts,
  arbitrary-state synchronization, the two-generator criterion on small moduli,
  the three-generator 4/3 reformulation, and two four-generator arithmetic
  families. No universal termination or four-generator undecidability is asserted.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-04T21:13:07Z
---

# Evidence for class-transposition finite-orbit arguments

[[research/models_computation/ct_finite_orbits/_index|..]]

[[research/models_computation/ct_finite_orbits/evidence/corner_families.py|corner_families.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/endpoint_families.py|endpoint_families.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/fixed_generators.py|fixed_generators.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/four_thirds.py|four_thirds.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/main.py|main.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/two_generators.py|two_generators.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/uniform_generators.py|uniform_generators.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/verify/_index|verify/]]: Scoped independent mathematical examinations, with exact subjects, dates,
assumptions, attack accounts and reproducible checks. These reports do not
assert a claim tier or independently establish imported universality results.

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/main.py
```

Use the repository Python environment for the shared evidence harness. The
individual check modules also run standalone with Python 3.11+ and its standard
library. The run takes seconds and exits nonzero on failure. The older
`fixed_generators.py` module rejects execution with assertions disabled;
the clock-only and four-generator modules use explicit guards that remain
active under optimization.

`uniform_generators.py` checks the clock-only construction on 30,244 arbitrary
work configurations, including first-restart normalization, and checks 2,119
arithmetic macro interfaces at the boundary N=M. Its eight-counter compiler
checks exactly ten distinct individual transpositions, 76,410 sparse-guard
cases, 243 signed progression parameters, partial composite-base factors and
zero. Eight complete predecessor components are compared with their literal
integer orbits, including a component with 517 counter vertices. These finite
checks supplement the universal synchronization and clock arguments in
[[research/models_computation/ct_finite_orbits/uniform_generators|the
uniform-halting reduction]].

`fixed_generators.py` contains the nine interpreter branches, two budget
interfaces and the sparse residue-class compiler. Its preprocessing checks
compare fourteen rational FRACTRAN examples with the transformed programs:
eight complete halting computations and six bounded nonhalting prefixes.
The 265 original steps correspond to 618 clearing-program steps, and 626
bitmask tests check instruction priority and the final sentinel. The largest
program mask has 51,811 bits; its full class-transposition moduli are not
expanded. It compares the table with
sequential semantics on 49,152 configurations and checks 3,246 complete
arithmetic macro interfaces, including the final sentinel. These are finite
defect searches; the mathematical argument proves simulation for all inputs.

The graph checks explore 73 complete predecessor components with 539 vertices.
They include budgets immediately below, at and above three halting times,
arbitrary work configurations, and inactive higher layers. A separate
nonhalting example checks seven successive doublings of the source integer.

The compiler verifies the coprime bases, all 66 pairwise multiplier distinctions
for the entire parameter range, and exactly twelve distinct canonical
transpositions. Each of four small parameter triples exercises 55 signed
progression points, 406 semantic sources, 4,466 sparse-guard checks and the
zero-payload pair. Partial composite base factors and negative residuals are
included. Literal integer powers are constructed only for these small inputs;
effectiveness for arbitrarily large program codes rests on the proof.

`four_thirds.py` checks the two partial affine edge families, their reflection
across -1/2, the shifted formulation and the canonical three-transposition
lift at 20,001 signed inputs. It also computes 201 complete sample components
and compares each with its lifted group orbit. Exhausting the explicit
component cap fails. These checks concern the equivalence; they do not prove
that every positive trajectory terminates.

`two_generators.py` implements the complete decision procedure with exact gcd
and Chinese remainder arithmetic. It checks all 2415 unordered pairs of class
transpositions whose moduli are at most six, including repeated generators:
2132 have only finite orbits and 283 have an infinite orbit. Both algorithmic
cases occur, including the fully crossing case. For pairs classified finite,
it checks return of the starts -30,...,30 with a cutoff of 20000 steps. Every
negative answer supplies an infinite-orbit witness certified by the theorem;
the script checks 100 distinct iterates of its word. The cutoffs are finite
consistency tests, not bounds asserted by the theorem. The examples include
unbounded finite orbits, a four-step infinite ray, and a product of order 840.

`endpoint_families.py` checks five four-transposition endpoint families on
signed payloads -200,...,200, including composite q=9 and overlapping image
progressions. It checks every vertex of the associated finite helper chains,
the literal CT edges and their quotient formula, and the zero pair. Complete
predecessor components exercise the proper-growth bound with merging paths;
three short cycles check the displayed q=3 permutation. No long finite
trajectory is used as a certificate of infinitude.

`corner_families.py` checks 540 entire rectangular helper components and
7,218 signed connector edges for the opposite-corner construction. It also
checks the source/target normalization, signed reflection, growth inequality
and the finite-itinerary congruence, including signed examples for each
length through 24 and an exhaustive residue check through length three.
These modules use explicit guards that remain active under optimization.
Their owning
[[research/models_computation/ct_finite_orbits/four_generators|four-generator
page]] proves the graph correspondences and identifies the missing simulation.

The universal conclusions rest on the mathematical arguments in
[[research/models_computation/ct_finite_orbits/uniform_generators|the
uniform-halting reduction]],
[[research/models_computation/ct_finite_orbits/fixed_generators|the prescribed-input
reduction]] and
[[research/models_computation/ct_finite_orbits/two_generators|the two-generator
criterion]], with the external source assumptions and limits recorded there.
