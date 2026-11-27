---
name: theory/g0_cycles/L1122_additive_cycle_ideal_minimum
desc: "The full-conductor additive ideal has norm minimum between its conductor gcd and the conductor; equality at the gcd is exactly principality."
tags: []
sources: []
id: L1122
statement: |
  Let w=(e_0,...,e_(K-1)), e_i>=1, A=sum e_i,
  E_j=sum_(i<j)e_i, Delta=2^A-3^K>0,
  rho=sum_(j<K)3^(K-1-j)2^E_j, R=Z[1/2],
  B=R[z]/(z^K-2^A), beta=z-3,
  P=sum_(j<K)2^E_j z^(K-1-j), and G=gcd(Delta,rho).
  Let N be the determinant of multiplication on B, and let odd(r)
  be the absolute odd part of a nonzero dyadic rational r.
  Then B/(beta)=Z/Delta Z, P is in beta B iff Delta divides rho,
  I=(beta,P)=(beta,G), and B/I=Z/G Z.
  For every y in I with N(y) nonzero, odd(N(y))=G[I:yB].
  Consequently the minimum mu_B of these odd norms satisfies
  G<=mu_B<=Delta, and mu_B=G iff I is principal.
  In particular closure Delta|rho forbids a regular additive
  representative hP+beta g of odd norm strictly below Delta.
status: proved
tier: 0
depends_on: []
created: 2026-10-25T00:42:30Z
updated: 2026-10-25T00:42:30Z
---

# theory/g0_cycles/L1122_additive_cycle_ideal_minimum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1122_additive_cycle_ideal_minimum/_proof|_proof]]: Evaluation and determinant-index proof of the additive ideal minimum, with the sufficient divisor construction and product-order scope.

***

The [proof](_proof.md) works in the original dyadic order, including
reducible rational algebras. Regular means nonzero determinant, not merely
a nonzero element. The extra index $[I:yB]$ is a real obligation:
$G<\Delta$ alone need not give a small-norm representative.

**Standing.** Author-recorded, tier 0. The proof uses only evaluation,
polynomial division and finite module indices; it imports no external
Diophantine estimate.

**Relationship to the coprime interface.**
[[theory/g0_cycles/L1053_coprime_cycle_norm_interface/_index|L1053 gives the
coprime-cell normalization and energy estimate]]. Here no coprimality of
$K,A$ is assumed, and no energy estimate or uniform selector is asserted.
[[theory/g0_cycles/L1123_repeated_word_norm_masking/_index|L1123 exhibits
$G<\Delta$ with $\mu_B=\Delta$]], so replacing the minimum by the gcd is
false even with unrestricted additive support.

**Integrality and controls.** Full divisibility is consumed at
$P\in\beta B$. The same norm implication holds with $z-3$ replaced by
$z-M$ and the signed forcing included in $P$. It therefore preserves
actual negative $3x+1$, positive $3x-1$ and positive $5x+1$ cycles.
Positivity alone supplies no strict norm saving.

## Roadmap

The ideal statement is complete at author standing. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/_index|additive-representative
sketch]] retains exact finite certificates and the open uniform primitive-word
selection problem. That problem is not discharged by this interface.
