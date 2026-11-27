---
name: theory/g0_cycles/L2631_scalar_transport_lattice/_proof
desc: "Scalar-integral signed amplitudes pull back to one source-independent congruence lattice in a nonsingular fixed cell. Argument and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2631_scalar_transport_lattice/_proof

***

The carry formula for each source phase gives

```text
sum_i h_i M_ij = rho_(e^(j))(m)=D x_j/b.
```

Multiplying by c proves x^T c=(b/D)h^T d, without nonsingularity or any
coefficientwise integrality hypothesis. When M is invertible, every integer
d is allowed as a rational mass vector. Reducing the fraction b/D gives the
congruence modulo N. Since h_(K-1)=1, the corresponding homomorphism from
Z^K onto Z/N is surjective, giving index N. For singular M the same scalar
formula holds, but the lattice must be intersected with im_Q(M).

For a repeated target, rho_(V^p)(m)=Phi rho_V(m) and
D=Phi(2^a-m^t). Their cancellation gives the last assertion. This checks
all prime powers and cancellation between coefficients at once. If the
initial target is an integer, all phases are integers by the dyadic versus
odd-denominator argument; with odd b they are odd and the exponents literal.
Positivity requires the sign of b/(2^a-m^t) to be positive.

The fixed-cell membership predicate is independent of the source word when
M is nonsingular. This observation does not prohibit a selector from using
source information to force existence of a word in that set.

Coefficient integrality is strictly stronger. The actual 5x+1 cycles with
words (1,1,5) and (1,3,3) have states (13,33,83) and (17,43,27). Their
mass solution is c=(4/5,1/5,0): all target phases are integral although c is
not five-integral. The shared evidence also checks cancellation at a target
determinant prime in a 3x+b example and the complete 120-word target census.
