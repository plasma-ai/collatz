---
name: research/spine_potential/paid_excursion/evidence
desc: "Re-runnable exact finite witnesses and bounded source scans for the paid-excursion claims."
tags: []
sources: []
created: 2026-10-28T02:25:59Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/paid_excursion/evidence

[[research/spine_potential/paid_excursion/_index|..]]

[[research/spine_potential/paid_excursion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py
```

The default is the complete finite computation. It checks eleven finite
maxima and their unrestricted indicator/dual realizations; all four
selected-mass cuts; exact source lift and carry recurrences; the literal
decoder; three fabricated envelope witnesses; admitted restart costs;
the smaller-price and local-potential counterexamples; symbolic lift
families; native sign/multiplier controls; and the rational census
certificates. It also checks all eight symbolic L8988 failures, the residue
maximal law at H=8,12,16, the complete survivor-tail diagnostics, signed
centre identity, incomplete exponent histograms, empirical-measure examples,
the prefix-repetition identities, native-three and native-five Thue-Morse
prefixes, and the all-offset repetition-avoiding finite code. It then scans all stated finite source families. The proof
pages supply the infinite arguments. These tests give no universal
upper source bound and no independent verification tier.

The full scans cover m=1,...,2000000, all 45,537 explicit structured
inputs, all 31,107 source-core test inputs, and the four symbolic slices
through exponent 1000000. They stop each original at its first coefficient
dip or cap 2000 and fail if a cap invalidates the stated uncapped scope.
`--quick` reduces only the first range to 10000 and the symbolic exponent
limit to 10000; it labels this reduced scope. All explicit counterexamples
and all martingale, survivor and repetition checks run in full in
both modes. Both modes use one process.
Runtime is on the order of minutes; the symbolic-power array uses less
than 1 GiB. Only the Python standard library and the repository's tools
harness are required. Reports go to ignored `output/` and are never read
as success evidence.

`assets/inputs.json` gives the exact finite optima, envelope parameters,
lift lengths and range limits. `assets/structured_sources.txt` is the
explicit deterministic input set used for the finite scope above; its
contents, not a digest, define that domain. The eight additional excursion
inputs were selected from [Barina's path-record table](https://pcbarina.fit.vut.cz/path-records.htm);
only their starting integers are used and all paths are recomputed. No
record or convergence assertion from that table is a premise. The finite
phase checks retain the unrestricted construction and selected cuts used
in the [[research/spine_potential/paid_excursion/finite_controls|control argument]], not a new
asymptotic result.

All decisive comparisons use integers or fractions. Floats in the record
diagnostics and displayed entropy are illustrative; exact identities and
integer certificates carry the claims. The entry point uses explicit
failure checks that remain active under `python -O`, writes reproducible
output only after performing the checks, and returns the shared checker's
exit code.

`assets/price_counterexamples.json` retains all eight exact tuples
(a,b,d,u,o); modular exponentiation determines their native finite letters
and the comparison always uses the original source coordinates.
`assets/repetition_avoider.json` retains the exact 1024 binary block choices
and their least positive finite realizer. This finite witness was selected
by a deterministic seeded search and is now checked directly from its
retained data, not by replaying or trusting a success output. Its source
is not used as a realization of an infinite avoiding code. The independent
infinite existence and computability arguments are on L8998's proof page.

`assets/README.md` and `util/README.md` describe the files in those
folders.
