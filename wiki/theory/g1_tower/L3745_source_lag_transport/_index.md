---
name: theory/g1_tower/L3745_source_lag_transport
desc: Literal parity-lag transport retains the coupled source and normalized covariance; exact deep-run examples refute small-rank and cheap output-preserving substitutes.
tags: []
sources: []
id: L3745
statement: |
  Fix one positive integer shortcut orbit with odd multiplier a>=3 and
  toll c=+-1. Write f_t(u)=u^x_t, p_t=x_t mod 2, d_t=f_t(u)-u^c f_t(u^a),
  and L(v) for lower triangular K-row Toeplitz convolution by v.
  With J the lower shift and P=diag(p_t), put
  R=f_0(u^2)I+J[(I-P)L(f(u))+u^c P L(f(u^a))].
  Then L(f(u^2))=R+Q, Q=J[P L(d)-L(p d)]. In particular
  Q_(t+1,j)=(p_t-p_(t-j))d_(t-j); replacing L(p d) by L(d)P is invalid.
  If E,O count even and odd times 0,...,K-2, then
  integral ||Q||_F^2=2EO. The integral of ||Q(1-s)||^2 is twice the
  parity-switch count on these times. If K=2D+2 and the sole even time
  among 0,...,K-2 is D, then rank Q=D almost everywhere.
  For A_R=I+R*R, B_R=A_R^(-1), tau_R=1/(e_0*B_R e_0),
  g_R=tau_R B_R e_0, V_R=B_R-g_R g_R*/tau_R,
  A=I+(R+Q)*(R+Q) and Delta=A-A_R, the true normalized causal cost tau
  satisfies tau/tau_R=det(I+B_R Delta)/det(I+V_R Delta).
  If U embeds the zero-first-coordinate subspace and b=U*Delta g_R,
  then tau=g_R*A g_R-b*(U*A U)^(-1)b.
  For the ternary map put H=f_0(u^2)I+u J L(f(u^3)),
  E=L(f(u^2))-H and h_op=(I-H^(-1)E)(1-s), with zero-padded
  coefficients of 1-s. For actual sources with parity word
  1^D 0 1^D 0, D>=2, K=2D+2 and n=0 mod 3, this correction preserves
  the causal output H(1-s). At a primitive cube root of unity its
  squared multiplier norm is (13+3^D)/2
  and its causal energy is (21+3^D)/2, whereas 1-s has complete energy 13.
  Such finite sources exist for every D. The retained literal D=16 source
  is also a globally present-dominated pair; neither the arbitrary-D
  family nor a pointwise character calculation is an infinite H1 example.
status: proved
tier: 0
depends_on: [L3744, L3743]
created: 2026-10-28T10:39:13Z
updated: 2026-10-28T10:39:13Z
---

# theory/g1_tower/L3745_source_lag_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3745_source_lag_transport/_proof|_proof]]: Exact lag selectors, defect rank and the complete new constrained metric preserve the literal source and both determinant normalizations.

[[theory/g1_tower/L3745_source_lag_transport/delayed_correction|delayed_correction]]: A delayed Toeplitz correction preserves the causal output but has exponential multiplier cost at an actual ternary character; full-energy scalar minimization pays the direction.

[[theory/g1_tower/L3745_source_lag_transport/evidence/_index|evidence/]]: Exact rational matrices and complete cyclotomic convolutions check source selectors, normalized determinant ratios and paid delayed directions.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
literal source identities, constrained metric and exact rank count.
The [delayed correction](delayed_correction.md) constructs the failed
output-preserving trial and its paid scalar repair. The
[evidence](evidence/_index.md) uses exact rational and cyclotomic
arithmetic, with all finite product rows retained.

The construction consumes the constrained covariance and block update
of [[theory/g1_tower/L3744_causal_graph_innovations/_index|L3744]]. The
global present-domination assertion for the two fixed depth-16 and
depth-64 sources consumes
[[theory/g1_tower/L3743_pd_return_local_cost/_index|L3743's entire-future certificates]].
Their finite parity words are also checked directly here. No other
source in the arbitrary-depth family is claimed globally
present-dominated.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/causal_transport|remaining source estimate]]
must bound the complete weighted innovation, with the old covariance
at u^2 retained. The stated failures concern specific replacements
for that object. They do not exclude a cumulative estimate under the
entire H1 premise or prove a ternary-specific upper gain.
