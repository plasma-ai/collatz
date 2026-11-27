---
name: theory/g0_cycles/L10600_coupled_height_consumer
desc: "Finite-level height corrections have exact linear admission, edge and maximum guards; two source-selected levels produce closed native and retained rational returns."
tags: []
sources: []
id: L10600
statement: |
  Let m>=3 and b be odd integers and let x be one positive odd rational
  cycle with 2^e_i x_(i+1)=m x_i+b, positive word e, counts K,A,
  D=2^A-m^K, Lr_i=2^e_i r_(i+1)-m r_i and G=bL^(-1).
  Let Q be a positive odd integer, d=abs(D)/gcd(abs(D),abs(bQ)),
  S_i=sum_(j<i)e_j, W_i=m^(K-1-i)2^S_i and M=max x.
  Fix integers w>=1 and p_i>=w.
  For integers 0<=t_i<=w put q_i=2^p_i, f_i=2^w-2^(w-t_i),
  u=Gq, B=G diag(q/2^w), h=p-t, and C_p=sum_i W_i q_i.
  The word v=e+Delta p+t-shift(t) gives a positive literal target
  whose conductor divides Q and whose maximum is strictly below M
  exactly when v_i>=1 for all i,
  2^w C_p-sum_i W_i q_i f_i=0 modulo d, and
  (Bf)_i-M q_i f_i/2^w>u_i-M q_i for all i.
  The target is y_i=(u-Bf)_i/2^h_i and includes every cyclic seam.
  All its valuations are exact. Its primitive period divides K.
  For w=1, f=t is binary; for w=2, f_i=2 a_i+c_i with
  a_i=1[t_i>=1], c_i=1[t_i=2]. Intermediate levels need not be admitted.
  With the explicit source-selected minimum bases and drops in the proof,
  w=2 yields the ordinary 3x+5 return through 187 from the source through
  347, and a conductor-13 return through 131/13 from the 3x+1 source
  word (1^12,2,3,7). Their maxima are 2773 and 1853/13 respectively,
  strictly below the corresponding original maxima.
status: proved
tier: 0
depends_on: ["L10599"]
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:19:19Z
---

# theory/g0_cycles/L10600_coupled_height_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10600_coupled_height_consumer/_proof|_proof]]: Finite-level height corrections have exact linear admission, edge and maximum guards; two source-selected levels produce closed native and retained rational returns.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
received independent whole-statement review. No ordinary unit-source
existence theorem or solution of L526 is claimed.

**Dependency role.** [[theory/g0_cycles/L10599_rotation_minmax_lattice/_index|L10599 defines the source-height columns]] used to select the two finite bases. The linear consumer itself is derived in the proof.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/_index|discrete-correction sketch]] states how this result
enters a proposed descent and identifies the remaining ordinary-unit gap.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/evidence/_index|evidence contract]] specifies the exact finite
checks and their limits. Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/evidence/main.py` from the repository root.
The checks use exact arithmetic and remain active under Python optimization.
Finite checks do not establish the universal clauses of a theorem.

## Roadmap

The stated result has no open clause. The ordinary-source supplier in the
linked sketch remains open.
