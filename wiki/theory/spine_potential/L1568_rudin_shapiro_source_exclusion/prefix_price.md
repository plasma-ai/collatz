---
name: theory/spine_potential/L1568_rudin_shapiro_source_exclusion/prefix_price
desc: A finite-defect extension retains its joint denominator, while a literal arbitrary-prefix encoding spends more than its binary contact gains.
tags: []
sources: []
created: 2026-10-29T08:40:46Z
updated: 2026-10-29T08:40:46Z
---

# theory/spine_potential/L1568_rudin_shapiro_source_exclusion/prefix_price

This author derivation uses
[[theory/spine_potential/L1568_rudin_shapiro_source_exclusion/_index|L1568's explicit three-row determinant]].
It extends the finite-source estimate without asserting that arbitrary
integer orbits acquire its hypotheses.

Let \(s_0,\ldots,s_{N-1}\) be signs, and suppose the integer chain uses
digits \((1+\sigma s_j)/2\). Write

\[
E(X)=\sum_{j<N}(s_j-r_j)X^j,\qquad L=\deg E,
\]

with \(L=-1\) if \(E=0\). For every power of two \(t\) with \(N\geq11t\),
the same determinant construction proves

\[
q^{11t}\leq2240(|y_0|+1)
 p^{\max(L,t-1)+8t+1}.                         \tag{11}
\]

Indeed, the source row at \(W=\beta^t\) is now

\[
h=(p(2y_0+1),\sigma(p-q),0)A_n(\beta)
   +(\sigma(p-q)E(\beta),0,0).
\]

Its last two coordinates are not both zero, since the lower block of
\(A_n\) is invertible. Thus some retained pair still gives a nonzero
determinant. Its first coordinate has denominator dividing \(p^{\max(L,0)}\);
the other two have denominators dividing \(p^{t-1}\). The joint row
denominator is therefore \(p^{\max(L,t-1)}\), not the product of those
two powers. Retaining any two polynomial rows adds at most \(8t\).
The error series agrees with the complete integer-source identity
through order \(N\), so Cramer's divisibility remains \(q^{11t}\).

Because \(|s_j-r_j|\leq2\) and \(0<\beta<1\),

\[
|(p-q)E(\beta)|\leq2p,\qquad
\|h\|_1\leq2p(|y_0|+2)\leq4p(|y_0|+1).
\]

The product of the other row norms is at most 560, proving (11).
The proof permits dense errors before \(L\), and both sign codings.
It depends on the last error location, not merely the number of errors.

For a fixed \(L\), the original strict inequality \(q^{11}>p^9\)
again excludes an infinite chain. If \(L\) grows, (11) only gives an
exclusion when its full surplus tends to infinity:

\[
11t\log q-(\max(L,t-1)+8t+1)\log p\longrightarrow+\infty
\]

along cuts of the same original source. A literal encoding of every
prefix imposes no such restriction: at \(N=11t\) it may have
\(L=N-1\), in which case the denominator bill is \(p^{19t}\), while
the divisibility is only \(q^{11t}\). Since \(p>q\), this accounting
has strictly negative surplus. This is a failure of the proposed
universal prefix compiler, not a counterexample to integer exclusion.
The [source-selected positive-prefix repair](source_selected.md) reduces
this particular full-prefix bill to $p^{17t}$; it still exceeds
$q^{11t}$ and leaves the same acquisition step unpaid.

One possible repair is to construct source-dependent approximation
rows for many coupled subsequences. It has a separate, precisely scoped
price test. For an order-\(w\) row-reduced approximation basis of rank
\(d\), with a constant coordinate making the contact map onto, its row
degrees sum to \(w\). Guaranteeing an affordable omitted row for
*every* rational source direction by charging every retained pair
(or, at rank \(d\), every retained \(d-1\) rows) therefore costs at
least \(w(1-1/d)\), before transport. The raw degree accounting cannot
gain if

\[
q^d\leq p^{d-1}.
\]

The first failed ranks are 3, 19, 9 and 118 at \(3/2\), \(9/8\),
\(243/128\) and \(2187/2048\), respectively. This observation gives no
general obstruction: common powers of \(X\) in cofactors, exact
cancellation, a favorable source-selected omission, or a different
transport system can change the price. In particular, the common
factor removed in L1568 already improves its original order-twelve
bound.

The remaining construction is a source-dependent useful omission,
with its actual contact, all coefficient heights, common factors,
transport denominators and nonzero original-source evaluation paid
jointly. Neither finite kernel rank nor an arbitrary finite prefix
supplies it. The finite-defect and dimension checks in the evidence
exercise these claims at their stated scopes; they provide no
dichotomy for general words.
