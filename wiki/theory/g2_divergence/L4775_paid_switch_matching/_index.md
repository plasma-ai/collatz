---
name: theory/g2_divergence/L4775_paid_switch_matching
title: "Paid matching of the original switch bank"
desc: "Adjacent singleton and length-two runs give a paid four-core bank; its matching bound yields a boundary estimate conditional on one uniform price inequality."
tags: []
sources: []
id: L4775
statement: |
  Let N>=20 be an ordinary integer congruent to 20 modulo 30 with
  v_2(N) in {1,2}, Z_N=7(3^N-1)/22, and w a nonempty accepted literal
  word from Z_N under f_d(z)=(3^d*z+2^d)/2^(d+1), with all departure
  and endpoint depths in {2,3}. Use the switch path, g(w), Phi_6(w)
  and kappa_S defined on this card, and let n_2,n_3 count individual
  blocks. Then g(w)<=min(n_2,n_3) and Phi_6(w)<=6g(w). A minimizing
  partition uses only pairs enclosing runs of length one or two; the
  normalized group coefficients lie in {+/-1,+/-11,+/-17,+/-473}.
  If it has h groups, the source, initial term and groups yield a
  primitive vector of dimension h+2 and height H<=7*3^(N+O), where
  O=sum d. Its normalized product for coordinate forms at infinity,
  three and eleven and the full-sum form replacing the source at two
  is (7*product(K))*2^(-q)/H^(h+2), where
  q=T+v_2(22*z_end+7+c(d_last))>=T and T=sum(d+1).
  If there is one real C such that
  T<=(1/20)*log_2(7*3^(N+O))+Phi_6(w)+C for every such N,w,
  then there is one real C' with T<=lambda*N+C' for every such N,w,
  where lambda=7*log_2(3)/(5*(4-log_2(3)))<23/25.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:20:00Z
updated: 2026-10-28T01:28:24Z
---

# Paid matching of the original switch bank

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4775_paid_switch_matching/_proof|_proof]]: The path matching bounds group count by each block count; exact local cores and a fixed-place product give the conditional consumer.

***

**Standing.** Elementary author-recorded proof, tier 0. The grouping,
normalized product and conditional consumer are proved. The uniform
price premise is not proved, and no Subspace-Theorem uniformity is
assumed in the construction itself.

Use Dset={z>=4:v_2(z) in {2,3}}, f_d(z)=(3^d*z+2^d)/2^(d+1),
and accepted literal words as in the statement. All cuts use one
ordinary exponent N. Let c(2)=81, c(3)=9 and Y=22z+7. If the maximal
runs are (d_r,m_r), their switch terms are

```text
B_r=(c(d_(r+1))-c(d_r))*2^T_r*3^(O-O_r),  1<=r<R.
```

The initial bank term c(d_1)*3^O is kept separate. The switch terms
are the vertices of a path. Adjacent vertices enclose one interior
run (d,m). A pair has normalized coefficient, up to sign,
3^(dm)-2^((d+1)m). Write kappa_S for the positive part coprime to
2,3,11, where S={infinity,2,3,11}.

Let g(w) be the number of groups after a maximum matching using only
pairs enclosing a run of length one. Define Phi_6(w) as the minimum
of 6h+sum log_2(K) over partitions of all switch terms into adjacent
singletons and pairs, where h is the number of groups, K=1 for a
singleton, and K=kappa_S(3^(dm)-2^((d+1)m)) for a pair. An empty
switch list has h=Phi_6=0. The minimum is computed exactly by
minimizing the positive integer 64^h*product(K).

The [proof](_proof.md) supplies every coefficient and normalization.
[[theory/g2_divergence/L4776_uniform_paid_power_bank/_index|W6 is precisely the unproved uniform price premise]]
used by the conditional consumer. In particular, finite fixture checks
do not estimate its constant.

## Roadmap and verification

The stated construction and implication have no remaining proof gap
at author level. Proving W6 needs a uniform global argument for this
ordinary-power point set. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/cost_failures|same-source merger failure]] rules out a local
monotone-fee proof, not W6. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/periodic_coverage|periodic extension]] retains its source and
denominator charges. Growing periods and unrestricted H2 remain open.
Run the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/evidence/_index|exact matching and guard evidence]].
