---
name: theory/models_computation/pair_trace/L7839_negative_complementary_birth/_proof
desc: "Complete argument and precise limits for L7839."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7839_negative_complementary_birth/_proof

***

## Local certificates, without an interval optimization

Set

\[
 z_j=3^j2^{16-j}-1\quad(1\le j\le15),\qquad
 v=z_2=147455,\qquad r=256v=37748480,
 \qquad w=z_{15}=28697813.
\]

These are one actual odd run from \(65535\), with
\(Tz_j=z_{j+1}\). Each \(z_j\) is active and below \(N=r\).
The source \(r\) reaches \(v\) by eight halvings. Direct integer
iteration from 65535 and from \(r\) reaches the ordinary cycle, so
all these endpoints, their inverse donors and the required active
component are noncyclic. This verifies the hypotheses on this component
without claiming convergence of all integers below \(N\).

Let \(R_z^0,H_z^0\) be the complete **unaged** cap-64 sibling and
nonrecord odd-input supplier totals, including their exact dyadic tails.
Every feasible source discount lies in \([0,1]\), so these upper-bound
the corresponding endogenous suppliers. The odd immediate parent
contributes \((9/4)(1+U_{z_{j-1}})\). Starting with
\(L_{65535}=0\), define the exact rational lower bound

\[
L_{z_j}=\max\left(0,
 a_{z_j}\frac94(1+L_{z_{j-1}})-R_{z_j}^0-(1-a_{z_j})H_{z_j}^0\right).
                                                                    \tag{1}
\]

The payment row forces \(U_{z_j}\ge L_{z_j}\) for every feasible
allocation. The complete local inverse censuses give positive values
for \(j=2,\ldots,15\); selected strict lower bounds are

| j | 2 | 3 | 4 | 8 | 12 | 15 |
| --- | --- | --- | --- | --- | --- | --- |
| lower bound for stock | 0.58 | 2.01 | 5.23 | 148 | 3812 | 43432 |

For \(j=4,\ldots,15\), the sibling total is exactly
\(R_{z_j}^0=4849027/3145728\). All input totals are included in
(1); the largest local input census has 81273 terms. The zero lower
bound at \(j=1\) is only an inconclusive sufficient test, not a
claim that its actual stock is zero.

At \(r\), the birth of its actual odd immediate parent alone supplies
an incoming amount at least \(9/4\). Exact totals are

\[
R_r^0=\frac{453189694569031}{211106232532992},\qquad H_r^0=\frac34,
\quad a_r\frac94-R_r^0-(1-a_r)H_r^0>\frac{103}{1000}.           \tag{2}
\]

Thus \(U_r>0\) in every feasible allocation, independently of
any larger interval solve. The local recurrences (1)-(2), with fixed
endpoints and cap \(64z\), are the computational certificate.

## A strictly positive price

The final odd record exits \(N\) immediately:

\[
w\to43046720\to21523360\to u=10761680=(3w+1)/8.
\]

The first future active point is \(u\), with affine clock \(3/8\)
and carry \(1/8\). The L7829 resource bound therefore gives

\[
e_w\ge\frac1{w^2}-\frac{(3/8)^2}{u^2}
     =\frac1{w^2}-\frac9{(3w+1)^2}>0.                          \tag{3}
\]

The positive stock at \(w\) makes \(p_w=e_w\). Each preceding
odd record \(z_j\), \(2\le j<15\), has positive stock and its
next own record is reached in one step, with no intermediate debit.
Hence
\(p_{z_j}=(9/4)a_{z_{j+1}}p_{z_{j+1}}\), proving \(p_v>0\).
Propagating the explicit lower bound in (3) gives a positive rational
lower bound for \(p_v\) larger than \(1.06\cdot10^{-18}\).

## Negative original birth

Complementarity and (2) imply \(d_r=0\). In L7838's dyadic tails,
\(r=2^8v\) contributes at \(v\) and at the odd input
\(v\to z_3=221183\). These are exactly its tail terms: the other
possible active half \(2v\) would require \(k=7\) but is
\(1\pmod3\), and smaller powers do not divide the odd \(v\).
The odd-input base must be odd, so it is also exactly \(v\).
Therefore

\[
\Delta_r=4^{-8}\left[p_v+\frac94(1-a_{z_3})p_{z_3}\right]>0,
\qquad B_r=d_r-\Delta_r<0.                                    \tag{4}
\]

The propagated rational bound certifies \(B_r<-1.6\cdot10^{-23}\).
No decimal sign decision is used. Thus nonnegativity of individual
original birth coefficients fails even for the canonical complementary
optimum with the fixed original inverse-square measure. It does not
rule out a different grouping of signed births or a nonlocal potential.

## Verification

Author-recorded, conditional on the explicit L7829 scope. The shared
checker recomputes every local rational supplier total, the stock lower
recurrence, (2), the selected orbits' convergence, the strict terminal
price and (4). No larger interval LP is constructed. A separate retained
sparse-selector witness already defeats birth positivity without
complementarity, but (4) supplies the stronger conclusion.
