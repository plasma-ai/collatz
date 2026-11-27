---
name: theory/g0_cycles/L2953_local_minor_obstructions/_proof
desc: Literal counterexamples and a ring obstruction identify the exact limits of the tested repairs.
tags: []
sources: []
created: 2026-10-27T13:24:38Z
updated: 2026-10-27T13:24:38Z
---

# theory/g0_cycles/L2953_local_minor_obstructions/_proof


Write \(N(z)=|z|_\infty|z|_2|z|_3\), so for a reduced fraction
\(u/v\), \(N(u/v)=\operatorname{core}_6(u)/\operatorname{core}_6(v)\).
The statements below constrain particular extensions of the
[[research/g0_cycles/cyclic_lag_minors/_index|cyclic-lag-minor argument]].
They do not refute exclusion by every possible selected minor.

## Multiple switches can improve a pair gap

For rows \(r,s\) with the same length-\(\lambda\) block \(\beta\), put
\(2^{E_\beta}x_{i+\lambda}=3^\lambda x_i+C_\beta\) on these two rows.
Column subtraction gives

\[
\Theta=\det[1,x_i,x_{i+\lambda}]_{r,s,t}
=2^{-E_\beta}(x_s-x_r)R_\beta(t),
\quad R_\beta(t)=2^{E_\beta}x_{t+\lambda}-3^\lambda x_t-C_\beta.
\]

If the third block changes exactly one letter at position \(k\), from
\(b\) to \(a\), and the common preceding weight is \(E_p\), propagating
that one changed affine row gives

\[
R_\beta(t)=2^{E_p+a}3^{\lambda-k-1}(2^{b-a}-1)x_{t+k+1}.
\]

This identity does not extend as a one-label factorization to several changed
letters. For the literal word

\[
(2,2,2,1,1,3,2,1,2,3,3,1,1,2,1,1,2,1,2,1,1)
\]

the affine cycle equation gives \(D=23899385165\),
\(S=474748871629\), and 21 distinct positive labels with minimum
\(30271512187/D>1\). At lag two, rows \((2,6,9)\) have blocks
\((2,1),(2,1),(3,3)\). Direct evaluation gives

\[
R=-1599607141812/D,\quad N(R)=14811177239/D<1,
\quad N(x_6-x_2)=5166488149/D,
\]

and

\[
N(\Theta)=76521771678032040611/D^2<N(x_6-x_2).
\]

Thus the proposed residual floor is false, even above one on a positive
primitive rational cycle. The native ordinary integer floor remains intact.

## A coefficient and rotation signature does not force extra digits

For \(\beta_j=1^j2\,1^{\lambda-1-j}\), the translation is

\[
C_j=3^\lambda-2^{\lambda+1}+2^{j+1}3^{\lambda-1-j}.
\]

For three equal-weight blocks, row subtraction gives
\(\Theta=2^{-E}\sum c_ix_i\), with
\(c=(C_s-C_t,C_t-C_r,C_r-C_s)\). Since \(\sum c_i=0\), the elementary
bound on a common numerator vector \(n\) is

\[
v_3\left(\sum c_in_i\right)\ge
T_3:=\max_k\min_{j\ne k}\left(v_3(c_j)+v_3(n_j-n_k)\right).
\]

In the retained 306-state control, compare the following lag-five triangles.
The three positions of the exponent two are \((1,0,4)\) in both cases,
the common preceding length is three, and \(c=(130,-76,-54)\), \(E=6\).

| Rows | Elementary bound \(T_3\) | Actual \(v_3(\Theta)\) |
| --- | --- | --- |
| (256,262,266) | 6 | 9 |
| (261,262,266) | 3 | 3 |

The second triangle, of norm \(1.4781863119\ldots\), disproves the assertion
that the stated coefficient/rotation/shared-past signature forces one extra
digit above its anchored pair bound. The pair bounds themselves are not the
same: the first has deeper pair information. No claim of identical full
pair-valuation data or all-scale local data is made.

## Arbitrarily large ordinary local minima with the same contexts

Use the two finite windows and coefficients of
[[theory/g0_cycles/L2952_two_sided_context_certificates/_index|L2952]].
For a positive-exponent word of length \(t\), total weight \(A\), and
translation \(C\), choose

\[
u=(2^A-C)(3^t)^{-1}\pmod {2^{A+1}},\qquad 0<u\le2^{A+1}.
\]

Every \(u+s2^{A+1}\), \(s\ge0\), realizes exactly that exponent word
and has an odd final label. For a prefix of length \(j\) and weight \(E_j\),
the translation decomposes as
\(C=3^{t-j}C_{\rm prefix}+2^{E_j}C_{\rm suffix}\).
Reduction of the final congruence modulo \(2^{E_j}\) makes the prefix
label an integer. For \(j<t\), the nonempty suffix has odd translation,
and reduction modulo \(2^{E_j+1}\) then forces the prefix label odd.
The final label is odd by the original congruence. Thus each numerator has
exactly the prescribed valuation, not merely a lower bound. Forward
positivity is immediate for a positive starting label.

For the 98-step window \([-10,88]\), the least positive lift starts at

\[
u=1034082424522672808057157133698774292442283,
\]

and has designated minimum

\[
m=3639550989010292687592927908168966960575.
\]

Its coefficient combination has norm
\(952626220279354616284678663808549159\). The starting modulus is
\(2787593149816327892691964784081045188247552\); one such increment
raises the designated minimum by
\(9811197990387937172387112887811758358528\).

For the 25-step window \([-9,16]\), the least positive lift starts at
\(u=761649349377\), has designated minimum \(m=1787131327\), and its
combination has norm \(61471\). The starting modulus is \(4398046511104\),
and each increment raises the minimum by \(10319560704\).

For both windows the evidence checks every label of the first lift and every
exact exponent. It also computes the affine slope of every label relative
to the designated minimum and checks it is at least one. If a label is
\(\alpha_jm+\beta_j\), its difference from the minimum at the first lift
is nonnegative, and increasing \(m\) adds
\((\alpha_j-1)\Delta m\ge0\). Thus the full families preserve their
local minimum and make it arbitrarily large. These are ordinary open paths;
their first and last labels differ. They do not challenge a theorem that
uses full cyclic closure.

## Complete seed cancellation has an exact ring obstruction

A finite forward or backward multiplier-three affine path has
\(x_i=\alpha_i m+\beta_i\) with
\(\alpha_i,\beta_i\in\mathbb Z[1/6]\). If integer coefficients satisfy
\(\sum a_i\alpha_i=0\), then

\[
L=\sum a_ix_i=\sum a_i\beta_i\in\mathbb Z[1/6].
\]

A nonzero such value has \(N(L)\ge1\), even if the seed is rational.
The same conclusion holds for a polynomial expression over this ring when
all positive powers of the seed cancel. Cancelling only selected higher
powers is not covered by this statement.

The five-row repair using cofactors of \([1,P,C,\alpha]\), on all five-sets
of the twelve smallest control labels and four declared pairs
\((h,\ell)=(3,8),(9,9),(17,9),(3,16)\), gives 3,168 tests: two deficient
ranks, 378 zeros, and 2,788 nonzero constants. All nonzero norms are at least
one; \(-82944\) attains one. This finite check tests the algebra, while the
ring argument proves the general obstruction. Backward multiplier-five paths
can have denominators divisible by five, so this particular
\(\mathbb Z[1/6]\) argument is not silently transferred to them.

**Standing.** These are author-recorded counterexamples to the indicated
local extensions and an elementary obstruction to complete seed cancellation.
The uniform closed-source selection and height statement remains unknown.
