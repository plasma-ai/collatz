---
name: theory/g2_divergence/L795_unit_wall_connectivity
desc: |
  L795: nonzero vertices of a field Toeplitz wall are connected to the
  empty-matrix row. For periodic sequences, zero components are finite
  framed squares above a terminal zero half-plane; no period calculation
  is needed for the structural proof.
tags: []
sources: []
id: L795
statement: |
  Let theta be a bi-infinite sequence over a field and S its signed
  Toeplitz wall, with S_(-1,n)=1. Take as vertices the pairs (m,n)
  with m>=-1 and S_(m,n) nonzero, and join horizontal and vertical
  neighbors. This graph
  is connected. In particular every nonzero entry has a finite path
  through nonzero entries to row -1. If one row S_(t,n) is identically
  zero, all subsequent rows are identically zero. If theta has a period
  P>=1, there is a first identically zero row t with 0<=t<=P; row
  t-1 is everywhere nonzero. Every connected zero component above row
  t is a finite g by g square with nonzero immediate perimeter, and
  rows m>=t form the terminal zero half-plane. Modulo the supplied
  period P, all nonzero vertices occur in the finite cylinder
  -1<=m<P and remain connected there. No bound on finite-path length
  independent of the sequence is asserted.
status: proved
tier: 0
depends_on: [L790, L791]
created: 2026-10-21T00:13:43Z
updated: 2026-10-21T00:13:43Z
---

# theory/g2_divergence/L795_unit_wall_connectivity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L795_unit_wall_connectivity/_proof|_proof]]: Condensation propagates nonzero neighbors; a common recurrence prevents
revival after a zero row. Minimal-row arguments give connectivity and
periodic zero-component classification.

[[theory/g2_divergence/L795_unit_wall_connectivity/evidence/_index|evidence/]]: Exhaustive small periodic field words check zero-row persistence, the
connected unit graph, finite zero-square components and their frames.
The global arbitrary-sequence statement rests on its written proof.

***

**Standing.** Self-contained author proof by Plasma AI, tier 0, using
L790's universal condensation identity and L791's top-run theorem at
tier 0. The [proof](_proof.md) supplies the source interface needed here;
it does not import an external field-frame proof.

The theorem removes the existential seed-inverse gap in
[[theory/g2_divergence/L793_compact_unit_frame_carrier/_index|L793]]:
over the parity field, any unit carrier can be reached by unit steps
from the canonical empty carrier. The graph may require growing geometry
and a long path; connectivity is not a fixed-radius code. The
[[theory/g2_divergence/L796_periodized_halo_wall_code/_index|periodized-halo construction]]
uses a period set by a finite digit halo, independently of a target
conductor or its multiplicative order.

**Dependency roles.**
[[theory/g2_divergence/L790_unit_skip_wall_identity/_index|L790]]
supplies the universal condensation identity used for neighboring entries;
[[theory/g2_divergence/L791_wall_window_rank_profile/_index|L791]]
supplies the top-run recurrence argument and the completed square with its
nonzero perimeter. Both inputs remain at author standing.

**How to verify.** From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L795_unit_wall_connectivity/evidence/main.py
```

## Roadmap

The structural statements are complete at author standing. They select
neither a nonzero pattern on actual rung windows nor an orbit inventory.
The graph's connectivity alone provides no residue floor.
