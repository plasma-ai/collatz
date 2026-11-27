---
name: theory/g0_cycles/L1061_bounded_forcing_carry_residual
desc: "A uniform local residual bound with variable copy forcing, and period reduction for the constant and alternating exceptions."
tags: []
sources: []
id: L1061
statement: |
  Let 0<u<1, c>0, eta>=0, and let a cyclic sequence satisfy
  y_(j+1)=u*y_j+c*(1+b_j)+epsilon_j with b_j in {0,1}
  and 0<=epsilon_j<=eta. At b_j=b_(j+1)=s and b_(j+2)=1-s,
  R=y_(j+2)-2*y_(j+1)+y_j obeys
  abs(R)<=(1-u)*(c+eta)+eta. If y_j=2^b_j*x_j at the
  boundaries of one admissible odd 3x+1 word, Delta>0 is its
  full conductor, and x_j=rho_j/Delta, then Delta*R is odd.
  The strict bound (1-u)*(c+eta)+eta<1 therefore excludes
  integer closure whenever such a binary pattern occurs.
  In particular, take a lower mechanical base of length t>=5
  and exponent total a, with 0<lambda=a*log(2)-t*log(3)
  <=7/(10t). In each copy allow zero or one positive interior
  prefix carry, then the binary copy-end change, assuming the
  final literal word is admissible. Every 001/110 residual
  has absolute value below 149/150, independently of the copy
  count and chosen carry positions. For constant decoration,
  integer closure forces all copy types equal; for alternating
  decoration it forces the type constant on each parity.
  The latter period reduction does not exclude a two-type cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T18:42:40Z
updated: 2026-10-24T19:35:42Z
---

# theory/g0_cycles/L1061_bounded_forcing_carry_residual

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1061_bounded_forcing_carry_residual/_proof|_proof]]: Contraction bounds with changing affine forcing, literal one-carry realizations, and the unexcluded alternating period-two case.

[[theory/g0_cycles/L1061_bounded_forcing_carry_residual/evidence/_index|evidence/]]: Literal interior-carry examples, variable-forcing identities and period bounds, and integer control checks.

***

The [proof](_proof.md) controls the extra forcing difference left by
interior changes to the base in
[[theory/g0_cycles/L1063_binary_carry_residual_or_descent/_index|L1063's
binary carry operation]]. The local residual is nonzero because it has
odd numerator over the full conductor, even when its sign changes.

**Standing.** Author-recorded proof, tier 0. No source theorem is used.
The size estimate is uniform in the number of copies, within the stated
one-interior-carry-per-copy class. It does not cover arbitrary words or
exclude the alternating two-type exception. Under constant decoration,
the reduced one-copy word can sometimes be handled by
[[theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/_index|L1064]],
but that additional exclusion is not a premise of this bound.

[[theory/g0_cycles/L1066_alternating_binary_prefix_crossing/_index|L1066's
separate sign-crossing argument excludes the alternating two-type
remainder]]. It permits arbitrarily many binary prefix carries in the two
copies and does not use this claim's quantitative forcing bound.

**Evidence.** From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1061_bounded_forcing_carry_residual/evidence/main.py
```

The exact examples reconstruct the literal modified words, every selected
local identity and its bound. Separate checks cover the period-reduction
inequalities and the required integer controls. The infinite statement is
the accompanying proof, not an extrapolation from these examples.

## Roadmap

The stated local residual and period reduction have no remaining proof
obligation. The separate two-type exclusion is supplied by L1066.
Arbitrary-word coverage remains open in the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|signed
carry sketch]].
