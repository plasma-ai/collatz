---
name: theory/models_computation/pair_trace/L7828_paid_escape_characterization/_proof
desc: "Argument and exact scope for L7828."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7828_paid_escape_characterization/_proof

***

## A finite boundary for the same original sources

Use L7826's full source-specific polytope, with either the LP or FULL
supplier fixed throughout. The global definition keeps original columns
on any cyclic component; noncyclic stock aggregation is a convenience,
not an assumption that all other cycles have been excluded.

Fix \(Y\le N\) and a feasible allocation \(q\). Each source
\(y\le Y\) follows a strictly increasing record chain in a finite
interval. It either reaches cemetery, in which case its future orbit
stays inside \([1,N]\), or has a last interior record \(r_y\le N\)
with \(S(r_y)>N\). Define the conservative pre-exit charge

\[
 C(Y,N;q)=\sum_{\substack{y\le Y\\S(r_y)>N}}
             \frac{h_{r_y}(y)^2q_{y,r_y}}{r_y^2}.       \tag{1}
\]

Birth or inactive-record discount is interpreted as in L7826. This is
finite exact arithmetic, with no bound on the orbit after its crossing
and no time horizon. It is an auxiliary first-hit charge, not the
original trace itself. The known exit-edge carry could sharpen (1),
but is not used here.

For every \(x>N\), a source \(y\le Y\) that first hits \(x\)
must have crossed \(N\). Positive carry and nonincreasing source
discounts bound its contribution to \(f_q(x)\) by its summand in (1).
The original labels \(y>Y\) contribute at most
\(\sum_{y>Y}y^{-2}\le1/Y\). Therefore

\[
 f_q(x)\le C(Y,N;q)+1/Y\qquad(x>N).                  \tag{2}
\]

A finite certificate with zero paid escape is compatible with actual
crossing sources. For example the LP witness at \(Y=32,N=512\) has
\(C=0\), but sources 27 and 31 cross at \(395\to593\).
Their auxiliary discounts vanish; their original propagated weights
have not been set to zero.

## The complete escape optimum

All original sources in \([1,N]\) contribute exactly once at their
last interior record, so

\[
 K_N(q)=C(N,N;q)=\sum_{\substack{r\le N\\S(r)>N}}\frac{W_r}{r^2},
 \qquad E_N=\min_{q\text{ feasible}}K_N(q),
 \qquad t_N=\sum_{y>N}y^{-2},\qquad D_N=E_N+t_N.
\]

The compact rational polytope has a rational minimizer. For any
\(Y\le N\), separation of the same original labels gives

\[
 K_N(q)=C(Y,N;q)+C_{\mathrm{outside}}(Y,N;q),\qquad
 0\le C_{\mathrm{outside}}\le\sum_{y>Y}y^{-2}\le1/Y. \tag{3}
\]

No tail is charged once per endpoint; each original source appears at
most once. Extend an allocation from \(N\) to \(M>N\) with no new
removals. Old payments remain valid because no discounts change, and
new rows with no removal have nonpositive left sides. Old sources have
no larger normalized mass at the new boundary; each new birth
\(N<y\le M\) contributes at most \(y^{-2}\). Hence

\[
 E_M\le E_N+\sum_{N<y\le M}y^{-2},\qquad D_M\le D_N. \tag{4}
\]

The exact original tail is essential. The finite certificates in L7829
give \(E_{2048}>E_{512}\), so \(E_N\) itself is not monotone.
Neither the discounts nor their individual stocks are asserted monotone.

## Equivalence to no divergence

Let CUT mean that arbitrarily large original cutoffs \(Y\) admit a
finite \(N\ge Y\) and a feasible \(q\) with \(C(Y,N;q)\le1/Y\).
By (3), CUT gives \(E_N\le2/Y\); since \(t_N\le1/N\), (4) forces
\(D_N\to0\). Conversely, this zero limit lets one choose, for each
fixed \(Y\), an \(N\ge Y\) with \(E_N\le1/Y\).
A minimizing allocation has \(C(Y,N;q)\le K_N(q)=E_N\), proving CUT.
No assertion \(E_N\le1/N\) is needed.

Every feasible kernel has the common birth floor and paid Bellman
inequality. On a hypothetical divergent fixed positive source \(y\),
all first-hit inputs are noncyclic. L6000 bounds its completion by
\(By\), so at every orbit value \(x\)

\[
 f_q(x)\ge B^{-8}y^{-2},                              \tag{5}
\]

uniformly in the finite feasible allocation. Choose a CUT certificate
with \(2/Y<B^{-8}y^{-2}\), and an actual value \(x>N\) of that
same source. Equations (2) and (5) contradict one another. Thus CUT
implies L529; L7552 then gives tightness of the original inverse-square
trace, leaving positive cycles as a separate obligation.

Conversely, under L529 every finite original cohort has a finite common
maximum. Choose \(N\) above it and use the no-refund allocation.
Then \(C=0\), so CUT holds. This proves all equivalences without an
excursion-rate hypothesis. The finite certificate may depend on \(Y\);
the fixed-source contradiction uses its common birth floor, not a limit
of its individual discounts.

## A paid endpoint envelope

For every finite allocation, (2) with the exact original tail gives
\(f_q(x)\le K_N(q)+t_N\) for \(x>N\). Define

\[
 f_*(x)=\inf_{q\text{ finite paid}}f_q(x),\qquad
 \Phi_*(x)=f_*(x)^{-1/4}.
\]

Since every kernel has birth one, \(f_*(x)\ge x^{-2}>0\).
For each \(q\) and each noncyclic input,
\(f_q(Tx)\ge g(x)^8\inf_p f_p(x)\); infimizing the left side proves
Bellman for \(f_*\). Thus \(\Phi_*\le\sqrt x\) and
\(\sum_y\Phi_*(y)y^{-2}\le\zeta(3/2)\).
Minimizing at \(N\) also gives \(f_*(x)\le D_N\) for all \(x>N\).
The zero limit therefore makes \(\Phi_*\) proper.
This envelope is not asserted to be one linear kernel or a consistent
minimizing discount assignment. Its inequalities follow from actual
source kernels with the same original measure.

## Exact failed stronger closures

The diagonal choice \(N=Y\) is too strong. The actual noncyclic prefix
from 27 to 4616, followed to the ordinary cycle to check noncyclicity,
has clock \(h=5559060566555523/35184372088832\). Every paid kernel has

\[
 f(4616)\ge\frac1{27^2}\left(\frac{27h}{4616}\right)^8
 >\frac2{4096}.
\]

Equation (2) would give the opposite inequality if
\(C(4096,4096;q)\le1/4096\). This refutes that diagonal boundary
for every paid scheme, not just the cap-64 census. It does not refute an
adaptive height: the exact unaged \(C(4096,8192)\) is below \(1/4096\).
At \(Y=256,N=512\), conversely, the paid certificate passes where
the unaged one fails.

Generic positivity cannot prove decay. For \(U(x)=2x+1\), let
\(z_k=2^{k+2}-1\) be the orbit from 3. The corresponding paid
first-hit inequality and birth floor force

\[
 f(z_k)\ge\frac19\left(\frac{3\,2^k}{z_k}\right)^8
 >\frac{729}{65536}>\frac2{180}.
\]

Hence no finite CUT certificate exists for this growing control at any
\(Y\ge180\). Strict loss, positive births, finite feasibility and
acyclic flow all survive on that ray. The missing implication is a
specific arithmetic estimate of the 3x+1 coefficients, not (4) alone.

The other controls keep their ordinary cycles. The minus-map source
boundary is \(16/27\), its \(5,7,10\) cycle has clock \(9/8\),
and its input own slack at \(5\to7\) is
\(1-(15/14)^6<0\). For the five map the source boundary is \(16/75\),
the odd-parent squared coefficient is \(25/4\), the squared diagonal
coefficient is \(3/2\), and the \(1,3,8,4,2\) cycle remains.
No completion bound or divergence conclusion is transferred to that map.
