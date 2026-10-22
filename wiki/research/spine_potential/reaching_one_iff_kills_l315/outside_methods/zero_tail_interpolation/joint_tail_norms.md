---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/joint_tail_norms
desc: |
  Signed linear combinations of restarted zero series lose their common
  ternary factor in the evaluated pair. A third trace coordinate retains
  an independent value, but a canonical three-row determinant factors
  into a trace and an existing pair minor. Neither supplies an H1 norm.
tags: []
sources: []
created: 2026-10-21T06:41:32Z
updated: 2026-10-21T06:41:32Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/joint_tail_norms

***

The target is the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/_index|positive-natural H1 exclusion]].
These author-recorded arguments by Plasma AI test two ways to combine
the literal ternary relations at several tails. The first permits signed
polynomial coefficients before transport, rather than transporting one
pair. The second retains a third evaluation coordinate rather than
matching two scalar values. Neither gives a contradictory upper bound
for a nonzero integer. No external approximation theorem is used.

## Combine tails before clearing denominators

Let \(n\geq1\), \(x_t=T^t(n)\), \(a=n+1\),
\(a_t=x_t+1\), \(q=2/3\), and let \(Z_t,O_t\) count prefix
zeros and ones. For the literal zero series write
\[
F=H_t+3^{Z_t}X^tF_t,\qquad H_t=F_{<t}.
\tag{1}
\]
Here \(F_t\) restarts the zero count at time \(t\). The finite
identities, including their literal units, are
\[
2H_t(1)+1=3^{Z_t},\qquad
a+H_t(q)=3^{Z_t}q^ta_t.
\tag{2}
\]

Choose finitely many times \(t_i\leq T\), with \(T\) their maximum,
and arbitrary integer polynomials \(P,Q_i\) of degrees at most \(d\).
Their coefficients may have either sign. Suppose
\[
\mathcal L=\sum_iQ_iF_{t_i}-P\in X^m\mathbb Z[\![X]\!].
\tag{3}
\]
This includes simultaneous local approximations followed by signed
polynomial combinations. Put
\[
\begin{aligned}
Q_*&=\sum_i3^{Z_T-Z_{t_i}}X^{T-t_i}Q_i,\\
P_*&=3^{Z_T}X^TP+
       \sum_i3^{Z_T-Z_{t_i}}X^{T-t_i}Q_iH_{t_i}.
\end{aligned}
\tag{4}
\]
These are integer polynomials of degree at most \(D=T+d\), and
\[
Q_*F-P_*=3^{Z_T}X^T\mathcal L
       \in X^{T+m}\mathbb Z[\![X]\!].
\tag{5}
\]
Thus the several formal series reduce to one series without a
function-field independence assumption. Their distinct finite prefixes
remain in \(P_*\); they have not been discarded.

The full evaluation content can be computed before estimating size.
Define integers
\[
B_i=3^dQ_i(q),\qquad
E=3^dP(q)+\sum_i a_{t_i}B_i,\qquad
H=\sum_i3^{O_{t_i}}2^{T-t_i}B_i,
\]
\[
\Theta=2P(1)+\sum_iQ_i(1).
\tag{6}
\]
Writing \(A_*=3^DP_*(q)\), \(B_*=3^DQ_*(q)\), direct substitution
in (4), using (2), gives
\[
\boxed{\quad
(A_*,B_*)=3^{Z_T}(2^TE-aH,H),\qquad
\tau_*:=2P_*(1)+Q_*(1)=3^{Z_T}\Theta.
\quad}
\tag{7}
\]
For example, the summand in \(B_*\) is
\(3^{Z_T-Z_{t_i}}3^Tq^{T-t_i}B_i
 =3^{Z_T}3^{O_{t_i}}2^{T-t_i}B_i\).
The target-value identity follows from
\(a+H_{t_i}(q)=3^{Z_{t_i}}q^{t_i}a_{t_i}\).
For the trace use \(2H_{t_i}(1)+1=3^{Z_{t_i}}\).

If \((A_*,B_*)\ne(0,0)\), its complete common content is exactly
\[
g_*=3^{Z_T}g_0,\qquad g_0=\gcd(2^TE,H)>0.
\tag{8}
\]
The primitive target value and the trace after the same division are
\[
\frac{A_*+aB_*}{g_*}=\frac{2^TE}{g_0},\qquad
\frac{\tau_*}{g_*}=\frac{\Theta}{g_0}.
\tag{9}
\]
The second quantity need not be an integer. Complete contact gives
\(2^m\mid E\), by evaluating (3) at the natural binary values
\(F_{t_i}(q)=-a_{t_i}\). The available binary factor in the first
quantity is consequently
\(2^{\max(0,T+m-v_2(g_0))}\). Its nonvanishing still requires
\(E\ne0\). No additional factor is earned by counting the tails.

In particular, the entire visible ternary factor \(3^{Z_T}\)
belongs to common evaluated content, even when the combination was
signed before transport. The defect after this factor alone is removed
is \(2^TE-\Theta\), not the sum of unchanged local unit defects.
This extends the single-tail
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/controlled_matching|transport calculation]]
to (3). It does not bound \(E,H\), their gcd, or the cost of choosing
polynomial coefficients that cancel them.

The zero case must also be allowed. For seed 25 and its time-two tail,
\(F=X+3X^2F_2\). Taking \(P=X\), \(Q_0=1\),
\(Q_2=-3X^2\) makes (3) identically zero and gives \(E=H=\Theta=0\).
A nontrivial coefficient list therefore does not establish a nonzero
auxiliary. The retained controls also include three nonzero signed
combinations, reconstructed from actual natural prefixes.

**Post-mortem.** Combining many literal tails does not preserve their
displayed prefix factors as independent divisors. Equation (8) accounts
for their full common factor before the real comparison. A controlled
signed combination could still improve the remaining quantities in (9);
no such bound is proved or ruled out. A replacement can retain the
ternary trace as its own coordinate instead of counting the transported
factor again.

## Keep a third coordinate

For a degree-at-most-\(D\) pair \((P,Q)\), retain the integer row
\[
v_D(P,Q)=\bigl(3^DP(q),3^DQ(q),2P(1)+Q(1)\bigr).
\tag{10}
\]
Three such rows of contact \(M\) have determinant divisible by
\(2^M\) at a compatible natural seed: add \(a\) times the second
column to the first. If all three traces are divisible by \(3^b\),
their determinant is also divisible by \(3^b\). Row contents must
then be removed with their exact valuations. This is a valid mixed
determinant, but nonvanishing and a small real norm remain necessary.

The canonical pair family gives an exact test of that proposed norm.
At an odd Hankel order \(r\geq1\), the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/companion_pairs|normal and companion construction]]
provides integer pairs \(N_0=(P_0,Q_0)\), \(N_1=(P_1,Q_1)\),
an odd clearing denominator \(h>0\), and
\[
P_0Q_1-P_1Q_0=h^2X^M,\qquad M=2r-1.
\tag{11}
\]
Their numerator degrees are at most \(r-1\), denominator degrees at
most \(r\), and both contacts are at least \(M\).

Let \(\alpha=[X^r]Q_0\), \(\beta=[X^r]Q_1\). They cannot both
vanish, since that would make the left side of (11) have degree less
than \(M\). Form \(C=(P_c,Q_c)\) by dividing
\(\beta N_0-\alpha N_1\) by the positive gcd \(g_c\) of all
its polynomial coefficients. Both degrees of \(C\) are at most
\(r-1\). Choose \(N=N_0\) if \(\alpha\ne0\), and otherwise
\(N=N_1\). Then
\[
P_cQ_N-P_NQ_c=\kappa X^M,\qquad
\kappa=\begin{cases}
\alpha h^2/g_c,&\alpha\ne0,\\
\beta h^2/g_c,&\alpha=0.
\end{cases}
\tag{12}
\]
The nonzero \(\kappa\) is an integer, since the left side is an
integer polynomial. These statements use polynomial coefficient
content; the evaluated row contents below are separate.

Use the three pairs \(C,XC,N\), all at evaluation degree \(r\),
and put \(\tau_c=2P_c(1)+Q_c(1)\). Their exact determinant is
\[
\boxed{\quad
\Delta_3:=\det\bigl(v_r(C),v_r(XC),v_r(N)\bigr)
       =-2^M\kappa\tau_c.
\quad}
\tag{13}
\]
To prove this, set \((A_c,B_c)=3^{r-1}(P_c(q),Q_c(q))\).
The first two rows are \((3A_c,3B_c,\tau_c)\) and
\((2A_c,2B_c,\tau_c)\). Their cross product is
\((B_c\tau_c,-A_c\tau_c,0)\). Pairing with the last row and
using (12) gives (13), since \(3^{2r-1}q^M=2^M\).

Thus this determinant is nonzero exactly when \(\tau_c\ne0\).
Its apparent simultaneous gain factors into the trace and the old
pair minor. If \(g_1,g_2,g_3\) are the full gcds of the three
rows in (10), then the primitive-row determinant is
\[
\Delta_3^{\rm prim}=-\frac{2^M\kappa\tau_c}{g_1g_2g_3}.
\tag{14}
\]
When \(\tau_c\ne0\), its binary and ternary valuations are those of the
numerator minus the sums of the corresponding row-content valuations. There is no
additional unspent factor in this identity. Removing all its powers
of two and three leaves the absolute integer
\[
U_3=\frac{|\Delta_3^{\rm prim}|}
 {2^{v_2(\Delta_3^{\rm prim})}3^{v_3(\Delta_3^{\rm prim})}}\geq1.
\tag{15}
\]

Exact controls from the existing pair assets illustrate the deficit:

| Input | \(r\) | Primitive determinant \(v_2\) | Primitive determinant \(v_3\) | \(U_3\) |
| --- | ---: | ---: | ---: | ---: |
| Natural seed 72 | 3 | 5 | 2 | 1 |
| Natural seed 19 | 6 | 11 | 2 | 5 |
| Literal H1 ramp | 22 | 43 | 1 | 5 |
| Literal H1 ramp | 66 | 138 | 5 | 99 bits |
| Literal H1 free valley | 65 | 129 | 25 | 1272 bits |

The word controls have no asserted natural realization. The exact
factorization, not a finite table, is the conclusion about this
construction. A unimodular change of the displayed integer rows
preserves their raw determinant; subsequent primitive reduction or
enlargement of their lattice must account for new content separately.
No lower bound for every other three-coordinate construction is claimed.

**Post-mortem.** The third coordinate is legitimate, but this canonical
construction multiplies an existing minor by a trace. It has supplied
neither an H1-forced small factor nor a universal nonzero trace.
The trace does not become an independent norm saving by being made a
column. A different, controlled preimage construction could escape
(13); it would owe its own nonvanishing, content, and signed bound.
The changed
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/inverse_norms|unit-triangular inverse test]]
instead examines a real contraction mechanism for the existing integer
depth panels. Neither calculation proves the whole-H1 link.

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/evidence/_index|exact evidence]]
checks (4)--(9) on four signed controls, including the zero relation,
and (11)--(15) on all nine retained companion inputs. The infinite
scope of the identities is justified by the arguments above.
