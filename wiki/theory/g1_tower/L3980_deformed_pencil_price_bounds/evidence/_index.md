---
name: theory/g1_tower/L3980_deformed_pencil_price_bounds/evidence
desc: Rebuild complete primitive deformed pencils, literal source values, finite exceptions and prime-face controls.
tags: []
sources: []
created: 2026-10-28T23:44:50Z
updated: 2026-10-28T23:44:50Z
---

# theory/g1_tower/L3980_deformed_pencil_price_bounds/evidence

[[theory/g1_tower/L3980_deformed_pencil_price_bounds/_index|..]]

[[theory/g1_tower/L3980_deformed_pencil_price_bounds/evidence/main.py|main.py]]: ...

***

These author checks support
[[theory/g1_tower/L3980_deformed_pencil_price_bounds/_index|the uniform pencil-price bounds]].
The infinite inequalities are proved analytically; the checks do not
turn the unresolved growing-order families into a height barrier.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3980_deformed_pencil_price_bounds/evidence/main.py
```

The default takes about ten minutes, using exact Python integers and
python-flint rational determinants. It rebuilds each polynomial from
its defining matrix at N+1 interpolation points and checks one further
point, clears the least denominator, divides the full coefficient gcd,
and checks two ordinary-source cutoffs. Required inputs are the exact
parameter lists in `main.py`; no cached polynomial or success is used.
Disposable full coefficient vectors go to ignored `output/pencils.json`.
Failed obligations exit nonzero, including under `python -O`.

The 108 records consist of 60 main tests at a=1, N=2,4,8,16 with
u=-1,1/2,1,2,3,7/2,4,9/2,5,6 and the five independent exponent pairs
(-37,31), (-39,31), (-40,31), (-39,32), (-40,33); twelve phase
tests with gamma=-2,-1,1,2 at N=2,4,8; twelve shifted tests at a=2;
and 24 local-curvature tests at a=1,...,8. Repeated polynomials in this
coverage are intentional and are rebuilt once per distinct parameter.
The reduced `--quick` run uses N=2,4 in the main and phase grids and
a=1,...,4 locally, for 62 records.

The literal-letter replay independently reconstructs every original bank
through the largest index, verifies both signs and the multiplier-five
coordinate, and reevaluates every primitive polynomial at two source
precisions. A separate exhaustive check covers 240 permutation problems
at N=2,...,6, a=1,...,4, testing the strict source faces. The finite
examples verify the positive order-two exceptions and odd content 55.
Floating-point logarithms are diagnostics; every gain sign is checked
by an integer power comparison.
