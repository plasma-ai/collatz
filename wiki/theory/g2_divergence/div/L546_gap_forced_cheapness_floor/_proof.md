---
name: theory/g2_divergence/div/L546_gap_forced_cheapness_floor/_proof
desc: |
  Proof of L546: affine window transfer, normalized carry capacity,
  the general-excess inequality, the certified coefficient bracket,
  and the excess identity with its run-mass and geometric floors.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T20:16:05Z
---

# theory/g2_divergence/div/L546_gap_forced_cheapness_floor/_proof

***

Use the map and down-window convention in
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341]].  The proof uses
only the raw endpoint conditions and \(v_i\ge1\), except in section 5, which
invokes L341(iv)'s \(E\)-confinement after cheapness has been proved and
quotes L341(vi)'s entrance slope for the corridor comparison.

## 1. Exact affine transfer

Put \(A_0=0\) and \(A_k=v_1+\cdots+v_k\).  Iterating
\[
 x_i=\frac{3x_{i-1}+1}{2^{v_i}}
\]
gives
\[
 2^E x_g=3^g x_0+c_w,\qquad
 c_w=\sum_{i=1}^g3^{g-i}2^{A_{i-1}}.                 \tag{1}
\]
This follows by induction on \(g\).  For \(g=1\), the carry is \(1\).
Appending the step with valuation \(v_{g+1}\) multiplies every old carry term
by \(3\) and adds \(2^{A_g}\), which is exactly the displayed sum with
\(g+1\) in place of \(g\).

The sign-site is explicit in (1): every summand of \(c_w\) is an occurrence of
the \(+1\) in \(3x+1\).  No other term of the transfer remembers the sign.

## 2. Carry capacity

For \(1\le i\le g\), positivity of every odd-step valuation gives
\[
 E-A_{i-1}=v_i+\cdots+v_g\ge g-i+1.                  \tag{2}
\]
Normalize the carry in (1), apply (2) term by term, and put \(r=g-i\):
\[
\begin{aligned}
\frac{c_w}{2^E}
 &=\sum_{i=1}^g3^{g-i}2^{-(E-A_{i-1})}\\
 &\le\sum_{i=1}^g\frac{3^{g-i}}{2^{g-i+1}}
 =\frac12\sum_{r=0}^{g-1}\left(\frac32\right)^r
 =\left(\frac32\right)^g-1.                         \tag{3}
\end{aligned}
\]
This is the load-bearing estimate.  In particular, the terminal \(-1\) is not
a rounding artifact: it is the exact sum of the geometric carry-capacity
series.

## 3. Master inequality and excess

By the returned-window endpoints,
\[
 x_0<2^{j+1},\qquad x_g\ge2^j.                       \tag{4}
\]
Since \(D=E-g\log_2 3\), one has \(3^g/2^E=2^{-D}\).
Solving (1) for its normalized carry and using (4) yields the strict bound
\[
\frac{c_w}{2^E}
 =x_g-2^{-D}x_0
 >2^j-2^{j+1-D}
 =2^j(1-2^{1-D}).                                   \tag{5}
\]
Combining (3) and (5) proves the exact master inequality
\[
\left(\frac32\right)^g
 >1+2^j(1-2^{1-D})
 =1+2^j\left(1-\frac{2\cdot3^g}{2^E}\right).         \tag{6}
\]

If \(D\ge\delta>1\), then
\(2^{1-D}\le2^{1-\delta}\).  Equation (6) therefore gives
\[
\left(\frac32\right)^g
 >1+2^j(1-2^{1-\delta}).                             \tag{7}
\]
At \(\delta=2\), this already gives
\[
\left(\frac32\right)^g>2^{j-1}+1.                   \tag{8}
\]
In particular \((3/2)^g>2^{j-1}\), so, because
\(\log_2(3/2)=\log_2 3-1>0\),
\[
 g>\frac{j-1}{\log_2 3-1}.                           \tag{9}
\]
Both strict signs ultimately come from the half-open upper endpoint
\(x_0<2^{j+1}\); no integrality relaxation is hidden.

## 4. Down-exit sharpening

The raw down-exit condition improves (8).  Write \(k=v_1\).  Because
\[
x_1=\frac{3x_0+1}{2^k}<2^j\le x_0,
\]
one has \(k\ge2\).  Also \(g\ge2\), since \(x_1<2^j\) while \(x_g\ge2^j\).
The equality \(D=2\) would say \(2^E=4\cdot3^g\), which is impossible for
\(g\ge1\); hence \(D\ge2\) actually gives
\[
\frac{3^g}{2^E}<\frac14.                             \tag{10}
\]

First suppose \(k=2\).  Regard \(x_1,\ldots,x_g\) as a tail of length
\(g-1\).  Its multiplier is
\[
r_{\rm tail}=\frac{3^{g-1}}{2^{E-2}}
=\frac43\,\frac{3^g}{2^E}<\frac13.
\]
The generic carry estimate (3), applied to this tail, bounds its normalized
carry by \((3/2)^{g-1}-1\).  Since \(x_1\le2^j-1\) and
\(x_g\ge2^j+1\) (both are odd), return financing gives
\[
\left(\frac32\right)^{g-1}-1
 \ge x_g-r_{\rm tail}x_1
 > 2^j+1-\frac{2^j-1}{3}
 =\frac23\,2^j+\frac43.
\]
Thus
\[
\left(\frac32\right)^g>2^j+\frac72
>\frac23\,2^j+3.                                    \tag{11}
\]

Now suppose \(k\ge3\).  In the \(i=1\) term of (3), the trailing valuation is
at least \(k+g-1\), while all later terms retain their previous bounds.
Consequently
\[
\frac{c_w}{2^E}
\le
\left(1+2^{-k}\right)\left(\frac32\right)^{g-1}-1
\le\frac34\left(\frac32\right)^g-1.                 \tag{12}
\]
Using odd endpoints \(x_0\le2^{j+1}-1\),
\(x_g\ge2^j+1\), and (10),
\[
\frac{c_w}{2^E}
=x_g-\frac{3^g}{2^E}x_0
>2^j+1-\frac{2^{j+1}-1}{4}
=2^{j-1}+\frac54.                                   \tag{13}
\]
Equations (12)--(13) give
\[
\left(\frac32\right)^g
>\frac43\,2^{j-1}+3
=\frac23\,2^j+3.                                    \tag{14}
\]
Equation (11) is stronger than (14), so (14) holds in both cases.  This is the
stated sharpening of (8).

## 5. Exact coefficient bracket and contrapositive

The two integer comparisons
\[
 3^{17095}<2^{27095},
 \qquad
 3^{17096}>2^{27096}                                 \tag{15}
\]
are finite certificates.  Taking base-two logarithms in the first gives
\[
 17095(\log_2 3-1)<10000,
\]
whereas the second gives the reverse strict inequality with \(17096\).
After inversion of positive quantities,
\[
 \frac{17095}{10000}
 <\frac1{\log_2 3-1}
 <\frac{17096}{10000}.                               \tag{16}
\]
Thus \(1.7095\) is a certified four-decimal floor, not a decimal value assigned
to the irrational coefficient.

If \(10000g\le17095(j-1)\) and \(D\ge2\), then (9) and the left half of (16)
would give simultaneously
\[
 g>\frac{17095}{10000}(j-1)
 \quad\hbox{and}\quad
 g\le\frac{17095}{10000}(j-1),
\]
a contradiction.  Hence \(D<2\).  L341(iv)'s \(E\)-confinement now applies.

Finally, the entrance slope quoted by L341(vi) is \(1/1.50658\).  Exact rational
cross-multiplication shows that the threshold floor divided by this quoted
slope is greater than \(2.57\).  Consequently any returned-window family at or
below that asymptotic entrance scale is eventually inside the forced-cheap
band.  This comparison says nothing about arbitrary beyond-\(\Theta\) gaps:
those may exceed the threshold \(17095(j-1)/10000\).

## 6. The excess identity

Sections 2--4 price the carry from above.  It can instead be evaluated
exactly, and the evaluation is shorter than the estimate.

Each Syracuse step is \(3x_i+1=2^{v_{i+1}}x_{i+1}\).  Multiplying these over
\(i=0,\ldots,g-1\),
\[
 \prod_{i=0}^{g-1}(3x_i+1)=2^{E}\prod_{i=1}^{g}x_i,
 \qquad
 \prod_{i=0}^{g-1}3x_i=3^{g}\prod_{i=0}^{g-1}x_i .                 \tag{17}
\]
Dividing the second display into the first, every interior \(x_i\) cancels:
\[
 \prod_{i=0}^{g-1}\frac{3x_i}{3x_i+1}
 =\frac{3^{g}x_0}{2^{E}x_g}
 =2^{-D}\,\frac{x_0}{x_g},
 \qquad\hbox{i.e.}\qquad
 2^{D}=\frac{x_0}{x_g}\prod_{i=0}^{g-1}\left(1+\frac1{3x_i}\right). \tag{18}
\]
This is clause (d).  No estimate enters (18); it holds for any \(g\) Syracuse
steps whatever, returned window or not.

Every factor of the product exceeds \(1\), so \(2^{D}>x_0/x_g\).  On a
returned down-window \(x_0\ge2^j\) and \(x_g<2^{j+1}\), hence
\(x_0/x_g>1/2\) and \(2^{E+1}>3^{g}\): L341(i)'s pin, recovered pointwise from
the endpoint ratio.

Reading (18) at the cheapness threshold, \(D\ge2\) is equivalent to
\(\prod_{i<g}(1+1/(3x_i))\ge4x_g/x_0\), and \(x_g/x_0>1/2\) gives
\[
 D\ge2\ \Longrightarrow\ \prod_{i=0}^{g-1}\left(1+\frac1{3x_i}\right)>2 .
                                                                    \tag{19}
\]
Since \(1+u\le e^{u}\),
\[
 D\ge2\ \Longrightarrow\ \sum_{i=0}^{g-1}\frac1{x_i}>3\ln 2>\frac{207}{100},
                                                                    \tag{20}
\]
the run-mass criterion of clause (e).  The rational bound
\(3\ln2>207/100\) is certified by the identity
\(\ln 2=2\operatorname{artanh}(1/3)=2\sum_{k\ge0}3^{-(2k+1)}/(2k+1)\), whose
terms are all positive: the four-term partial sum already exceeds
\(207/300\).

## 7. Geometric floor and the sharpened gap bound

Two lower bounds on the orbit values feed (19).

First, \(x_{i+1}\le(3x_i+1)/2\) gives \(x_{i+1}+1\le\frac32(x_i+1)\), so
\[
 x_i+1\ \ge\ \left(\frac23\right)^{g-i}(x_g+1)\ \ge\ \left(\frac23\right)^{g-i}
 \left(2^{j}+1\right).                                              \tag{21}
\]
Second, \(x_i\ge3\): the odd point \(1\) is fixed by \(S\), so a window
containing it never returns to \(B_j\) for \(j\ge1\).

Both floors are decreasing in \(g-i\) and independent of the window, so
substituting \(x_i\ge\max\{3,\lceil(2/3)^{g-i}(2^j+1)\rceil-1\}\) for
\(i\ge1\), and \(x_0\ge2^j\) for the leading factor, bounds the left side of
(19) by an explicit rational function of \(g\) and \(j\), increasing in
\(g\).  The least \(g\) at which that bound passes \(2\) is therefore a valid
gap floor, computable exactly.  Level by level it exceeds the floor of (14) by
two or three gap-steps throughout \(3\le j\le100\); the slope
\(1/(\log_2 3-1)\) is unchanged, so the certificates (15) are not improved by
this route.

Adding a dip hypothesis raises the floor further, and here the cost is exact.
Suppose \(m\le j\) and every interior point satisfies \(x_i\ge2^{m}\); then
every factor of (19) is at most \(1+1/(3\cdot2^{m})\) — the leading factor
because \(x_0\ge2^{j}\ge2^{m}\) — so, by \(1+u<e^{u}\) as in (20), the product
is below \(e^{g/(3\cdot2^{m})}\), and (19) forces
\[
 g>3\ln(2)\,2^{m}>\frac{207}{100}\,2^{m}.                          \tag{22}
\]
The gap a dip floor admits thus doubles with each binary order of the floor.
Remark: (22) yields an unconditional dip statement.  An expensive window has
\(g\ge3\) by (14), so the least \(m\ge0\) with \(3\ln(2)2^{m}\ge g\) is at
least \(1\); if that \(m\) is \(\le j\), some interior point is below
\(2^{m}<2g/(3\ln 2)\) by (22), and if it exceeds \(j\), every interior point,
being below \(2^{j}\) by first return, is below \(g/(3\ln 2)\).  Either way an
expensive returned window has an interior point below \((2/(3\ln 2))\,g<g\):
how deep the window dips, not how long it is, is what governs the
antecedent of clause (a).

## 8. Scope audit

The proof never counts windows and uses no orbit-wide distinctness assumption.
Its only L341 imports are the two disclosed in section 5: clause (iv)'s
\(E\)-confinement, consumed after cheapness has been proved, and clause (vi)'s
quoted entrance slope — an analytic clause, carried at recorded standing — in
the corridor comparison.  It applies separately to every returned odd-point
Syracuse window.  It also does not reverse (8): a gap above the floor need not
be expensive.
