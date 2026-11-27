---
name: theory/spine_potential/L1568_rudin_shapiro_source_exclusion/source_selected
desc: Integer-source separation selects the cheapest fixed minor and improves the structured threshold to q^11 greater than p^7.
tags: []
sources: []
created: 2026-10-29T09:12:00Z
updated: 2026-10-29T09:12:00Z
---

# theory/spine_potential/L1568_rudin_shapiro_source_exclusion/source_selected

This author refinement of
[[theory/spine_potential/L1568_rudin_shapiro_source_exclusion/_proof|the three-row proof]]
uses the original source to select the pair \(P_0,P_1\). It does not
assert linear independence for every coefficient direction at the
improved threshold.

Put \(\beta=q/p\) and \(W=\beta^t\), with \(t=2^n\). For any integer
source chain in L1568, if \(N\geq11t\), \(t\geq4\), and

\[
\beta^t<\frac{p-q}{6p}\beta^3,                 \tag{12}
\]

then

\[
q^{11t}\leq320(|y_0|+1)p^{7t}.               \tag{13}
\]

Consequently no such infinite integer chain exists when
\(q^{11}>p^7\). This does not reach \(p/q=3/2\), where
\(2^{11}<3^7\).

## Exact selection from the source

Write \(h=(h_0,h_1,h_2)=(p(2y_0+1),\sigma(p-q),0)A_n(\beta)\).
The transport degree bound and the formal identity give

\[
h_0=p(2y_0+1),\qquad
h_1+h_2=\sigma(p-q)\sum_{j<t}r_j\beta^j,\qquad
|h_1|+|h_2|\leq p.                          \tag{14}
\]

For the middle identity, substitute \(F(X^t)=(1,1,1)^T+O(X^t)\) into
the formal matrix equation, before evaluating: each transport entry
has degree at most \(t-1\). The second coordinate of \(F(X)\) is \(R(X)\).

For \(t\geq4\), the truncated sign sum contains \(r_0=1\) and \(r_3=-1\).
The smaller of its positive and negative absolute masses is at least
\(\beta^3\). Set \(\delta=2(p-q)\beta^3>0\). Then

\[
|h_1+h_2|\leq p-\delta,\qquad |h_0|\geq p.   \tag{15}
\]

The latter inequality uses \(y_0\in\mathbb Z\), not an arbitrary
2-adic or rational source.

The exact cross product \(C=P_0\times P_1\) is

\[
\begin{aligned}
C_0={}&-2+2W^2+2W^4+2W^6,\\
C_1={}&-2-2W+4W^3+2W^4-2W^5+8W^6,\\
C_2={}&-2+2W-4W^3+2W^4+2W^5+8W^6.
\end{aligned}
\tag{16}
\]

Thus
\(|C_0+2|\leq6W^2\) and \(|C_i+2|\leq18W\) for \(i=1,2\).
Since (12) gives \(W<\delta/(12p)<1/2\),

\[
\begin{aligned}
|\det(h,P_0(W),P_1(W))|
&\geq 2|h_0+h_1+h_2|-6W^2|h_0|-18Wp\\
&\geq 2\delta-p(6W^2+18W)>0.                 \tag{17}
\end{aligned}
\]

In the second line use \(2-6W^2>0\) and \(|h_0|\geq p\).
This proves nonvanishing of the particular cheap minor for every
integer source and both signs, beyond an explicit source-independent
cutoff.

The two retained degrees are three and three. The complete denominator
is \(p^{7t-1}\); the two row norms multiply to \(8\cdot20=160\).
The original-source norm is at most \(2p(|y_0|+1)\), and Cramer's
divisibility is still \(q^{11t}\). These facts prove (13). All powers
\(t\) large enough satisfy (12), so the infinite conclusion follows.

## Positive forcing and fixed suffixes

There is a useful qualitative form of the selection. For any fixed
rational row \(a=(a_0,a_1,a_2)\), write \(h=aA_n(\beta)\). In the real
absolute value \(h_2\) tends to zero: the final matrix factor supplies
\(\beta^{t/2}\) in its last column, and the preceding row norm is bounded.
Also \(h_1+h_2\) tends to \(a_1R_{\mathbb R}(\beta)+a_2S_{\mathbb R}(\beta)\).
Hence

\[
\det(h,P_0(W),P_1(W))
\longrightarrow -2\bigl(a_0+a_1R_{\mathbb R}(\beta)
                            +a_2S_{\mathbb R}(\beta)\bigr).       \tag{18}
\]

If this real expression is nonzero, the fixed minor is nonzero at all
sufficiently large scales. If the corresponding expression in
\(\mathbb Q_2\) were zero, the same denominator and valuation argument
would force \(q^{11t}\leq C_a p^{7t}\), with fixed \(C_a\), after
clearing the fixed rational denominators of \(a\).
Therefore, when \(q^{11}>p^7\), a rational coefficient relation
holding in \(\mathbb Q_2\) must also hold in the real specialization.
This is an implication proved by integer determinants; the two
specialized values are never identified.

Now suppose \(q x_{j+1}=p x_j+C_j\) is an infinite positive integer
chain, and \(C_j\) takes two distinct nonnegative integer values
according to either sign of a fixed suffix \(r_{j+b}\).
The complete recurrence makes

\[
p x_0+\sum_{j\geq0}C_j\beta^j
\]

zero in \(\mathbb Q_2\), because every \(x_N\) is integral.
As a real expression it is strictly positive. Writing the forcing
series as a rational constant plus a rational multiple of
\(\beta^{-b}(R(\beta)-\sum_{j<b}r_j\beta^j)\) gives a fixed
rational row in (18), whose real value is that positive expression.
This contradicts the implication above. Thus the positive integer
chain is excluded already under \(q^{11}>p^7\).
In particular, this applies to the three native pairs, whose displayed
carries are positive.

The general two-distinct-integer-forcing conclusion at \(q^{11}>p^9\)
still follows from full independence, without a sign condition on
states or forcings. The stronger positive-forcing conclusion has its
own explicit positivity input. Neither statement provides a coding
for an arbitrary Collatz itinerary.

## Trying to pay an arbitrary prefix

The [finite-defect construction](prefix_price.md) can use the same
selected minor for a positive integer source \(y_0\geq1\).
Keep its notation \(E_N,L,h\), and assume \(N\geq11t\), \(W=\beta^t\leq1/8\).
The corrected row satisfies

\[
|h_0|\leq p(2y_0+3),\quad |h_1|+|h_2|\leq p,\quad
h_0+h_1+h_2\geq p(2y_0-W).
\]

For the last bound, write \(E_N+R_t=S_N-(R_N-R_t)\), where \(S_N\)
is the actual sign polynomial. Its absolute real value is at most
\((1+W)/(1-\beta)\). The determinant in (16) is therefore at least,
in absolute value,

\[
p\bigl((4-12W^2)y_0-18W^2-20W\bigr)>0.
\]

The inequality at \(W=1/8,y_0=1\) is already strict and its left
side increases when \(W\) decreases or \(y_0\) increases.
The complete source row denominator and norm now give

\[
q^{11t}\leq640(y_0+1)
             p^{\max(L,t-1)+6t+1}.          \tag{19}
\]

Thus source selection repairs nonvanishing for every positive prefix,
but it does not pay its last correction. At \(N=11t,L=N-1\),
the bill is still \(p^{17t}\), larger than \(q^{11t}\).
The earlier all-direction bill \(p^{19t}\) is improved; the proposed
literal arbitrary-prefix compiler still has strictly negative surplus.
This conclusion does not rule out a different encoding or an additional
common-factor saving.

## Controls and evidence

The normalized integer-source estimate even permits \(y_0=0,-1\):
the two opposite signs in the Rudin-Shapiro prefix supply the strict
gap \(\delta\). For the constant forcing word the gap vanishes, so
the periodic control is not excluded by this argument. For general
positive forcing the real expression is positive, while the integer
terminal bank makes the 2-adic expression zero; a varying source or
an arbitrary 2-adic endpoint cannot be substituted.

The exact evidence checks (16), (14), the source-independent cutoffs,
96 integer source/sign/scale instances, and16 complete finite chains
at the first two permitted scales for each of the four ratios.
They include the \(3/2\) control where the final exponential margin
fails. The all-scale proof is (14)--(18), not extrapolation from
these finite checks.
