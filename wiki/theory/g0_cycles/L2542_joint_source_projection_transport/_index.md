---
name: theory/g0_cycles/L2542_joint_source_projection_transport
desc: "A positive source convolution admits closed affine transport; checking the combined source map at the whole determinant can succeed when individual coefficients fail."
tags: []
sources: []
id: L2542
statement: |
  Let m>=3 be odd, b be a nonzero odd integer, and let positive
  exponent words w,v have the same length K and sum A, with
  D=2^A-m^K nonzero and closed literal phases x,y for mx+b.
  Extend prefix sums by S(j+K)=S(j)+A and H(j+K)=H(j)+A.
  Suppose beta_t>=0, not all zero, and periodic integer carries c_j
  satisfy sigma(j)=j-c_j bijective modulo K and
  Z_j=sum_(t=0)^(K-1) beta_t 2^S(j-t)=m^c_j 2^H(j-c_j).
  Set k=-c_0 modulo K, alpha=(sum_t beta_t m^(-t))/Z_0,
  and gamma=y_k-alpha*x_0. With f_i=v_(k+i), the recursion
  alpha_(i+1)=alpha_i 2^(w_i-f_i),
  gamma_(i+1)=(m gamma_i+b(1-alpha_i))/2^f_i
  from (alpha,gamma) gives closed affine states h_i satisfying
  F_(f_i) h_i=h_(i+1) F_(w_i) and h_i(x_i)=y_(k+i).
  Moreover y_sigma(j)=sum_t omega_(j,t) x_(j-t)+b E_j,
  where omega_(j,t)=beta_t 2^S(j-t)/Z_j and E_j belongs to Z[1/(2m)].
  If the reduced denominators of alpha and gamma are coprime to D,
  the target conductor divides the source conductor. In particular
  an ordinary source yields an ordinary target. This joint condition
  does not require every beta_t denominator to be coprime to D.
status: proved
tier: 0
lean: Collatz.L2542.claim
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g0_cycles/L2542_joint_source_projection_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2542_joint_source_projection_transport/_proof|_proof]]: Finite crossing corrections express actual target phases through one source; affine transport closes and localization gives whole-conductor inheritance.

***

**Standing.** Author-recorded proof, tier 0. The
[_proof.md](_proof.md) proves the source relation, both incident
identities, complete affine closure and the denominator intersection.
This is a conditional construction, not a target-selection theorem. The
declaration named in the `lean:` field, `Collatz.L2542.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded (tier 0).

**Verification.** From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/main.py`.
The `--only convolutions` group reconstructs six exact certificates
from their words and carries. In particular the primitive-174 source
has individual coefficient denominator factor seven but an integral
combined projection at the entire determinant. A primitive-102
countertest fails both tests at 79; changing two phase labels repairs it.
These sources are rational. No ordinary unit-forcing instance is inferred.

The [[theory/g0_cycles/L2544_finite_lap_projection_repair/_index|finite-lap extension]]
also repairs the fixed-label projection by adding one split atom while
retaining coefficient denominators at determinant primes. The original
one-lap coefficient obstruction remains at its stated scope.

## Roadmap

The conditional consumer is complete at author standing. The
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/convolutions|joint-projection examples]]
show why the arithmetic tests must be distinguished. A uniform selection
of target, phase permutation and coefficients for a least ordinary source
remains open and has the full strength of the cycle target by leastness
and vacuity. No weaker keystone standing is asserted.
