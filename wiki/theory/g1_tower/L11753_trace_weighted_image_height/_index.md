---
name: theory/g1_tower/L11753_trace_weighted_image_height
desc: "The cofinal weighted minimum of the one-flip trace evaluation plane remains an open sufficient arithmetic input."
tags: []
sources: []
id: L11753
statement: |
  Let G be the central one-flip trace polynomial of L11745, k>=3,
  T=4^k-1,h=(T-1)/2+2k+21,A=2^(2k+25),B=3^(2k+18),w=A/B,
  N_G=B^(T-1)G(w), and Omega={(x,y,z) in Z^3:x N_G=A^T y+B^T z}.
  Let lambda_Omega be the minimum of max(|x|,B|y|,B|z|) over nonzero
  points of Omega. There is an unbounded set of k along which
  log2^+(B^h/lambda_Omega)/(kT) tends to zero.
status: open
depends_on: []
created: 2026-10-29T09:45:00Z
updated: 2026-10-29T10:08:48Z
---

# theory/g1_tower/L11753_trace_weighted_image_height

[[theory/g1_tower/_index|..]]

***

**Standing.** Open. No cofinal bound is proved.

[[theory/g1_tower/L11752_weighted_anchor_separation_supplier/_index|The proved supplier]] shows that this estimate implies the calibrated
paid-separation target L11749. It controls every integer point in Omega,
including points whose polynomial contact lift might be expensive.
Its converse from paid separation is unknown. Bounded sign coefficients
alone do not suffice: G=1+X+...+X^(T-1) gives (B-A,-1,1) in Omega.

## Roadmap

Use the exact central defect with the clean trace autocorrelation to bound
the relevant Euclidean jump. [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evaluated_content|The source-specific estimate and tested obstructions]]
record the finite first tests, the failure of generic sign-flip stability,
and the precise missing cofinal input. No larger finite panel establishes it.

**How to verify.** Read the stated scope and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/_index|exact finite evidence with its limitations]]. From the repository root run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/main.py`. Finite checks do not certify an asymptotic bound.
