---
name: theory/g1_tower/L3584_signed_binary_energy_transport
desc: Exact signed price transport of all-run binary energy across a positive shortcut stretch, with its full subtraction cost.
tags: []
sources: []
id: L3584
statement: |
  Let s>=1 be an integer, p>0, alpha=log2(3), beta>=alpha, and
  lambda=p+beta. Set E_s(z)=sum_R (length(R)-s)_+ over binary one-runs,
  and Phi_q(M)=sup_{a>=0}(E_s(3^a M-1)-qa) for positive odd M.
  Suppose positive odd B0,m,A and integers G,o,d with 0<=o<=G and d>=s
  satisfy 2^(G+d)m=3^o B0+A and log2(A/2^G)<=(alpha-1)o.
  Put B1=3^d m. The resource Phi_lambda(m) is finite and attained, and
  Phi_p(B0)>=(G+d-s)+Phi_lambda(m)-log2(A)-po-2, in the extended reals.
  If Phi_p(B0) and Phi_p(B1) are finite, set
  R=Phi_p(B1)-pd-Phi_lambda(m). Then
  Phi_p(B1)-Phi_p(B0)<=-(1-p)d+(alpha-1+p)o+s+2+R.
  Moreover R=sup_{b>=d}(E_s(3^b m-1)-pb)-Phi_lambda(m), so R is signed.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:07:17Z
---

# theory/g1_tower/L3584_signed_binary_energy_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3584_signed_binary_energy_transport/_proof|_proof]]: The window-count subtraction bound, finite high-price envelope, and exact signed stretch inequality.

***

**Standing.** Author-recorded, tier 0. The [elementary proof](_proof.md)
includes the binary subtraction bound and all exponent charges. No source
theorem, low-price finiteness theorem, or independent verification is assumed.

The residual R can be negative. Restricting its optimizing exponent to
b>=d preserves consumption by the actual odd run. Replacing it by a full
unrestricted price spread weakens the estimate.

**How to verify.** Read the proof. The
[[theory/g1_tower/L3583_monotone_high_price_phase/evidence/_index|related finite evidence]]
checks the binary window convention and explicit residual lower bounds;
it does not replace the proof or establish low-price finiteness.

## Roadmap

The stated conditional inequality is proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/price_transport/_index|H1 application]]
needs a finite initial low-price resource and cofinal subcritical accumulated
signed loss. Those arithmetic inputs remain open.
