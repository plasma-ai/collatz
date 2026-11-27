---
name: theory/g1_tower/L3465_full_content_residue_minimum
desc: A finite set of prime-power layers and four Gauss candidates per layer exactly minimizes the Euclidean cost divided by full odd bank content in a sufficient integer-root escape family.
tags: []
sources: []
id: L3465
statement: |
  Let e,T>=0 and m>=1 be integers, f an integer residue modulo 2^e,
  a=2^T, b0 an integer divisible by 3, c=3^m, and H any positive
  definite real quadratic form on R^2. Put Gamma_e={integer (A,B):
  A-fB=0 mod 2^e}, p(v)=aA+b0B and g(v)=gcd(p(v),cB)>0.
  In the family E3={v in Gamma_e: B!=0 and v3(p(v))<v3(cB)},
  every primitive bank polynomial (p(v)+cBZ)/g(v) has no integer
  root. The squared minimum of sqrt(v^t H v)/odd(g(v)) is attained
  and equals min_{0<=h<m} sigma_h/3^(2h), where sigma_h is the
  minimum of v^t H v over Lambda_h={v in Gamma_e:3^h divides p(v)}
  subject to B!=0 and p(v)/3^h!=0 mod 3. Each sigma_h is attained
  among u,v,v+u,v-u for any H-Gauss-reduced basis u,v of Lambda_h,
  after rejecting ineligible rows. Without the content normalization,
  the E3 minimum equals the minimum under B!=0 and p(v)!=0 mod c,
  and obeys the same four-candidate rule on Gamma_e. This is a
  fixed-e Euclidean optimum, not an optimum for coefficient one-norm
  or extra row-specific dyadic precision, and no cofinal H1 bound is asserted.
status: proved
tier: 0
depends_on: [L3461, L3463]
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:35:51Z
---

# theory/g1_tower/L3465_full_content_residue_minimum

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3465_full_content_residue_minimum/_proof|_proof]]: An additive congruence guard has a four-candidate shortest vector, and odd primitive normalization reduces full content to finitely many powers of three.

[[theory/g1_tower/L3465_full_content_residue_minimum/evidence/_index|evidence/]]: Exact residue-layer optimization, source reconstruction, original-bank transport, monotonicity counterexample, and cyclic controls.

[[theory/g1_tower/L3465_full_content_residue_minimum/finite_examples|finite_examples]]: Full-content winners at four cuts of one retained positive source, their original-source transports, a monotonicity counterexample, and cyclic controls.

***

**Standing.** Author-recorded proof and exact rational implementation checks,
tier 0. The proof applies to arbitrary positive definite metrics; the
implementation uses exact rational metrics.

**Dependency roles.** [[theory/g1_tower/L3461_projective_source_quotient/_index|L3461 supplies the source quotient metric, full-content cancellation and integer norm consumer]].
[[theory/g1_tower/L3463_complete_reset_transport/_index|L3463 transports the retained winners back to the same original source and preserves their primitive-bank guard]].
The finite lattice minimization itself is proved directly in
[_proof.md](_proof.md).

For $H$ equal to the full source quotient metric, write the minimum as
$\rho_e$. The sufficient cofinal input is

$$
 \frac{2^{e+T}}{\sqrt{2D+2}\,\rho_e}\longrightarrow\infty
$$

along selected cuts of the alleged H1 orbit, with independently warranted
source precision and the same original positive integer $M$. This input
is open. The finite expression includes the original prefix weights and
all odd-content bonuses in this escape family; no covering assumption
or product-of-minima substitute enters its computation.

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3465_full_content_residue_minimum/evidence/main.py`.
It checks the four-candidate rule against bounded enumerations, every
content layer in the retained source examples, original-source transport,
and the cyclic controls. Exact inequalities certify the finite gain
intervals in [finite_examples.md](finite_examples.md).

## Roadmap

The finite optimization is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/contact_lift_phases|cofinal supplier sketch]] needs an amortized estimate over complete
blocks. Pointwise monotonicity under adding contacts is false, including
after every content layer is optimized.
