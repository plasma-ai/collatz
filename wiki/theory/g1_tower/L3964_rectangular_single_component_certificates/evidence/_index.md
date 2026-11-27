---
name: theory/g1_tower/L3964_rectangular_single_component_certificates/evidence
desc: "Exact rectangular contacts, source values, full contents, paid heights and controls."
tags: []
sources: []
created: 2026-10-28T02:45:11Z
updated: 2026-10-28T04:38:08Z
---

# theory/g1_tower/L3964_rectangular_single_component_certificates/evidence

[[theory/g1_tower/L3964_rectangular_single_component_certificates/_index|..]]

[[theory/g1_tower/L3964_rectangular_single_component_certificates/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g1_tower/L3964_rectangular_single_component_certificates/evidence/main.py`.
The default checks eight parameter choices through order thirty and takes
seconds. Quick mode checks three small choices. Rational arithmetic rebuilds
the contacts, clears all coefficients, divides the full image gcd, and
evaluates the actual source and its complete prefix pullback. The source
and polynomial coefficient charges are compared exactly.

The same entry point checks the failed denominator transplant to
$d_k=4+k+\operatorname{parity}(\operatorname{popcount}(k))$, with gap one.
It keeps the affine denominator, recomputes the numerator through $m=2n$
on the actual tape, and retains every coefficient cost and the full image
gcd. All $n$ prescribed contacts fail, starting at $m+1$:

| $n$ | Actual valuation | Paid gain | Image content |
|---|---:|---:|---:|
| 4 | 99 | -36.9189 | 1 |
| 8 | 251 | -138.4789 | 1 |
| 12 | 466 | -297.5285 | 1 |
| 20 | 1090 | -814.7014 | 1 |
| 30 | 2230 | -1814.4008 | 1 |

Quick mode retains the first counterexample. The source residue is computed
below a proved tail cutoff and independently checked against the actual
run-gap prefix. Negativity of the gain is checked by an exact rational
comparison; the table's decimal values are descriptive. These examples
refute this specific transplant, not all directions on the perturbed tape.
[[theory/g1_tower/L3965_nonconvex_full_content_image/_index|Rebuilding the complete contacts]]
gives positive finite independent pairs on the same family, without an
asymptotic assertion.

The three signed cycles are checked by direct shortcut iteration and the
reset identity. Their constant depths fail the theorem's positive depth
increment hypothesis; multiplier five also fails its decisive height
inequality. All guards remain active under optimized Python.

No input assets are required. These finite checks support the algebra;
the infinite quadratic bound and source irrationality rest on the proof.
