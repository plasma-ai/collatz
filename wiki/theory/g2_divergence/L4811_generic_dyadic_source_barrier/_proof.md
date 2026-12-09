---
name: theory/g2_divergence/L4811_generic_dyadic_source_barrier/_proof
title: "Generic dyadic sources have shallow returns and growing grid mass \u2014 proof"
desc: "Biased product parity laws satisfy literal-depth H2(0) but have the minimal fourth moment and growing logarithmic mass on sufficiently fine primitive grids; fixed ordinary sources are outside the conclusion."
tags: []
sources: []
created: 2026-10-27T11:50:00Z
updated: 2026-12-09T08:21:53Z
---

# Generic dyadic sources have shallow returns and growing grid mass — proof

This proves [[theory/g2_divergence/L4811_generic_dyadic_source_barrier/_index|L4811]]. All torus measures are normalized. The proof is author-recorded; no independent review is claimed.

## Literal-depth cylinders

Parity residue induction gives a bijection between words of length q and
residues modulo 2^q: each next parity selects exactly one of the two lifts.
This holds for every odd a and odd c. (In the (3, +1) shortcut case, this parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Conditional on the first m parity
bits, the next q bits specify xi_m modulo 2^q, and each residue has
probability at most r^q, where r=max(rho,1-rho)<1.

Put q_h=floor(2h/3)+1. The event v2(xi_h+1)>=q_h specifies one residue
modulo 2^q_h and hence one word of that length. It need not mean a run
of odd steps: for 3x-1, source 1 has depth one but stays odd, and source
3 has depth two but its next state is even; for 5x+1, source 3 has the
same mismatch. Literal depth cylinders are required.

Choose H=3L so that

    T_H=sum_(h>=H)r^(floor(2h/3)+1)
       =(2r+r^2)*r^(2L)/(1-r^2)<1.

Prescribe H initial even steps. Before time H every state is even and
has depth zero. For h>=H, the prohibited depth cylinder uses parity bits
starting at h, beyond the prescribed prefix. A conditional union bound gives

    P(time zero is full pd of depth zero)>=(1-rho)^H*(1-T_H)>0.

Translated events have the same positive probability. Infinitely many
occurrences is a shift-invariant tail event of the independent bits, hence
has probability zero or one. If it had probability zero, the Cesaro means
of the occurrence indicators would tend almost surely to zero. Bounded
convergence contradicts their common positive mean. Thus H2(0) holds
almost surely for all the stated maps. The null states with infinite depth
can be omitted.

## Fourth moments on primitive grids

Condition on the bits before the largest index m of a nontrivial balanced
quadruple i+j=k+l. Here nontrivial means {i,j}!={k,l} as multisets.
The largest index occurs exactly once: occurrence on both sides would
cancel and force equality of pairs, while a repeated maximum on one side
forces it twice on the other by the time-sum equation.

Backward iteration gives, for j<m,

    xi_j=2^(m-j)*a^(-o_(j,m))*xi_m+gamma_(j,m),

with the coefficients fixed by the conditioned bits. Therefore the spatial
quadruple difference is kappa*xi_m+gamma with kappa odd. Its probability
of vanishing modulo 2^q is at most r^q, conditionally and unconditionally.
The primitive 2^Q-th-root mean of the character with exponent b is

    w_Q(b)=2*[2^Q divides b]-[2^(Q-1) divides b].

There are at most N^3 time-balanced ordered quadruples. The probability
that any nontrivial one contributes at resolution Q(N) is at most
N^3*r^(Q(N)-1). Summability and the elementary Borel-Cantelli inequality
leave none for all sufficiently large N, almost surely.

Time orthogonality always gives the second moment N. Only the identical
pairs remain in the fourth moment, giving 2N^2-N. If Z=|F_N|^2 on this
finite spatial grid and the time circle, Cauchy-Schwarz applied on Z>=N/2
gives probability at least 1/8. Hence

    p_(Q(N))(F_N)>=log(1+N/2)/8

for all sufficiently large N. All assertions here concern dyadic characters
of one 2-adic history; they are not ordinary two-torus polynomial integrals.

## Exact scope of the countermodel

Each specified ordinary integer fixes all its parity bits and has probability
at most r^m for every m, hence zero. The countable set of ordinary integers
also has probability zero. Requiring zeta^xi=zeta^n for every dyadic root
zeta forces xi=n in Z_2, and is not an almost-sure constraint.

Equivalently, compatible least representatives r_q of a fixed 2-adic state
satisfy r_(q+1)=r_q or r_q+2^q. Boundedness of r_q forces stabilization and
an ordinary nonnegative integer. Generic sources do not possess the bounded
representatives of one original positive orbit. Choosing a fresh least
representative at each resolution changes earlier polynomial exponents;
it does not construct compatible ordinary prefixes.

Thus the result blocks suppliers whose premises all survive on this generic
law. It does not rule out an estimate using one literal monomial u^n, exact
integer successors and the simultaneous degree information of that orbit.
The ternary versus quinary quadrature margins also do not themselves become
a mass gain. The exact-source construction remains outside this barrier.
