---
name: theory/g1_tower/L12290_native_image_jet_cokernel/evidence
desc: Re-runnable exact checks of full native images, same-order kernels, literal controls and selected integral representatives with complete old prefixes.
tags: []
sources: []
created: 2026-10-29T12:15:00Z
updated: 2026-10-29T12:27:02Z
---

# theory/g1_tower/L12290_native_image_jet_cokernel/evidence

[[theory/g1_tower/L12290_native_image_jet_cokernel/_index|..]]

[[theory/g1_tower/L12290_native_image_jet_cokernel/evidence/main.py|main.py]]: ...

***

Run from the repository root in the prepared Python environment:

```sh
uv run --no-sync python wiki/theory/g1_tower/L12290_native_image_jet_cokernel/evidence/main.py
```

The program uses Python integers and rational numbers, `python-flint` integer
Hermite forms, and the repository `Checker`. Its obligations remain active
under `python -O`. The `--quick` option runs the same finite domain. A failed
obligation or exhausted orbit check exits nonzero. No floating-point value is
used in a mathematical check.

## Inputs and coverage

The assets are exact coefficient inputs and witnesses obtained from complete
integer contact-kernel calculations. They are checked afresh, not accepted
as cached success output.

- `assets/controls.json` contains all normal orders 3, 4, 5 and 6 for the
  original source \(x_0=62,C=63\), the held unit and primitive literal
  fixtures, the positive cycle \(C=3\), the negative cycle \(C=-9\),
  and a three-block literal prefix. The held fixtures originate in the
  retained file `wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/prefix/assets/witnesses.json`.
  The necessary original integer sources and coefficient prefixes are
  included here; the check follows those actual orbits directly.
- `assets/index75.json` contains the full \(n=8,N=14\) counterexample
  of the [claim](../_index.md), including complete kernels, original
  coefficient images and five integral lifts with every \(Q_j\).
- `assets/selections.json` contains five interacting-burst fixtures and
  three fixtures with a substantial preceding literal prefix. Every input
  keeps its original positive integer, full contact kernel, full zero-image
  kernel, full image basis and selected integral coefficient vectors. The
  zero polynomial and all original values are reconstructed without a
  change of source or normalization.
- `assets/cycle_scalar.json` is the exact rational primal/dual certificate
  for the positive cycle at \(n=5\).
- `assets/exit62_fiber.json` retains one complete original-image fiber at
  \(C=63,n=8\), its real 1-price certificate, full integer correction
  lattice and a Euclidean-minimizing integral lift.

For every lattice case, a unimodular HNF transformation computes the
saturated integer contact kernel. A second complete integer kernel gives
the zero-image sublattice; its equality to the lower-cap kernel multiplied
by \(3z-2\) is checked at the same \(N\). The complete image is recomputed
from the full contact kernel. Thus an image basis, a selected input line,
or a collection of short vectors is never substituted for the whole lattice.
Both adjacent jet indices, the rank identity and the determinant identity
are checked when the rank hypotheses apply.

The selected-image lifts certify upper prices only. No `exact` flag from a
discovery search is used to claim closest-vector optimality. The positive-cycle
scalar price \(93/8\), in contrast, is an exact **real** optimum: the
rational primal and dual satisfy all constraints with equal objectives.
For the separate \(C=63\) complete fiber, the program verifies the real
1-price \(5/729\) by rational primal and dual certificates, computes the
real Euclidean price squared \(9/953317\), and exhaustively enumerates
the entire integral correction lattice inside the radius supplied by the
retained lift. The exact integral Euclidean minimum squared is 45. If its
explicit enumeration budget is exhausted, the program fails; it never
reports an upper bound as an optimum. These are the only integer
closest-vector minima asserted by this evidence.

## Selected complete-prefix tests

The five-image price is the largest coefficient 1-norm among the five
retained independent lifts. The nonroot price is the smallest such norm
among the retained full-kernel basis vectors with nonzero original value.
Both are upper bounds on the unrestricted integer optimization problems.
The full tail-content minimum \(\mu_n\) is certified by coefficients
through a degree strictly larger than the candidate; all unseen degrees
have greater weight, regardless of the remaining orbit.

| Prefix | s | n | Five-image upper price | Nonroot upper price | \(\mu_n\) |
|---|---:|---:|---:|---:|---:|
| Two interacting bursts | 4 | 9 | 6 | 4 | 19 |
| Two interacting bursts | 6 | 13 | 15 | 5 | 27 |
| Two interacting bursts | 8 | 17 | 23 | 5 | 35 |
| Two interacting bursts | 10 | 21 | 52 | 5 | 43 |
| Two interacting bursts | 12 | 25 | 201 | 5 | 51 |
| Substantial preceding head | 8 | 17 | 133 | 100 | 39 |
| Substantial preceding head | 10 | 21 | 481 | 428 | 48 |
| Substantial preceding head | 12 | 25 | 923 | 855 | 58 |

For the last three rows the respective indices of the selected five images
inside the full image are
\[
 321953819330505784862552,\quad
 3130433569575639844643897230745644,\quad
 3296146588736970963038397921015676816779.
\]
Each complete image itself has determinant \(3^4\) times the original-value
gcd. The large indices therefore belong to the chosen useful sublattices.
Five independent images need not form a primitive basis of the entire image.

The positive integer changes between fixtures. Its full source-height factor
is not removed. These finite tests supply neither an H1 orbit nor a cofinal
bound along one integer. Their role in the
[selection argument](../../../../research/spine_potential/g1_tower_kill_l527/native_image_fibers.md)
is to retain the old prefix while testing useful image sublattices.
