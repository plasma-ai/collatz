---
name: theory/models_computation/weak_proper_interpretations/L8300_isometric_arithmetic_boundary
desc: "Uniform contraction of phased orthogonal averages gives an exact actual-prefix arithmetic limit and a necessary suffix-gain inequality."
tags: []
sources: []
id: L8300
statement: |
  Let R_0,R_1 be real orthogonal matrices and suppose some h>=1 and eta<1
  bound the norm of every h-fold product of
  H(theta)=(R_0^T+exp(i theta)R_1^T)/2 by eta, uniformly in the phases.
  For arbitrary seed s and translations c_b, set z(1)=s,
  z(2m+b)=R_b z(m)+c_b, mu=(I-(R_0+R_1)/2)^(-1)(c_0+c_1)/2,
  a(n)=z(n)-mu, v_b=R_b mu+c_b-mu, sigma^2=||v_0||^2, and
  ybar=(I-(R_0^T+R_1^T)/2)^(-1)(R_0^T v_0+R_1^T v_1)/2.
  For each fixed positive odd C and d>=0, with m uniform in [2^K,2^(K+1)),
  E||a(Cm+d)||^2-K sigma^2 converges to the average of
  J(a(t))=||a(t)||^2+2<ybar,a(t)> over C<=t<2C, and E a(Cm+d) tends to zero.
  That average is sigma^2 log_2 C+J(a(1))+O(1), uniformly in C.
  Consequently, if L+||z||^2 is weak on every native edge n>=3, then
  gain(B)+j-(1+sigma^2)o(B)log_2 3>=-M for all j-bit suffixes B,
  with one M independent of B,j; gain and o are defined in the proof.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8300_isometric_arithmetic_boundary

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8300_isometric_arithmetic_boundary/_proof|_proof]]: Reverse Fourier moments give the exact arithmetic boundary with a uniform post-limit constant.

[[theory/models_computation/weak_proper_interpretations/L8300_isometric_arithmetic_boundary/evidence/_index|evidence/]]: Exact author evidence with retained inputs; finite checks do not independently certify the written proof.

***

The [proof](_proof.md) uses residue-conditioned reverse first moments;
the actual carry prefix is retained. It supplies the arithmetic input for a
suffix-gain argument, with the parity-dependent gain estimate still open.
The rational rotations about distinct axes in the proof satisfy the required
uniform two-factor contraction by an exact axis calculation.

Standing is author-recorded, tier 0. The [evidence](evidence/_index.md) checks
that nonempty example exactly; it does not certify the asymptotic proof.
[[theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/_index|The native carry-variance obstruction]] gives a different
exclusion condition that avoids the unresolved gain estimate.

## Roadmap

The conditional arithmetic theorem is proved at author standing. The missing
parity-gain estimate and its fixed-cycle obstruction are explained in the
[[research/models_computation/weak_proper_interpretations/arithmetic_continuations/_index|arithmetic continuation sketch]].
