---
name: theory/g1_tower/L3463_complete_reset_transport
desc: Complete reset transport preserves the original-bank polynomial and bounds normalized backward cost by a polynomial in the number of distinct even states.
tags: []
sources: []
id: L3463
statement: |
  Use the original-bank source conventions of the proof, with
  Phi=F+2^G X^r Psi, F coefficientwise nonnegative, deg F<r,
  K=3^r F(2/3), a=2^T, b0=3^d E, c=3^(S+d), b=b0+c.
  The later weights are a'=a*2^(G+r), b0'=aK+b0*3^r,
  c'=c*3^r and b'=aK+b*3^r. Forward transport sends degree D,
  contact L to degree D+r, contact L+r, preserves the entire bank
  polynomial, does not increase its full coefficient one-norm, and
  increases the squared weighted Euclidean norm by at most 1+aK/b'.
  Backward transport, when L-r>D, sends degree D, contact L to
  degree at most D, contact L-r and multiplies the bank polynomial
  by 3^r. If the old integer image has independently warranted
  precision e>=G+r, the new image is integral with precision at
  least e-G-r. After dividing the explicit odd content factor 3^r,
  both coefficient norms increase by at most
  kappa=1+2(a/b)F(2/3). For any such block of one divergent positive
  shortcut-T orbit with original bank M, kappa<=2M sqrt(G+1).
  This bounds transport, not the cost of new contacts or fresh precision.
status: proved
tier: 0
depends_on: [L3444, L3461]
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:35:51Z
---

# theory/g1_tower/L3463_complete_reset_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3463_complete_reset_transport/_proof|_proof]]: Coupled source and prefix transport, coefficient norm comparisons, and the distinct-even-state product estimate.

[[theory/g1_tower/L3463_complete_reset_transport/evidence/_index|evidence/]]: Exact complete-reset transports, all retained same-orbit subintervals, cyclic distinctness control, and auxiliary sign and shadow checks.

***

**Standing.** Author-recorded proof and exact rational tests, tier 0.

**Dependency roles.** [[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444 supplies the actual reset source and original-bank identity]].
[[theory/g1_tower/L3461_projective_source_quotient/_index|L3461 supplies rational coefficient clearing with complete content and independently warranted precision]].

The bound applies to a complete block, including intervening shallow
resets. Its logarithmic cost is at most
$1+\log_2 M+\tfrac12\log_2(G+1)$; it need not be summed over
individual resets. Distinctness of the orbit's even states is essential.
The repeated even state in the $1\leftrightarrow2$ cycle violates the
intermediate distinct-state product bound.

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3463_complete_reset_transport/evidence/main.py`.
It checks both transports on explicit source lifts, all 3003 complete
subintervals of the retained positive orbit prefix, and the cycle control.
The proof is in [_proof.md](_proof.md).

## Roadmap

The transport assertion is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/contact_lift_phases|cofinal supplier sketch]] still needs a bound on the cost of added
contacts and fresh guarded directions; transporting a fixed ray creates
no new primitive precision.
