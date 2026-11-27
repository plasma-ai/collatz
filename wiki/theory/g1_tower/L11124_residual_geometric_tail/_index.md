---
name: theory/g1_tower/L11124_residual_geometric_tail
desc: Complete residual dipoles give a logarithmic harmonic cutoff with a summable tail and a normalized full-energy construction.
tags: []
sources: []
id: L11124
statement: |
  Fix one positive shortcut orbit with odd multiplier a>=3, toll c in
  {-1,1}, and positive marks v_t=(a-2)x_t+c on the prefixes considered.
  Let w=s chi(a/2), Z_N=sum_(t<N)s^t chi(v_t), R_N=(1-w)Z_N, and
  M(P)=integral log(1+|P|^2) in time and all rational-character coordinates.
  At consecutive heads h_j (zero and every time following an even step),
  write b_j=h_(j+1)-h_j and eta_j=s^(h_j)chi(v_(h_j)/v_0). The normalized
  residual insertion is P_j=eta_j(1-w^(b_j)). For the whole old residual B,
  set W=1+|B|^2, D=(W+|P_j|^2+sqrt((W+|P_j|^2)^2-4|P_j conjugate B|^2))/2,
  r_j=P_j conjugate(B)/D and delta_j=log(D/W). Then |r_j|<=(sqrt(5)-1)/2.
  Let K_j be the least nonnegative integer with 3^K_j>=12(j+1)^2 2^K_j.
  The balance A_J=sum_(j<J)[integral delta_j+2 Re sum_(1<=l<=K_j)
  (-1)^(l+1)integral(r_j^l)/l] satisfies |M(R_(h_J))-A_J|<1.
  Terms killed by the full old-character quotient may be omitted.
  Also |M(R_N)-M(Z_N)|<=log 4. There are time-Hardy parameter multipliers
  h_J with integral log|h_J(0)|>=0 and complete Z energy at most
  4 exp(A_J+1), with time-polynomial approximants at each fixed cut.
  No bidisk-origin polynomial assertion or H1 upper bound on A_J is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:08:39Z
---

# theory/g1_tower/L11124_residual_geometric_tail

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11124_residual_geometric_tail/_proof|_proof]]: Complete residual dipoles give a logarithmic harmonic cutoff with a summable tail and a normalized full-energy construction.

***

The [proof](_proof.md) is author-recorded, tier zero. No independent review,
formal verification, or solution of L527 is claimed.

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/_index|The complete residual construction]] explains the use and
limits of this result. [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/evidence/_index|Its executable evidence]]
rebuilds the relevant finite witnesses and retains every endpoint. The infinite
statements rest on the written proof, not on a finite search.

## Roadmap

The stated result is proved. The cofinal upper estimate for the cumulative
signed price under all-level H1 at one original integer remains open.
