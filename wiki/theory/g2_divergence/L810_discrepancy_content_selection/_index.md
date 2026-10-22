---
name: theory/g2_divergence/L810_discrepancy_content_selection
title: Integral selection by discrepancy normalization and boundary correction
desc: |
  L810: four integral first-failure constructions with explicit height,
  actual jump and same-prime escape paid together.
tags: []
sources: []
id: L810
statement: |
  Write H for coefficient sup norm and W for coefficient one-norm.
  Let p be5 or23, L>=0, N>=2L+2, R=floor(N/2), s=2R+1-N,
  and F=sum_(j=0)^(3R) a_j X^j with every a_j in{-1,1}.
  Suppose G is integral, 1<=deg G<=L+1, G(1)=0, p does not
  divide G(0), [GF]_j=0 for L+2<=j<N, and delta=[GF]_N is a
  p-unit. For g_j=a_j-a_(j-1), j>=2, let L_p(m) be the least
  recurrence order on g_2,...,g_(m+1), with normalized constant
  coefficient and recurrence required from zero-based index equal
  to that order. Then L_p(N-2)<=L<N-1-L<=L_p(N-1), and the
  actual jump N1=N-2 has associated level R. For
  M_R[i,k]=a_(2R+1+i-k), 0<=i<R, 0<=k<=2R, rank_Fp M_R=R.
  (a) If delta divides every e_i=[GF]_(N+i), 0<=i<R, put
  U=sum_(i=0)^(R-1)(e_i/delta)X^i, h=sum_(i=0)^(R-1)
  a_(2R+1+i)X^i, I_R(U)=sum_(j=0)^(R-1)|[X^j]U^(-1)|,
  v=(h/U) mod X^R and Q=delta-X^s Gv. Then Q is integral,
  deg Q<=2R, M_R Q=0, Q(1)=delta, and
  H(Q)<=|delta|+W(G)I_R(U).
  (b) Suppose instead N=2R+1, G(0)=1, B=P/G with integral P
  of degree below d=deg G, and F=B+X^N E modulo X^(3R+1),
  for integral E with E(0)=delta and e=deg E<R. Let nonzero
  integral f satisfy deg f+e<=2R and [fB]_(N-j)=0 for1<=j<=e.
  Define T=sum_(i>=0)[fB]_(N+i)X^i, A=GT,
  v=(A/G^2+Ef/G) mod X^R and Q=Ef-Gv.
  Then A is integral with deg A<d, and Q is integral, deg Q<=2R,
  M_R Q=0 and Q(1)=E(1)f(1). Put I=I_R(G) and
  K=max{|[X^n]B|: N-deg f<=n<=N+d-1}. Its height obeys
  H(Q)<=W(E)H(f)(1+W(G)I)+K W(G)^2 W(f)I^2.
  (c) Retain the B,P,G,N,E hypotheses of(b), replacing its
  filter hypothesis as follows. Let E=2J with
  J having unit leading coefficient and degree 1<=e<R. Divide
  S=sum_(i=0)^(R-1)[X^(N+i)]B X^i=JZ+T, deg T<e,
  over the integers. Suppose nonzero integral f has f(1)=0,
  deg f+e<=2R, all b_n=[X^n]B are odd on
  N-deg f<=n<=N+d-1, and
  D_f=sum_(i=0)^(e-1) sum_(k=i+1)^e J_k[fB]_(N+i-k)X^i=-2T.
  Set A=G tail_N(fB), W0=2+Jf,
  v=(A/(2G^2)+(Z+W0)/G) mod X^R, Q=W0-Gv.
  Then A/2,v,Q are integral, deg Q<=2R, M_R Q=0, Q(1)=2,
  and H(Q)<=H(W0)(1+W(G)I)+W(G)H(Z)I+
  (K/2)W(G)^2 W(f)I^2, with I=I_R(G) and the same K as(b).
  (d) Retain only the B,P,G,N,E hypotheses of(b). Suppose
  E=c(lambda-V), with nonzero integers c,lambda, and integral
  V whose coefficients below degree m>=1 vanish. Put
  k=floor((R-1)/m), Z=sum_(j=0)^k lambda^(k-j)V^j,
  h=tail_N(F) mod X^R, v=(hZ/G) mod X^R,
  Q=c lambda^(k+1)-Gv. Then Q is integral, deg Q<=2R,
  M_R Q=0, Q(1)=c lambda^(k+1), and
  H(Q)<=|c||lambda|^(k+1)+W(G)I_R(G)
  sum_(j=0)^k |lambda|^(k-j)W(V)^j.
  Whenever the displayed Q(1) is a p-unit, the appended all-ones
  row raises rank to R+1 at the same actual jump. These are
  sufficient constructors, not assertions of source-uniform occurrence.
status: proved
tier: 0
depends_on: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T12:40:45Z
---

# Integral selection by discrepancy normalization and boundary correction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L810_discrepancy_content_selection/_proof|_proof]]: A cross polynomial certifies the actual jump. Exact convolution and
boundary identities give four integer selectors with explicit height.

[[theory/g2_divergence/L810_discrepancy_content_selection/evidence/_index|evidence/]]: Complete small polynomial controls, all four enlarged signed domains,
exact affine-boundary arithmetic and a modular certificate for a
whole-family obstruction, with each claimed reconstruction cost paid.

[[theory/g2_divergence/L810_discrepancy_content_selection/pulse_controls|pulse_controls]]: Four actual low-score successor windows. Whole filtered and affine
families fail on two inputs; different exact constructions pay direct
integer escapes at those same levels.

***

**Standing.** Elementary author proof by Plasma AI, tier0. The
[proof](_proof.md) establishes the four integral constructions and pays
their heights. No independent verification is recorded.

The normalization in (a) removes common content from the entire
first-failure operator before inversion. Part (b) instead cancels
the finite boundary terms of a rational continuation. It remains
available when the first discrepancy does not divide later ones.
Part(c) replaces the zero boundary by a prescribed boundary correction;
its sum is2 even when E(1) is divisible by115. None assumes that an
arbitrary rational vector has a small integer lift.
Part(d) uses the location of the later errors to truncate denominator
clearing after a paid number of terms.

The [finite pulse controls](pulse_controls.md) give four actual
qualifying windows at R=280374, including a selector when the
common-content hypothesis fails. They also give a qualifying
thirteen-change control on which the whole stated low-degree filter
family remains trapped after primitive normalization. Part(c) repairs
that SAME control below2^(2R), with sum2. This separates the failed
family from the successful direct integral construction.
Moving the thirteen changes to the far end defeats the whole affine
ansatz in(c), but part(d) repairs that same fourth qualifying window
with sum32768 and height below2^2696.

**How to verify.** Read the proof and finite-control reduction,
then run the [exact evidence](evidence/_index.md). Finite tests
check algebraic conventions and all finite qualification data;
the formulas prove the general implications.

## Roadmap

The four sufficient constructors are proved at author tier0.
The [discrepancy investigation](../../../research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/discrepancy_content/_index.md)
keeps their source-occurrence and full-quotient obligations explicit.
No universal selector, P5 conclusion or L528 conclusion follows.
