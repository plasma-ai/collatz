---
name: theory/g0_cycles/L2129_boundary_height_sufficiency/_refutation
desc: "Complete boundary-word residues and a literal interior target for the same primitive forcing-47 source."
tags: []
sources: []
created: 2026-10-27T00:45:00Z
updated: 2026-10-27T00:45:00Z
---

# theory/g0_cycles/L2129_boundary_height_sufficiency/_refutation

***

Take d=47 and the primitive ordinary source word

$$w=(1,1,1,1,2,1,2,1,3,2,1,2,5,1,1,3).$$

Here t=8,a=14 and $D=9823=47\cdot209$. The source phases,
recomputed from $47\rho(w)/(2^{28}-3^{16})$, are positive odd
integers and distinct. Thus ordinary integrality of both source
coordinates is present, at the stated forcing.
Explicitly, the source values are

$$49,97,169,277,439,341,535,413,643,247,197,319,251,25,61,115.$$

At the displayed cut,
$\alpha=(3,2,1,2,2,1,2,1)$ and $H=(4,2,1,1,0,3,3,2)$.

Enumerating $q_i\in\{0,H_i\}$ with
$\alpha_i+q_{i+1}-q_i\ge1$ and q_t=q_0 gives exactly these eight
words at the displayed cut:

| v | rho(v) modulo 209 |
| --- | ---: |
| (3,2,1,2,2,1,2,1) | 29 |
| (3,2,2,1,2,1,2,1) | 197 |
| (3,3,1,1,2,1,2,1) | 31 |
| (5,1,1,1,2,1,2,1) | 180 |
| (1,1,1,1,2,1,2,5) | 63 |
| (1,1,1,1,2,1,4,3) | 136 |
| (1,1,1,1,2,4,1,3) | 107 |
| (1,1,1,1,5,1,1,3) | 168 |

The target start $47\rho(v)/D$ is integral precisely when
$209\mid\rho(v)$, so none is integral. A change of cut rotates
closed q, alpha and H and rotates the target cycle; boundary
membership and integrality are preserved. Thus no cut helps.
The [evidence](../../../research/g0_cycles/coupled_height_excursions/height_strip/evidence/_index.md)
also checks the enumeration independently at every cut.

The full strip has an ordinary target. At cut four, use

$$\alpha=(2,1,2,1,3,2,1,2),\qquad
H=(0,3,3,2,4,2,1,1),$$

$$q=(0,0,1,0,1,0,0,0),\qquad
v=(2,2,1,2,2,2,1,2).$$

The q sequence closes and has values strictly between 0 and H
at two phases. Its literal forcing-47 target is

$$y=(143,119,101,175,143,119,101,175).$$

Each equation $2^{v_i}y_{i+1}=3y_i+47$ holds with odd positive
values. For

$$S=(690,541,1023,873,1427,635,535,873)$$

one has $0<2^{q_i}y_i<S_i$ at every phase. This is a target for
the same source strip for which the boundary class is empty.
It proves the stated refutation. Nothing here changes forcing 47
to forcing 1 or refutes the ordinary unit-source target.

Author-recorded refutation, supported by exact executable evidence;
no independent verification is claimed.
