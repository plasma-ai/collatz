---
name: theory/g2_divergence/L4837_complete_product_local_nonincrease/_refutation
title: "Refutation of L4837"
desc: "Author refutation of L4837: The exact all-degree conditional optima on source 27 increase from full-pd cut 72 to 74 at scale seven, even with every original earlier cut retained."
tags: []
sources: []
created: 2026-10-27T23:19:21Z
updated: 2026-10-27T23:19:21Z
---

# Refutation of L4837

Generate source 27 through its entire eventual 1,2 cycle. The complete future test with d_t=v2(x_t+1) selects 72 and 74 at depth at most two and excludes 73. At each cut K<=N and scale k<=3, retain exactly L4820's coefficients grouped by displacement and dyadic lag cutoff. Exact rational row reduction is performed separately within each displacement, preserving every original column.

At N=72 the resulting algebra has pure cosine frequencies (2,-30),(2,-15),(5,-18). Every other retained row is measurable in these pure generators. These frequencies generate the lattice Z times 3Z. At N=74 the pure frequency (1,1) is also present; the generated lattice is Z^2. The exact replay checks measurability of every grouped row, not merely the rank of their combined support.

To justify the conditional projection, consider pure cosines at three or more distinct frequency directions spanning rank two, and let Lambda be their integer lattice. Away from a finite union of lower-dimensional analytic sets, their common fibers consist of the translations by the annihilator of Lambda and their common negatives. Indeed equality of each cosine selects a sign for each frequency. Two independent frequencies give finitely many possible lifts. A third direction with nonzero coefficients along both forces those two signs to agree, except on the exceptional sets; the remaining directions then force the same sign. The residual translations are exactly the annihilator. Haar weights of the translation and inversion branches agree. For a globally inversion-symmetric polynomial Y, conditional expectation is therefore its Fourier projection onto Lambda. The exceptional sets have measure zero. This argument concerns individually measurable pure cosines; it is not a claim about arbitrary grouped supports.

The original successor density Y is inversion-symmetric. Consequently, writing C_3 for spatial cube-root averaging,

    a=E[Y_72|G_72]=C_3Y_72,
    b=E[Y_74|G_72]=C_3Y_74,
    c=E[Y_74|G_74]=Y_74.

Exact pair counts give integral a=72, integral c=74, integral a^2=8212 and integral c^2=11090. At lambda=4^(-7)=1/16384, use z-z^2<=z/(1+z)<=z for every z>=0. It follows that

    W_(74,7)-W_(72,7)
      >=2/16384-11090/16384^2=10839/134217728>0,
    W_(74,7)-W_(72,7)<=10245/67108864.

The evidence checks these moments directly from the original successor exponents. It also checks Q_N=F_N+s^N u^(x_N)-u^27 for N=72,74.

The fixed-new-cut refinement is positive: ||c-b||_2^2=2410, with b(1,1)=3130 and c(1,1)=5476. That fact does not sign the window balance

    W_B-W_A=T-R,
    T=lambda integral (Y_B-Y_A)/[(1+lambda a)(1+lambda b)],
    R=lambda^2 integral (c-b)^2/[(1+lambda b)^2(1+lambda c)].

Here Y_B-Y_A=|Q_B-Q_A|^2+2 Re(Q_A conjugate(Q_B-Q_A)). The positive lower bound above is for the complete T-R. A source-dependent cumulative allowance, or a hypothesis restricted to hypothetical divergent histories, is not refuted.
