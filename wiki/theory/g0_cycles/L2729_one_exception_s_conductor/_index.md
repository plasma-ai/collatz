---
name: theory/g0_cycles/L2729_one_exception_s_conductor
desc: "Ordinary S on a circuit A^k B forces its conductor to divide a block commutator; an infinite primitive full-U all-odd family fails this condition."
tags: []
sources: []
id: L2729
statement: "Let A(z)=(p*z+q)/r and B(z)=(P*z+Q)/R, where p,P are strictly positive integer powers of 3, r,R are strictly positive integer powers of 2, and q,Q are integers. For an integer k>=1 suppose delta=R*r^k-P*p^k is nonzero, and let z_0 be the unique fixed point of B composed with A^k and z_1=A(z_0). Set kappa=(p-r)*Q-(P-R)*q. Then z_1-z_0=r^(k-1)*kappa/delta. If kappa is nonzero, H6(z_1-z_0)=core_6(kappa)/abs(delta). Integrality of z_0,z_1 implies delta divides kappa; for nonzero kappa this is equivalent to abs(delta) dividing core_6(kappa). In particular, take the integer U anticycle in evidence/assets/anticycle.json, let A prepend eleven alpha=1 fixed edges at its starting state and B prepend twelve, and alternate reflected copies to form A^(J-1)B for odd J>=3. Reconstructing both physical halves gives a primitive positive unit rational cycle of half totals t=27J+1,a=43J+1, all physical exponents odd, nonconstant absolute half-height, full integer U, and every physical phase greater than 6. Its S-block commutator has core_6(kappa)=26852353, whereas D_J=2^a-3^t>26852353. Thus none of these sources has ordinary S."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T23:16:42Z
---

# theory/g0_cycles/L2729_one_exception_s_conductor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2729_one_exception_s_conductor/_proof|_proof]]: The one-exception affine identity, a primitive positive full-U family with missing ordinary S, and the exact limit of the block-order extension.

[[theory/g0_cycles/L2729_one_exception_s_conductor/evidence/_index|evidence/]]: Exact anticycle, S-block coefficients, positive lower bound, conductor identities and multiple-exception controls.

***

The [_proof.md](_proof.md) is an author-recorded algebraic theorem and
explicit infinite application. It uses ordinary S to exclude a structured
family of positive rational full-U inputs. It neither supplies the
one-exception structure on arbitrary words nor solves the ordinary
half-target implication.

[[theory/g0_cycles/L2728_full_u_positive_triple_obstruction/_index|The J=3 member defeats every positive (2,1,1) cut but has mixed all-root repairs]].
That finite minimum is not a premise of this proof. The commutator here
is also the algebraic quantity in
[[theory/g0_cycles/L2727_quotient_tours_and_s_conductor/_index|the adjacent-block S-conductor criterion]],
but the circuit identity is derived directly.

## How to verify

Read the proof and run from the repository root
`uv run --no-sync python -O wiki/theory/g0_cycles/L2729_one_exception_s_conductor/evidence/main.py`.
The checker verifies the finite anticycle and block data, the physical
lower bound, representative closed words, the multiple-exception
countercontrols, and native sign/multiplier controls. The infinite
quantifiers are supplied by the prose proof. Expect under a minute and
512 MiB; no files are written.

## Roadmap

The one-exception theorem and displayed family exclusion are complete
at author standing. Multiple exceptional blocks introduce additional
order factors. [[research/g0_cycles/full_u_weighted_selection/constructions|The construction sketch keeps their uniform control open]].
[[theory/g0_cycles/L11055_bounded_spread_block_exclusion/_index|The conditional two-sided context repair excludes every primitive order of this alphabet with boundary spread at most five]],
including all its mechanical balanced orders.
[[theory/g0_cycles/L11056_local_context_minimum/_index|The local-context theorem gives a conditional finite-period exclusion without a spread restriction]].
The unbounded-period arbitrary-order case and arbitrary-source coverage
remain separate.
