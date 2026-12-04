---
name: theory/models_computation/ordered_phase_cover/L10995_dyadic_successor_cover/_proof
desc: Proof with exact scope, original-unit arithmetic, and control checks.
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# theory/models_computation/ordered_phase_cover/L10995_dyadic_successor_cover/_proof

***

## Exact cover

Write P_j=sum_{i<j}a_i. Iteration of the original affine maps gives

\[
 D=2^A-3^r,\qquad
 C_0=\sum_{j=0}^{r-1}3^{r-1-j}2^{P_j},\qquad x_i=C_i/D.
\]

Every cyclic numerator satisfies
\(2^{a_i}C_{i+1}=3C_i+D\). Since D is coprime to 6,
\(\gcd(D,C_i)\) is invariant. Original integrality is exactly D dividing
C_0. No factor of D may replace it.

The definitions yield \(2^{b_i}u_{i+1}=H_i=3u_i+d_i\).
Ordinary odd spacing gives \(x_i\le2^{k_i+1}h-1\), hence
\(3h<H_i\le6h-2^{1-k_i}<6h\). Since h<=u_i<2h,
only b_i=1,2 are possible. This bounds the effective letters, not the native
a_i. Equality of normalized phases would make distinct odd integers dyadic
multiples. Equality of H-values implies that the odd parts of 3x_i+1 agree,
so two cycle phases have the same successor. Both are impossible.

The H-values below 4h have b=1 and their successors exceed 3h/2;
those at least 4h have b=2 and successors are below 3h/2.
Each group is increasing in H. With t=#\{i:b_i=2\}=A-r,
the successor on normalized ranks is \(\pi=R_t\circ\theta\),
where theta sends the u-rank of a phase to its H-rank.
On each fixed-k subsequence H is increasing. An inversion between
u_p<u_q requires exactly
\(3(u_q-u_p)<2^{-k_p}-2^{-k_q}\), so its separation is below 1/3.
For adjacent normalized ranks the signed equation is

\[
2^{b_{q+1}}u_{\pi(q+1)}-2^{b_q}u_{\pi(q)}
=3(u_{q+1}-u_q)+2^{-k_{q+1}}-2^{-k_q}.
\]

The offset difference remains essential. Since P_j=B_j+k_0-k_j,
the displayed weighted C_0 is the original numerator. Apply the same
identity at every cyclic cut to retain all C_i. This is a diagonal change
of variables in Lx=1; the transformed input is d, not a new unit input.

## Ordinary fixed shift for M<8h

All k are at most two. Compare x/2^k with y/2^l, k>=l.
For k>l put t=k-l and e=x-2^t y, a nonzero odd integer. Then

\[
2^k(H_x-H_y)=3e+1-2^t.
\]

For e<0 the sign is negative. For e>0 and t=1,2 it is nonnegative,
and the only zero (t=2,e=1) would merge native successors.
For k=l strict order is immediate. Thus theta is the identity.
A primitive cycle under R_t has gcd(r,t)=1. From rank zero its effective
letters are the lower mechanical word of slope A/r as stated.

The local comparison fails at t=3: y=3,x=25 have normalized order
3<25/8 but H-order 10>76/8, with distinct native successors 5 and 19.
These two points are not a cycle. They rule out extending this local
order proof to arbitrary scales; they do not refute an all-height theorem.

## Good rational cells

For an arbitrary positive rational profile start at its minimum h.
Put delta=A-r log_2(3)>0 and eta_i=log_2(1+1/(3x_i))>0.
Telescoping gives sum eta_i=delta and

\[
\log_2(x_j/h)=Aj/r-P_j+E_j,\qquad
E_j=\sum_{i<j}\eta_i-j\delta/r.
\]

For any distinct cuts, |E_j-E_l|<delta. If delta<1/r and gcd(r,A)=1,
the residues Aj mod r, spaced by at least 1/r after division by r,
cannot cross each other or an integer cut. Thus the scale is
k_j=floor(jA/r)-P_j and the normalized rank is Aj mod r.
This proves the second sufficient condition without asserting integrality.

## Controls and limit

Positivity of the offset and odd integer spacing are used in the first
construction and its order comparison. The maps 3x-1 and 5x+1 have different
H=mu+c2^{-k} and are not covered by that conclusion. Their complete native
control cycles are reconstructed in the evidence. The good-cell statement
allows proper-denominator profiles and is not an ordinary-cycle exclusion.
