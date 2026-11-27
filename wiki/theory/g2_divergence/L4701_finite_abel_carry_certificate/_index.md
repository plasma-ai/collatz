---
name: theory/g2_divergence/L4701_finite_abel_carry_certificate
title: Finite Abel certificates for variable carry blocks
desc: Coefficient cancellation yields an exact finite Abel identity, positive-source nonvanishing criteria, and binary precision with full content removal and original-source pullback.
tags: []
sources: []
id: L4701
statement: >-
  Let r>p>=0, let a>=3 be odd, and let r consecutive nonempty binary
  blocks for the shortcut map with odd branch (a x+1)/2 have lengths
  ell_j, odd counts d_j and affine constants B_j. Set t_j=sum_(k<j)ell_k,
  O_j=sum_(k<j)d_k, alpha=2^ell/a^o and
  c_j=B_j 2^(t_j-ell*j) a^(o*j-O_(j+1)), for arbitrary integers ell,o>=0.
  Put S_j=sum_(k<j)c_k alpha^k. Suppose Q is an integer polynomial of
  degree at most p, [QF]_m=0 for p<=m<r, F=sum_(j<r)c_j z^j,
  and P=[QF]_(<p). With T_i=sum_(k<=i)Q_k alpha^k one has
  n Q(alpha)+P(alpha)=Q(alpha)(n+S_(r-p))
  +sum_(i<p)T_i(S_(r-i)-S_(r-i-1)) for every real n.
  If Q(alpha)>0 and all T_i>=0, then P(alpha)>=0 and this form is
  positive for every real n>0. Alternatively,
  |Q(alpha)|(1+S_(r-p))>sum_(i<p)|T_i|(S_(r-i)-S_(r-i-1))
  implies nonvanishing for every real n>=1.
  If an integer n follows the blocks, D is a positive integer clearing
  Q(alpha),P(alpha), (A,B)=D(Q(alpha),P(alpha)) is nonzero, and
  g=gcd(A,B)>0, then (A n+B)/g belongs to 2^M Z_2, where
  M=v_2(D)+min_(Q_i!=0)(v_2(Q_i)+ell*i+t_(r-i))-v_2(g).
  At an initial prefix (A_0 n+B_0)/2^t_0 the same assertion applies
  to the pulled-back pair (A A_0,A B_0+B 2^t_0), with precision
  M_0=v_2(D)+min_(Q_i!=0)(v_2(Q_i)+ell*i+t_(r-i))+t_0-v_2(g_0),
  where g_0 is that pair's full positive gcd. Every nonzero primitive
  form (A',B') of guaranteed precision N at one positive integer n
  therefore satisfies 2^N<=n(|A'|+|B'|).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:58:05Z
updated: 2026-10-27T11:58:05Z
---

# Finite Abel certificates for variable carry blocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4701_finite_abel_carry_certificate/_proof|_proof]]: Summation by parts proves the real certificate, while integral block endpoints give the binary valuation after full content removal.

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0.
No independent examination or formal verification is asserted.
The [proof](_proof.md) is finite and uses no real convergence assumption.

**Conventions.** The numerator degree is strictly less than p; cancellation
starts at degree p. This is a different convention from allowing numerator
degree p. In the last inequality A',B' denote the final primitive pair.
The precision is a guaranteed lower bound, not an assertion of exact
valuation. Negative M is permitted.

**Area frame.** The
[[theory/g2_divergence/_index|g2 divergence chapter]]
frames the fixed-positive-source problem. This claim supplies nonvanishing
and divisibility to the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|seed-residue sketch]],
but supplies no bound on the height of suitable forms.

**How to verify.** Read the finite telescoping and summation-by-parts proof.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|shared exact evidence]]
checks the formulas, full content, prefix pullbacks, cone failures and
repairs, and signed/quinary controls. Its entry point is documented there.
Finite checks do not replace the proof.

## Roadmap

The certificate is established at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integral_cone|small-image construction]]
retains the separate, open implication from actual H2 and divergence to
cofinal forms whose binary precision exceeds their primitive height.
