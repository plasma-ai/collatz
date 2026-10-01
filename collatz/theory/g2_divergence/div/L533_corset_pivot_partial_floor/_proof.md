---
name: theory/g2_divergence/div/L533_corset_pivot_partial_floor/_proof
desc: |
  Proof of L533: Abel summation of the universal run-count law,
  summability of the moving-cutoff bound, the three-channel corset
  pivot, and the entry-count partial floor.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-26T00:00:00Z
---

# theory/g2_divergence/div/L533_corset_pivot_partial_floor/_proof

[[theory/g2_divergence/div/L533_corset_pivot_partial_floor/_index|..]]

***

All sums below have nonnegative terms.  Thus finite rearrangements and
monotone limits are legitimate without a prior convergence assumption.
The block/run vocabulary is that of
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]].

## 1. Imported law and the sign-site

For \(L\ge1\), put
\[
 E_{\min}(L)=(L-1)+\left\lfloor\frac{L-1}{2}\right\rfloor .
\]
The exact formula
\[
 L^*(j):=\min\{L:E_{\min}(L)\ge j+1\}
       =\left\lceil\frac{2(j+1)}3\right\rceil+1                         \tag{1}
\]
follows by separating \(j+1\) modulo \(3\).  In particular,
\[
 L^*(j)\le \frac23(j+1)+2\le j+3.                                     \tag{2}
\]

For an odd \(x\in B_j\), let \(\operatorname{dwell}_j(x)\) be its block dwell
and
\[
 N_j(L)=\#\{x\in B_j:x\ {\rm odd},\ \operatorname{dwell}_j(x)\ge L\}.
\]
We consume the universal law
\[
 N_j(L)\le 2^{j-E_{\min}(L)}+L \qquad(j\ge2,\ L\ge2),                  \tag{3}
\]
which is proved independently of an orbit in
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]] (and first appears
in L335(c)).  Entries of distinct runs on a pairwise-distinct orbit are
distinct, so their tail count \(M_{j,L}\) also obeys (3).

This is the sign-sensitive input.  In L329(b), no-\(11\) forces at least
\(\lfloor(L-1)/2\rfloor\) letters \(2\), which is exactly the lower exponent
\(E_{\min}\).  The \(+1\) occurs in its affine inequality
\(9\cdot2^j+3>8\cdot2^j-4\).  The companion no-\(222\) obstruction contains
the affine iterate \(27x+37\) and supplies the upper exponent bracket, but that
upper bracket is not used in this proof.  Thus the load-bearing sign-site is
the no-\(11\) lower bracket and its \(3/2\)-rate.

## 2. One-block Abel estimate

Fix \(j\), write \(L_*=L^*(j)\), and suppose \(2\le L_0<L_*\).
Let \(r_L\) be the number of the orbit's \(j\)-runs of dwell exactly \(L\), and
let \(M_L=\sum_{K\ge L}r_K\).  Summation by parts gives
\[
\begin{aligned}
\sum_{L=L_0}^{L_*-1}Lr_L
 &=L_0M_{L_0}+\sum_{L=L_0+1}^{L_*-1}M_L-(L_*-1)M_{L_*}\\
 &\le L_0M_{L_0}+\sum_{L=L_0+1}^{L_*-1}M_L.                           \tag{4}
\end{aligned}
\]
The discarded endpoint is nonnegative; no assertion that it vanishes is
needed.  Applying (3) term by term and extending only the geometric part to
infinity yields
\[
\begin{aligned}
\sum_{L=L_0}^{L_*-1}Lr_L
&\le
2^j\left(
L_0\,2^{-E_{\min}(L_0)}
+\sum_{L>L_0}2^{-E_{\min}(L)}
\right)\\
&\qquad+
L_0^2+\sum_{L=L_0+1}^{L_*-1}L\\
&=2^j\delta'(L_0)+Q_j(L_0).                                          \tag{5}
\end{aligned}
\]
This proves the asserted per-block estimate after division by \(2^j\).

## 3. The two summability legs

Pairing consecutive even/odd values of \(E_{\min}\) gives, exactly,
\[
\operatorname{tail}(L)=
\begin{cases}
\dfrac{12}{7}\,8^{-L/2},&L\ {\rm even},\\[4pt]
\dfrac{5}{7}\,8^{-(L-1)/2},&L\ {\rm odd}.
\end{cases}                                                          \tag{6}
\]
Consequently
\[
\frac{\operatorname{tail}(L+1)}{\operatorname{tail}(L)}
=
\begin{cases}
5/12,&L\ {\rm even},\\
3/10,&L\ {\rm odd}.
\end{cases}                                                          \tag{7}
\]
In particular \(3/14=\operatorname{tail}(2)\) is a value, not either ratio.
For the first part of \(\delta'\),
\[
\frac{(L+1)2^{-E_{\min}(L+1)}}{L2^{-E_{\min}(L)}}
=\frac{L+1}{L}\,2^{-[E_{\min}(L+1)-E_{\min}(L)]}
\le\frac32\cdot\frac12=\frac34,                                      \tag{8}
\]
because the exponent increment is \(1\) or \(2\).  Equations (7)-(8) prove
\[
\delta'(L+1)\le\frac34\delta'(L)\quad(L\ge2).                         \tag{9}
\]

Now fix \(a>0\) and put \(L_0(j)=\max(2,\lceil aj\rceil)\).  For \(m>2\),
\(L_0(j)=m\) implies
\[
 \frac{m-1}{a}<j\le\frac ma,
\]
so at most \(1/a+1\) integers \(j\) have this value.  The exceptional value
\(m=2\) occurs at most \(2/a+1\) times.  From (9),
\[
\sum_{\substack{j\ge2\\L_0(j)<L^*(j)}}\delta'(L_0(j))
\le \left(\frac2a+1\right)\sum_{m\ge2}\delta'(m)
\le \left(\frac2a+1\right)4\delta'(2)<\infty.                         \tag{10}
\]

On a nonempty band, \(L_0<L^*(j)\le j+3\); hence
\[
 Q_j(L_0)
\le L_0^2+\frac{L^*(j)^2}{2}
\le\frac32(j+3)^2.                                                    \tag{11}
\]
The series in (11), after multiplication by \(2^{-j}\), converges.  One exact
tail certificate used for the displayed constants is
\[
 \frac{\frac32(j+4)^2\,2^{-(j+1)}}
        {\frac32(j+3)^2\,2^{-j}}\le\frac{51}{100}\qquad(j\ge300),
\]
equivalent to
\[
 j^2-94j-341\ge0.
\]
Writing \(j=300+t\) turns the last polynomial into
\(t^2+506t+61459\), whose coefficients are positive for \(t\ge0\).
Summing (5) over \(j\) and applying (10)-(11) proves clause (a).

The three numerical displays are finite exact computations, not
floating-point extrapolations.  `evidence/main.py` sums the defining rational
series through \(j=300\), bounds the remaining \(\delta'\)-terms by (9) plus
the exact \(L_0\)-multiplicity, and bounds the remaining \(Q_j2^{-j}\)-terms
by the \(51/100\) ratio.  It obtains certified upper bounds below
\(22.4,12.4,9.3\), respectively.

The same estimates show \(C(a)=O(1/a)\).  Conversely, for all
\(2\le j\le 2/a\), \(L_0(j)=2\); except for at most a fixed number of empty
small blocks, each defining summand is at least
\(\delta'(2)=17/14\).  Thus \(C(a)=\Theta(1/a)\) as \(a\downarrow0\).

## 4. Corset pivot

Partition every \(j\)-run into:

1. short: \(\operatorname{dwell}<L_0(j)\);
2. mid-band: \(L_0(j)\le\operatorname{dwell}<L^*(j)\);
3. hover: \(\operatorname{dwell}\ge L^*(j)\).

For a short run, integrality gives
\(\operatorname{dwell}\le L_0(j)-1\le aj+2\).  Thus its total block mass is
at most \((aj+2)R_j2^{-j}\).  The middle contribution sums to at most \(C(a)\)
by clause (a).  L335(d) bounds the number of hover runs by \(L^*(j)\), so their
block contribution is at most
\(L^*(j)D_j^{\rm hov}2^{-j}\).  Summing the three bounds proves clause (b).
Pairwise distinctness makes the exceptional positive odd values in
\(B_0\cup B_1\) a finite prefix, so it does not affect convergence.

## 5. Partial floor

For \(j\ge2\), \(aj+2\le(a+1)j\), and (2) gives \(L^*(j)\le j+3\le
\frac52j\).  Therefore the two hypotheses in clause (c) make the short and
hover bounds in clause (b) finite; clause (a) makes the middle bound finite.
The total run mass is finite.  The universal run-mass identity
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](a) then
implies that the reciprocal sum over odd points is finite.

The second hypothesis is discharged on the whole quantified orbit class:
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](a) caps every run's
dwell at \(2L^*(j)-1\), so \(D_j^{\rm hov}\le2L^*(j)-1\); and
\(L^*(j)\ge\frac{2(j+1)}3+1=\frac{2j+5}3\) gives \(j<\frac32L^*(j)\), whence
\[
 \sum_{j\ge2}jD_j^{\rm hov}2^{-j}
 <\frac32\sum_{j\ge2}L^*(j)\bigl(2L^*(j)-1\bigr)2^{-j}
 =\frac32\cdot\frac{1385}{98}=\frac{4155}{196},
\]
the middle series being L343(b)'s exact ledger constant.  Clause (c) is
therefore equivalent to L343(c)'s single-residual reduction: the conditional
form above is proved by the pivot alone, and the discharge is L343's.

## 6. Boundary fences

The theorem itself holds for every \(a>0\), but its useful direction is small
\(a\).  At \(a=3/4\), direct exact checking gives an empty band for
\(30\le j\le400\), while for every \(j\ge32\),
\[
8(j+1)+24\le9j
\quad\Longrightarrow\quad
L^*(j)\le\frac23(j+1)+2\le\frac34j\le L_0(j).
\]
The direct check supplies \(j=30,31\); the displayed inequality supplies the
unbounded tail.  Finally, (10) is for one fixed \(a\).  It supplies no
uniform-in-\(a\) domination, so no diagonal conclusion is licensed.
