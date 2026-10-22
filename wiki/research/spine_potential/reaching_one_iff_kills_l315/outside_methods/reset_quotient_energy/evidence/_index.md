---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reset_quotient_energy/evidence
desc: |
  Exact weighted reset identities, primitive content and signed
  normalization controls, affine pair minors, and compact terminating
  pd families with recomputed residual products.
tags: []
sources: []
created: 2026-10-20T22:55:00Z
updated: 2026-10-20T22:58:40Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reset_quotient_energy/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reset_quotient_energy/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reset_quotient_energy/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reset_quotient_energy/evidence/main.py
```

The default and `--quick` runs have the same coverage and normally take a
few seconds. The driver uses exact integers and rational numbers, Python's
standard library and `tools.Checker`; it writes no output files. Required
compact inputs are in `assets/controls.json`, resolved beside the driver.
Failures are nonzero under ordinary and optimized Python.

The checker follows five literal resets from each of the 64 odd starts
below 128. Their 63 sets with at least two distinct quotients check weighted
pair products and both endpoint forms of the full reset cocycle. Repeated
points receive no pair weight. Separate controls distinguish the correct
ternary content at `13` from the incorrect core-only gcd and detect an
omitted intermediate reset at `27`.

Six lifts of the same finite cylinder check the affine dependence of every
pair minor on the same seed, its nonzero slope, fixed binary and ternary
contacts, and the recomputed residual products. These cylinder lifts do
not have a pd assertion. The six terminal witnesses separately certify
every prescribed run start as pd against the entire future: their exact
terminal power of two proves the whole remaining word, and the driver
checks the finite scores and a bound covering its zero and trivial-cycle
tail. No long terminal orbit is simulated. Their exponents are reconstructed
by ternary lifting, not read as cached proof output.

Ten additional entries test arbitrarily deep pd-state parameters at
`D=7,13,...,61` with ternary contact one. The general score-envelope
argument is on the owning page. Finally, actual realizations of the same
finite word under both signed shortcut maps check the three pair differences
after seed elimination. This does not infer that either infinite signed
orbit satisfies H1.

The mathematical account proves the parameterized families and their
asymptotic degree statements. These finite checks do not prove an infinite
H1 law, establish a bound for one hypothetical H1 seed, or verify the
potential-theory source. They are author evidence and confer no independent
verification tier.
