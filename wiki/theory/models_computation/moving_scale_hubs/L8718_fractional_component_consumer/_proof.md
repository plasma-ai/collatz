---
name: theory/models_computation/moving_scale_hubs/L8718_fractional_component_consumer/_proof
title: Complete fractional price and centered comparison
desc: Absolute convergence, complete source transport and Holder comparison give a linear-tail conditional consumer.
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T01:35:00Z
---

# Complete fractional price and centered comparison

Use the [statement's quantities](_index.md), with \(p=5/3\),
\(\mu=21/10\), \(t=10/21\). All sums count distinct original integers.
Every first exit is decidable by exit or repetition below its finite
boundary. A repeated orbit below that boundary contributes zero there.

## Complete source transport

The total surviving original mass is at most \(A-1\), so
\[
 E_A\le Q_A\le\frac{(A-1)^p}{1-t}=\frac{21}{11}(A-1)^p.
\]
Splitting the sources below \(2A\) into the disjoint ranges \([1,A)\)
and \([A,2A)\) at every height gives
\[
 Q_{2A}=\mu(Q_A-E_A)+B_A.                         \tag{1}
\]
This uses absolute convergence, not eventual absorption.

Write \(b(L,N)=(L+N)^p-L^p\). The integral
\[
 b(L,N)=p\int_0^N(L+s)^{p-1}\,ds
\]
shows that \(b\) is superadditive on nonnegative pairs: split the integral
for \(N_1+N_2\) at \(N_1\) and use monotonicity in both pieces.
First-exit components merge or are absorbed as the height increases;
they do not split. Let \(G_j\) be the increase in total \(b\) caused by
merging surviving components, and \(H_j\) the \(b\)-mass of components
absorbed between levels \(j-1\) and \(j\). Then
\[
 D_j=D_{j-1}+G_j-H_j,\qquad G_j,H_j\ge0,
\]
where \(D_j=\sum_f b(L_j(f),N_j(f))\). Consequently
\[
 (1-t)B_A=D_0+\sum_{j\ge1}t^j(G_j-H_j).            \tag{2}
\]
For a finite sum through \(j=J\), subtract \(t^{J+1}D_J\) from the
right. Its limit is zero since \(D_J\le(2A)^p\).

If \(l,n\) old and original new sources survive the last evaluated
birth level \(J\), superadditivity gives the complete remaining bound
\[
 \sum_{j>J}t^jD_j\le
 \frac{t^{J+1}}{1-t}\bigl((l+n)^p-l^p\bigr).       \tag{3}
\]
The analogous remaining \(Q\)-price is at most
\(t^{J+1}s^p/(1-t)\), where \(s\) original sources survive. Arbitrarily
many later mergers and repeated visits cannot increase those source totals.

## Linear complete tails at finite height

For dyadic \(A=2^k\ge2\), set \(J=\lceil2k/3\rceil\).
Then \(t^J\le2^{-J}\le A^{-2/3}\), and
\[
 2^JA<2A^{5/3},\qquad
 0\le Q_A-F_A\le\frac{t^{J+1}}{1-t}A^p
                 \le\frac{10}{11}A.               \tag{4}
\]
At each birth height, \(\sum_f|2N_j(f)-L_j(f)|<3A\). Since
\(\sum x_i^p\le(\sum x_i)^p\) for nonnegative \(x_i\),
\[
 0\le Z_A-\widehat Z_A\le
 \frac{t^J}{1-t}(3A)^p
 \le\frac{21}{11}3^{5/3}A<12A.                    \tag{5}
\]
The last strict comparison is equivalent to \(44^3>243\cdot7^3\).
The final birth level included in \(\widehat Z_A\) is \(j=J-1\),
whose height is exactly \(2^JA\). Similarly, discarding birth levels
\(j\ge J\) costs less than \(7A\). These are bounds on the complete
future, not finite trajectory-time approximations.

## Centering and explicit coefficient costs

Put \(u=2N-L\),
\[
 a=(3/2)^p-1,\qquad b=\frac56(3/2)^{2/3}.
\]
For \(x=3L/2\) and \(h=u/2\), both \(x\) and \(x+h=L+N\)
are nonnegative. Convexity and
\(\lvert x^{2/3}-y^{2/3}\rvert\le\lvert x-y\rvert^{2/3}\),
integrated along the segment between \(x\) and \(x+h\), give
\[
 b(L,N)=aL^p+bL^{2/3}u+R(L,u),\qquad
 0\le R(L,u)\le2^{-5/3}|u|^{5/3}.                 \tag{6}
\]
This includes \(L=0\) and negative \(u\). Let
\[
 X=\sum_{j,f}t^j L_j(f)^p=\mu(Q_A-E_A),\qquad
 C=\sum_{j,f}t^j L_j(f)^{2/3}u_j(f).
\]
All sums converge absolutely by the original-mass bounds. Weighted Holder
gives \(|C|\le X^{2/5}Z_A^{3/5}\). Exact comparisons yield
\[
 a<\frac{31}{32},\qquad b<\frac98,\qquad 2^{-5/3}<\frac13.
\]
They follow respectively from
\(63^3>243\cdot32^2\), \((27/20)^3>9/4\), and \(32>27\).
Weighted arithmetic-geometric mean gives
\[
 \frac98 X^{2/5}Z^{3/5}\le\frac{X}{64}+7Z,
\]
because \((5/128)^2(35/3)^3>(9/8)^5\), with weights \(2/5,3/5\).
Summing (6) therefore proves
\[
 B_A\le\frac{63}{64}\mu(Q_A-E_A)+\frac{22}{3}Z_A. \tag{7}
\]
Positive covariance is paid explicitly; no favorable sign is assumed.

## Conditional whole-target consumer

Suppose the two displayed uniform hypotheses of the statement hold.
Equations (4) and (5) imply
\[
 Q_A\le2E_A+(K_Q+10/11)A,\qquad Z_A\le(K_Z+12)A.
\]
Equation (7) gives \(B_A\le\mu E_A+KA\), where one valid constant is
\[
 K=\frac{63}{64}\mu(K_Q+10/11)+\frac{22}{3}(K_Z+12).
\]
Hence (1) gives \(Q_{2A}\le\mu Q_A+KA\). Since \(\mu>2\), dyadic
iteration sums a convergent geometric series with ratio \(2/\mu\), so
\[
 Q_A=O(A^{\log_2\mu}),\qquad
 \Phi(A)\le E_A^{1/p}\le Q_A^{1/p}
          =O(A^{(3/5)\log_2(21/10)}).
\]
The exponent is strictly below \(21/32\), as
\(21^{32}<2^{35}10^{32}\). For the plus map,
[[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_index|the boxed first-exit consumer]]
therefore excludes an unbounded orbit of one positive integer. The uniform
hypotheses remain
[[theory/models_computation/moving_scale_hubs/L8719_fractional_uniform_suppliers/_index|open]];
this proves the implication, not its antecedent or boundedness itself.

The identities and complete tails also apply to both control maps. The final
step consumes the plus map's boxed predecessor theorem. No analogous floor
or separating uniform estimate for a control is supplied by this proof.
