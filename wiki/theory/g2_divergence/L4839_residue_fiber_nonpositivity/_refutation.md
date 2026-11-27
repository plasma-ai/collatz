---
name: theory/g2_divergence/L4839_residue_fiber_nonpositivity/_refutation
title: "Refutation of L4839"
desc: "Author refutation of L4839: Source 27 at full-pd cut 72 has a positive logarithmic six-root fiber at scale three and a positive resolvent fiber at scale four."
tags: []
sources: []
created: 2026-10-27T23:19:21Z
updated: 2026-10-27T23:19:21Z
---

# Refutation of L4839

At n=27,N=72, complete the original shortcut history through its eventual cycle. The full-future depth test certifies cut 72. Set s=1 and let u range over the six sixth roots in order. The exact successor-density values are

    (5184,36,1884,144,1884,36).

For lambda=4^(-3), form f_j=1+lambda Y_j. Let p_j=(f_j+f_(j+3))/2, q_j=(f_j+f_(j+2)+f_(j+4))/3 and d=sum f_j/6, with indices modulo six. The exact product of R_j=f_j d/(p_j q_j) is

    4906633359956724574173125/4240727163552834879750144>1.

Hence I_fiber=(1/6)log(product R_j)>0. From log z>=1-1/z,

    I_fiber>=665906196403889694422981/29439800159740347445038750>0.

At lambda=4^(-4), the same density values give

    J_fiber=(1/6)sum_j(1/p_j+1/q_j-1/f_j-1/d)
      =429945886846/46711402539975>0.

At scale three this resolvent cell instead equals -513865530068303/22817471584650600. Thus the two signs must be tested separately. Both positive witnesses lie within the useful scales r<J_72=8.

The logarithmic decomposition at scale three has Gamma=171003287/141354048 and P=41744521/35338512, so Gamma-P=4025203/141354048. The nonnegative residual K is not enough to absorb this positive excess.

These are not isolated-point artifacts. To make the assertion quantitative, center the time and spatial monomial exponents by any fixed common monomial. For either log(1+lambda||v||^2) or lambda||v||^2/(1+lambda||v||^2), the radial gradient is at most sqrt(lambda). The norm of a phase derivative of the normalized root vector is at most the sum of the absolute centered exponents. Each four-term fiber cell therefore has phase derivative bounded by four times that quantity. If ell is the positive rational lower bound above, choose each phase radius at most ell/(4 max(1,L)), where L is the corresponding four-term derivative bound. The cell stays at least ell/2 on that box. Since pi<4, its normalized area is at least the product of the radii divided by 16; the positive-part integral is at least ell times their product divided by 32. The evidence uses these rational bounds for both witnesses. No statement about the sign of the total integral follows.

The exact coefficient identities Q_N=F_N+s^N u^(x_N)-u^27 are retained. No independent phase model or varying completed seed enters the witness.
