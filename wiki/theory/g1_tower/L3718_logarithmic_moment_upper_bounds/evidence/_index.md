---
name: theory/g1_tower/L3718_logarithmic_moment_upper_bounds/evidence
desc: Rational Hermite upper certificates from full signed moments, with direct signed-cycle moment checks and quinary periodic controls.
tags: []
sources: []
created: 2026-10-27T13:06:00Z
updated: 2026-10-27T13:25:50Z
---

# theory/g1_tower/L3718_logarithmic_moment_upper_bounds/evidence

[[theory/g1_tower/L3718_logarithmic_moment_upper_bounds/_index|..]]

[[theory/g1_tower/L3718_logarithmic_moment_upper_bounds/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3718_logarithmic_moment_upper_bounds/evidence/main.py
```

Allow one minute, one thread and 4 GiB. `--quick` has the same full finite
coverage. Nothing is written. The helpers under the sibling
`L3717_ordered_character_corrections/evidence/util/` provide exact
rational-character arithmetic and outward logarithm bounds; the entry
point locates them relative to its own repository path.

`assets/cases.json` specifies seven ordinary-source graphs, their complete
moments and rational upper witnesses. The driver recomputes each moment
from full polynomial products, and cross-checks the first three moments
by a second expansion. It uses exact Sturm intervals to choose rational
nodes, checks all Hermite interpolation values and derivatives, bounds
their logarithms outward, and verifies the rational energy upper bound by
a lower logarithm bound. Floating-point numbers may suggest the initial
outward candidate; no floating-point value certifies any inequality.

The following terminating decimals are exact rational upper bounds on
`exp(M(G_N))`, where `M(G_N)=integral log(1+|G_N|^2)`:

| Source, cut, seed and marking | Two nodes | Three nodes | Four nodes |
|---|---:|---:|---:|
| 27, 12, odd / Bohr | 7.896904 | 7.311035 | 7.040859 |
| 27, 24, odd / Bohr | 12.343486 | 11.349482 | — |
| 65535, 23, odd / Bohr | 11.603766 | 10.296442 | 9.684445 |
| 65535, 23, switching | 11.655839 | 10.282508 | 9.565566 |
| 1048575, 48, odd / Bohr | 27.673452 | 24.579618 | — |
| signed 5, 24, periodic / Bohr | 5.433087 | 4.922764 | — |
| quinary 13, 28, periodic / Bohr | 11.297594 | 9.851401 | — |

These are upper bounds on the optimal parameter energy, not energies of
a particular low-degree fitted polynomial. The
[constructive approximation](../_proof.md) supplies finite normalized
polynomials approaching that optimum, without a uniformly small degree.

The signed-cycle formulas are also checked by direct full products for
`m=1,2,4,8,16,32`; larger `m=64,128,256,512,1024,4096` evaluate the
proved polynomial formulas. The periodic seed has energy at most eight,
whereas the odd seed's two-node upper certificate diverges as shown in
the [control proof](../cycle_control.md). The quinary periodic seed is
included among the seven upper-certificate cases.

All checks are author checks and remain active under `python -O`. Finite
success does not establish a cofinal H1 bound or independent verification.
