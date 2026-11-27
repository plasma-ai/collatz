---
name: theory/g1_tower/L3744_causal_graph_innovations
desc: Exact causal block innovations and terminal completion preserve normalization; bounded integrated causal cost implies boundedness of the original integer shortcut orbit.
tags: []
sources: []
id: L3744
statement: |
  Let x_t be an infinite sequence of integers, c_t(u)=u^x_t, and L_K(u)
  its K by K lower triangular Toeplitz matrix. Set A_K=I+L_K*L_K,
  B_K=A_K^(-1), tau_K=1/(e_0*B_K e_0), g_K=tau_K B_K e_0 and
  V_K=B_K-g_K g_K*/tau_K. Then g_K is the normalized causal energy
  minimizer. If L_(K+r)=[L_K,0;C,D], Y=Cg_K and
  Gamma=I+DD*+CV_K C*, the new minimizer is
  (g_K-V_K C*Gamma^(-1)Y, -D*Gamma^(-1)Y) and its cost is
  tau_(K+r)=tau_K+Y*Gamma^(-1)Y. Here D restarts at c_0.
  The integrals T_K=integral log tau_K are nondecreasing and satisfy
  T_K<=integral log(1+|F_N|^2) for every N>=K, where
  F_N=sum_(t<N)s^t u^x_t and the latter integral is over both circles.
  If sup_K T_K is finite, there exist h,q in ell^2(L^2(T_u)),
  q=hF coefficientwise, with total squared norm at most one,
  h_0>0 almost everywhere and integral log h_0 finite.
  In particular, for the positive integer shortcut orbit with odd
  multiplier a>=3 and toll c=+-1, bounded T_K is equivalent to a
  bounded orbit. Equivalently, on cofinal cuts N there are time-polynomial
  corrections h_N with measurable spatial coefficients, h_N(0,u)=1,
  and uniformly bounded integral_(s,u)(|h_N|^2+|h_N F_N|^2).
  For the finite graph F_K, if B_tail maps a length-K multiplier to
  all product rows K through 2K-2, its complete normalized minimum is
  tau_K+Y_tail*(I+B_tail V_K B_tail*)^(-1)Y_tail,
  Y_tail=B_tail g_K. All these minima are pointwise in u.
  A causal minimizer itself need not have bounded complete energy:
  for F=sum_(j=0)^p s^j-2s^p, p>=3, its causal cost is at most seven but its
  omitted terminal energy is at least (p-2)^2/(p-1); the different
  correction 1-s has complete energy eight.
status: proved
tier: 0
depends_on: [L3710]
created: 2026-10-28T10:39:13Z
updated: 2026-10-28T10:39:13Z
---

# theory/g1_tower/L3744_causal_graph_innovations

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3744_causal_graph_innovations/_proof|_proof]]: Constrained inverse covariances give exact growing block corrections, a normalized weak limit and a separate complete terminal correction.

[[theory/g1_tower/L3744_causal_graph_innovations/evidence/_index|evidence/]]: Exact direct inverses, complete convolutions and rational Euler systems check the finite block identities, terminal failure and periodic controls.

[[theory/g1_tower/L3744_causal_graph_innovations/terminal_scope|terminal_scope]]: A single altered coefficient gives bounded causal cost but a linearly growing terminal norm; outer reflection fails while a different paid filter succeeds.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
finite matrix identities, compactness argument and shortcut-orbit
consequence. The [terminal example](terminal_scope.md) distinguishes
the causal norm from the complete finite norm. The
[exact evidence](evidence/_index.md) checks finite matrices and full
convolutions; it does not verify an infinite source estimate.

The bounded-orbit implication consumes only the general
**Integer-Hardy quotient lemma** of
[[theory/g1_tower/L3710_depth_multiplier_criterion/_index|L3710]], proved in
[[theory/g1_tower/L3710_depth_multiplier_criterion/_proof|its proof]],
with the integer Laurent coefficients specialized to the original
monomials u^x_t. It does not consume the depth-mark hypothesis of
L3710's main statement. The other assertions are proved directly here.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/causal_transport|source-dependent innovation estimate]]
would require summability of the nonnegative logarithmic increments
under the entire divergent H1 premise. No such upper estimate is
proved. The criterion is another equivalent boundedness consumer,
not a strictly weaker keystone or a proof of L527. Its finite-time
corrections have measurable spatial coefficients; spatial analyticity
in the bidisk is not asserted.
