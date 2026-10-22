---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/two_place_carrier
desc: |
  An explicit changed-carrier model preserves H1, positive integral
  quotient coefficients, binary value -32, ternary value -1/2 and
  exact prefix valuations. Its primitive-height floor shows why the
  two rational evaluations do not recover the literal zero units.
tags: []
sources: []
created: 2026-10-21T05:17:19Z
updated: 2026-10-21T05:17:19Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/two_place_carrier

***

This author-recorded control by Plasma AI tests the supplier sought in
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/controlled_matching|controlled two-place interpolation]].
It is an infinite changed-carrier construction, **not a Collatz orbit**.
The actual literal coefficients \(c_{k_j}=3^j\) remain essential to
the open natural H1 theorem. The construction shows that their two
rational limiting values, exact valuations, positive integer quotient
and strong real convergence do not recover that literal coefficient law.

## Preserve a prescribed depth sequence and both places

Fix \(A=5\), put \(d_j=A+j\), and use the word
\(\prod_{j\geq0}1^{d_j}0\). Its zero positions are

\[
k_j=A+(A+2)j+j(j-1)/2.
\tag{1}
\]

Write \(y=x+1\). Start with \(y_0=2^A=32\), so the first core
is \(u_0=1\). During each prescribed one, use \(y\mapsto3y/2\).
At the \(j\)-th prescribed zero, replace the actual rule
\(y\mapsto(y+1)/2\) by

\[
y\longmapsto(y+\alpha_j)/2,
\tag{2}
\]

with positive integers \(\alpha_j\equiv1\pmod6\) chosen below.
At the start of block \(j\), require \(y=2^{d_j}u_j\) with
positive odd \(u_j\). The zero is then reached at the odd state
\(y=3^{d_j}u_j\).

Set \(\beta_{-1}=0\). Choose \(\beta_j\) to be the least
multiple of six satisfying

\[
3^{d_j}u_j+1+3\beta_j-\beta_{j-1}
 \equiv2^{d_{j+1}+1}\pmod{2^{d_{j+1}+2}},
\qquad 1+3\beta_j-\beta_{j-1}>0.
\tag{3}
\]

Define

\[
\alpha_j=1+3\beta_j-\beta_{j-1},\qquad
u_{j+1}=\frac{3^{d_j}u_j+\alpha_j}{2^{d_{j+1}+1}}.
\tag{4}
\]

These choices always exist. The right side of the congruence for
\(3\beta_j\) is even; division by three modulo the power of two
therefore gives an even residue. Enforcing divisibility by three as
well gives one class of multiples of six with period
\(3\cdot2^{d_{j+1}+2}\). Increasing by that period increases
\(\alpha_j\) by \(9\cdot2^{d_{j+1}+2}\), so the least positive
choice satisfies

\[
0<\alpha_j<9\cdot2^{d_{j+1}+2},\qquad
\alpha_j\equiv1\pmod6.
\tag{5}
\]

It also makes \(u_{j+1}\) a positive odd integer, by (3). Thus all
states are ordinary positive integers, their parities are the
prescribed word, and their exact depths are its run depths. No real
rounding or infinite lookahead enters the construction.

Let

\[
\widetilde F(X)=\sum_{j\geq0}3^j\alpha_jX^{k_j}.
\tag{6}
\]

Its nonzero coefficients have exactly the original valuations:
\(v_2(3^j\alpha_j)=0\), \(v_3(3^j\alpha_j)=j\). Their units
are different. The first coefficient is \(397\), not one.

## Exact binary normalization

Let \(Z(t)\) and \(O_t=t-Z(t)\) count zeros and ones before
time \(t\), and put \(r_t=2^t/3^{O_t}\). Both branches give
the finite identity

\[
32+\widetilde F_{<t}(2/3)=r_ty_t.
\tag{7}
\]

At a one, its right side is unchanged. At a zero it increases by
\(\alpha_jr_t\), exactly the added term in (6). Since \(y_t\)
is an integer, the right side tends to zero in \(\mathbb Q_2\).
Consequently

\[
\widetilde F_{\mathbb Q_2}(2/3)=-32,
\qquad
v_2(32+\widetilde F_{<t}(2/3))=t+v_2(y_t).
\tag{8}
\]

The formal quotient

\[
\widetilde G(X)=\frac{\widetilde F(X)+32}{2-3X}
 =\sum_{k\geq0}g_kX^k
\]

has positive integer coefficients, with

\[
g_k=3^{Z(k+1)-1}y_{k+1},\qquad
v_2(g_k)=v_2(y_{k+1}).
\tag{9}
\]

Before the first zero, the apparent factor \(1/3\) is canceled by
the preceding one step. Afterwards integrality is immediate from
(3)--(4). Equivalently \(2g_k-3g_{k-1}\) is the coefficient
of (6), with initial equation \(2g_0=32\).

The negative rational completions
\(-1-\widetilde F_{<t}(2/3)\) still have power-of-three primitive
denominators and the exact contact in (8) with the positive integer
31. At zeros their real increments have the additional factor
\(\alpha_j\). This is the specific change from the literal
zero-step operation.

## The ternary value and every prefix valuation are preserved

The differences in (4) telescope in the other completion. For every
integer \(N\geq0\),

\[
1+2\sum_{j<N}3^j\alpha_j
 =3^N(1+2\beta_{N-1}).
\tag{10}
\]

For \(N=0\), use \(\beta_{-1}=0\). Since every \(\beta_j\)
is a multiple of six, \(1+2\beta_j\) is a ternary unit.
Equation (10) therefore proves both

\[
\widetilde F_{\mathbb Q_3}(1)=-\frac12,
\qquad
v_3\left(1+2\sum_{j<N}3^j\alpha_j\right)=N.
\tag{11}
\]

There is no assumption that these two rational evaluations are equal.
They occur at different arguments and in different completions.

For any integer pair of degree at most \(D<M\) and contact \(M\)
with this series, the same finite coefficient summation gives

\[
2P(1)+Q(1)=\sum_{j=0}^D Q_j3^{Z(M-j)}
       (1+2\beta_{Z(M-j)-1}).
\tag{12}
\]

In particular its trace is still divisible by \(3^{Z(M-D)}\).
Thus the limiting ternary value and the usual trace-divisibility
floor are both preserved. The **literal finite trace identity** is
not: its prefix units one have become \(1+2\beta_{N-1}\).
Likewise the first-zero residual diagonal in the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/depth_panels|depth-panel construction]]
is now \(\alpha_j\), rather than one. That unit triangular
integer inverse does not transfer to this model.

The scope is also exact under a change of starting tail. If
\[
U_N=\sum_{\ell\geq0}3^\ell\alpha_{N+\ell}
\quad\text{in }\mathbb Q_3,
\]
then (10)--(11) give
\[
U_N=-\frac12-\beta_{N-1}.
\tag{12a}
\]
Thus the value \(-1/2\) is preserved at the initial tail, not at
every shifted tail. In this construction \(\beta_0=132\), and
\(\alpha_j\geq1\) implies \(3\beta_j\geq\beta_{j-1}\).
Hence every subsequent \(\beta_j\) is positive.

This distinction cannot be removed by another positive integer
carrier while retaining the same values on a cofinal family of
tails. For any positive integers \(\alpha_j\), if two such values
at indices \(N<L\) both equal \(-1/2\), the exact tail identity
implies
\[
\sum_{j=N}^{L-1}3^{j-N}(\alpha_j-1)=0.
\]
Every summand is a nonnegative ordinary integer, so
\(\alpha_N=\cdots=\alpha_{L-1}=1\). Cofinal equal-valued tails
therefore force all units after the first such tail to be literal.
This is an elementary rigidity statement, not a height estimate.
The present control does not refute a method using that entire
family of exact tail values on one natural orbit. Repeated matching
at selected tails must use this stronger information explicitly.

## Whole-future H1 and real convergence

The depth sequence is exactly the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/positional_controls|increasing-run control]],
so its entire-future H1 property can also be checked directly.
If \(t_j\) starts the run of length \(d_j\), its score is
\(H_j=3d_j-2t_j\), and
\(H_{j+1}-H_j=1-2d_j<0\). An offset \(h<d_j\) has
score \(H_j-5h\). It is pd exactly when
\(5h\leq2d_j-1\); a zero is defeated by the next run start.
The minimum pd depth in that run is
\(d_j-\lfloor(2d_j-1)/5\rfloor\), which tends to infinity.
This proves H1 for the infinite modified trajectory, not by a finite
score cutoff or by a claim about the actual Collatz map.

The real series has a rapid tail bound. With \(q=2/3\), put

\[
C=72\cdot2^Aq^A,\qquad \lambda=6q^{A+2}<1.
\]

Equations (1) and (5) give

\[
3^j\alpha_jq^{k_j}
 <C\lambda^j q^{j(j-1)/2},\qquad
\sum_{i\geq j}3^i\alpha_iq^{k_i}
 \leq\frac{C\lambda^j q^{j(j-1)/2}}{1-\lambda q^j}.
\tag{13}
\]

The second inequality follows because successive terms of the
majorant have ratios \(\lambda q^i\leq\lambda q^j\).
Thus the coefficients have subexponential size in their position,
and the real tail decays faster than every fixed exponential in
the block index. Its minimum future pd depth is at most the next
run depth \(A+j+1\), so the same is true as a function of that
minimum depth, up to constants. No external real-tail theorem is
used for this control.

The positive integer states also diverge and have summable
reciprocals. From (4),

\[
u_{j+1}>\frac{(3/2)^{d_j}}4u_j
 \geq\frac{243}{128}u_j.
\]

The initial \(y\)-values of successive blocks therefore grow by
at least \(243/64\). Inside a block the \(y\)-values increase
by \(3/2\), so the sum of \(1/x\) over that block is at most
six divided by its initial \(y\)-value. The resulting geometric
sum converges. This remains a statement about (2), not about a
divergent actual Collatz orbit.

## The interpolation norm floor survives both evaluations

For any primitive integer row \((A',B')\) whose contact with the
binary value in (8) guarantees exponent \(E\),

\[
A'+32B'\ne0
\quad\Longrightarrow\quad
2^E\leq|A'+32B'|
 \leq33\max(|A'|,|B'|).
\tag{14}
\]

The exponent \(E\) is the one left after full evaluated content,
not an unreduced formal order. Exact-error companions have their
usual nonvanishing proof, and unit-defect pairs with a positive
ternary floor have (7) of the linked construction. For such rows,
the primitive margin \(2^E/\max(|A'|,|B'|)\) is at most 33.
The unchanged binary coefficient sequence also supplies infinitely
many odd Hankel orders by the existing aperiodicity argument.

Thus no unbounded height margin for these nonzero values can follow
from H1, positive integral normalization, both global rational evaluations,
the exact coefficient valuations, the prefix valuations (11), and
the real-tail bounds alone. All those inputs hold in this explicit
infinite model, and (14) forbids that conclusion. This is stronger
than a model retaining only the first rational value. It is still
strictly weaker than the actual literal-unit hypothesis.

The retained finite replay checks the first sixteen blocks against
the explicit recurrence, through position 215. Its first rows are

| \(j\) | \(d_j\) | \(\beta_j\) | \(\alpha_j\) | \(u_{j+1}\) |
| --- | ---: | ---: | ---: | ---: |
| 0 | 5 | 132 | 397 | 5 |
| 1 | 6 | 450 | 1219 | 19 |
| 2 | 7 | 1488 | 4015 | 89 |
| 3 | 8 | 2802 | 6919 | 577 |

The full recurrence and (13) certify a real value strictly between
92 and 93. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/evidence/_index|exact replay]]
also checks two integer approximation pairs with odd first errors.
At \(D=7,M=14\), the pair \(P=397X^7,Q=X^2\) has trace
795, whereas the literal finite trace would be 3. Its raw value is
81920, its complete evaluated content is 4, and its primitive binary
exponent is 12. The ternary divisibility floor survives while the
finite unit and the primitive norm change. The infinite claims rest
on the arguments above, not on the number of replayed blocks.

**Post-mortem and reopening condition.** Adding the exact ternary
value does not repair an estimate that discards coefficient units.
The adjustable difference \(3\beta_j-\beta_{j-1}\) preserves that
value while allowing binary integer normalization. The cofinal tail
value law is stronger and forces the discarded literal units. The missing input
is exposed at every finite prefix in (10) and at the depth-panel
diagonal: the actual map fixes those units to one. An upper estimate
that uses that equality, together with one natural orbit and its
whole H1 tail, is not refuted here. Neither that estimate nor a
positive-natural H1 exclusion is proved by this control.
