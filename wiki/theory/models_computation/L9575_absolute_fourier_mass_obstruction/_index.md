---
name: theory/models_computation/L9575_absolute_fourier_mass_obstruction
desc: "The absolute Fourier mass of binary native source cylinders grows at least geometrically and cannot prove pointwise disappearance."
tags: []
sources: []
id: L9575
statement: |
  For every integer n>=1, let p=243, q=128, M=q^n,
  b_t=q^t p^(-t-1) modulo M and let
  S_n be the subset-sum set of the b_t, 0<=t<n, or any translate/sign
  of it. For H_n(k)=sum_(x in S_n) exp(2 pi i kx/M), put
  A_n=M^(-1)sum_(k mod M)|H_n(k)| and A_0=1.
  With L_q=(2/q)cot(pi/(2q)) and U_q=(2/q)csc(pi/(2q)),
  L_q A_(n-1)<=A_n<=U_q A_(n-1), hence L_q^n<=A_n<=U_q^n.
  Here L_q>1, so the inverse-Fourier triangle bound cannot show that
  one source indicator is below one. For every n there is also an
  odd primitive frequency with |H_n(k)|/2^n at least
  cos(pi/q)cos(pi/(2q))^(n-1). Signed size-sensitive estimates remain open.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:18:16Z
updated: 2026-10-28T20:30:15Z
---

# theory/models_computation/L9575_absolute_fourier_mass_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9575_absolute_fourier_mass_obstruction/_proof|_proof]]: The absolute Fourier mass of binary native source cylinders grows at least geometrically and cannot prove pointwise disappearance.

***

**Standing.** Author-recorded, tier 0; no independent verification or Lean proof.

Read the [complete argument](_proof.md).

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/_index|native-compiler sketch]] states the complete consumer and its unpaid inputs. Its [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/evidence/_index|executable evidence]] reconstructs the finite certificates; it does not establish an infinite positive integer orbit or exclude one.

## Roadmap

The stated result is closed at author standing. The uniform original-source exclusion and the complete boundedness problem remain open.
