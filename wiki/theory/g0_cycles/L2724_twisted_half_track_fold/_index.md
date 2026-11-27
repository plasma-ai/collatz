---
name: theory/g0_cycles/L2724_twisted_half_track_fold
desc: "Physical half tracks exchange across the seam; their folded minimum and maximum are legal periodic half profiles even when one individual wrap is illegal."
tags: []
sources: []
id: L2724
statement: "For any positive exponent word e of length 2t and total 2a, put h_i=sum_{j=0}^{t-1}e_{i+j}-a, ell_i=max(-h_i,0), r_i=max(h_i,0), H_i=|h_i|, and alpha_i=e_i+ell_i-ell_{i+1}, using indices modulo 2t. Then alpha is positive and t-periodic with half total a, ell_{i+t}=r_i, and r_{i+t}=ell_i. Both 0 and H are t-periodic legal profiles, meaning alpha_i+q_{i+1}-q_i>=1. Periodically wrapping the first t entries of ell instead gives (e_0,...,e_{t-2},e_{t-1}-h_0), and wrapping r gives (e_t,...,e_{2t-2},e_{2t-1}+h_0). Thus at least one wrap is legal, but both need not be. For 3^t<2^a and the closed rational unit source x, define P_i=2^ell_i x_i, Q_i=2^r_i x_{i+t}, S_i=P_i+Q_i, U_i=P_i-Q_i, c_i=3^{t-1-i}2^{sum_{j<i}alpha_j}, N(q)=sum_{i<t}c_i2^{q_i}, D=2^a-3^t and M=2^a+3^t. Then N(ell)+N(r)=N(0)+N(H)=D S_0 and N(r)-N(ell)=M U_0."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T16:25:57Z
updated: 2026-10-28T16:25:57Z
---

# theory/g0_cycles/L2724_twisted_half_track_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2724_twisted_half_track_fold/_proof|_proof]]: Full-cover proof of legal folded endpoints, twisted seam formulas and simultaneous closure identities.

[[theory/g0_cycles/L2724_twisted_half_track_fold/evidence/_index|evidence/]]: Exact 16-letter seam counterexample with full U, missing ordinary S, and legal folded endpoints at every rotation.

***

The [_proof.md](_proof.md) gives a complete elementary author proof.
The identities concern the full-cover tracks, which exchange after $t$
steps. Individual periodic legality is not a premise of those identities.
The explicit full-U word in the evidence has an illegal individual wrap,
with last exponent $-2$, but legal folded endpoints.

[[research/g0_cycles/full_u_weighted_selection/target_admission|The target-admission sketch uses this repair while retaining its unsolved divisibility step]].
The result supplies no legal profile whose numerator is divisible by $D$.
Ordinary S and U on the same unit source remain required in that open step.

## How to verify

Read the proof for the universal statement. From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2724_twisted_half_track_fold/evidence/main.py`
to reconstruct the explicit counterexample and test the formulas at each
of its 16 rotations. The finite check takes under a second and less than
128 MiB; it writes no files and does not replace the general proof.

## Roadmap

The seam and folding statements are complete at author standing. Reduction
of the two-term source numerator to an admitted one-term half target is open.
