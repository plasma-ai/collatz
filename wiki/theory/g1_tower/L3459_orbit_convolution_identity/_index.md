---
name: theory/g1_tower/L3459_orbit_convolution_identity
desc: An exact orbit convolution identifies the bank functional, its gap collapse and scalar divisors, with actual finite counterexamples to stronger conclusions.
tags: []
sources: []
id: L3459
statement: |
  Let a be a positive odd integer, beta an integer, Phi an integral
  formal power series sum c_n X^n, Q an integer polynomial of degree
  at most D>=0, and (2-aX)Y=Phi+beta with Y=sum y_n X^n.
  Put P=[Q Phi]_(<=D), U=QY,
  A=a^D P(2/a), and B=a^D Q(2/a).
  Then A+beta B=2^(D+1)[X^D]U. If Y is integral and
  Q Phi-P=O(X^L), L>D, then 2^(L-1-D) divides [X^D]U.
  If D<=n<L and c_(n-D+1)=...=c_n=0, then
  A+beta B=2^(n-D+1)y_(n-D) B/a^(n-D); the evaluated contact
  image has rank at most one, and can be zero for an actual positive
  finite reset prefix. For ell(A,B)=A+beta B and a rank-two image
  Lambda, writing ell(Lambda)=g Z and Lambda intersect ker ell=Z k(-beta,1)
  gives [Z^2:Lambda]=kg. For integral Y a nonzero later gap image
  contained in Lambda implies that
  r/gcd(r,B) to divide y_(n-D), where r is the part of odd(g)
  coprime to a. These identities supply no cofinal divisor growth.
status: proved
tier: 0
depends_on: [L3444]
created: 2026-10-27T14:58:22Z
updated: 2026-10-27T14:58:22Z
---

# theory/g1_tower/L3459_orbit_convolution_identity

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3459_orbit_convolution_identity/_proof|_proof]]: Truncation proves the orbit functional; contact gives divisibility, gap collapse and a qualified scalar-divisor transport.

[[theory/g1_tower/L3459_orbit_convolution_identity/evidence/_index|evidence/]]: Exact orbit convolution, gap, divisor and Hankel checks, with retained same-bank renewal rows and finite-congruence controls.

***

**Standing.** Author-recorded algebra and exact finite checks, tier 0.

**Dependency role.** [[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444 supplies the actual reset identity and its one original integer bank]].
The algebraic identities themselves hold for the formal series stated above.

**How to verify.** Run
`uv run --no-sync python wiki/theory/g1_tower/L3459_orbit_convolution_identity/evidence/main.py`.
The proof includes the signed-map control, zero-image gap, scalar-index
qualification and a Hankel construction. The driver also preserves paid
direction-renewal witnesses and checks the distinction between exact contact
and high finite congruence precision.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/contact_lift_phases|original-bank sketch]] needs a paid nonzero bank functional on cofinal actual H1 cuts.
This identity identifies its zero branch precisely. A long coefficient gap
can collapse the whole image, and scalar odd divisors need not accumulate.
Neither effect proves or refutes the required cofinal supplier.
