---
name: theory/g2_divergence/div/L547_logarithmic_corset/_proof
desc: |
  Proof of L547: the exact delta' envelope, the corset threshold at
  c = 2/3, the three-channel pivot with the hover channel discharged
  by L343, and the log-weighted floor.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-11-11T03:04:35Z
---

# theory/g2_divergence/div/L547_logarithmic_corset/_proof

[[theory/g2_divergence/div/L547_logarithmic_corset/_index|..]]

***

All series below have nonnegative terms, so rearrangement and monotone limits
need no prior convergence hypothesis. Block, run, and dwell vocabulary is
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]]'s.

## 1. The imported per-block estimate

For every \(j\ge2\) and every \(L_0\) with \(2\le L_0<L^*(j)\),
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]](e) states,
exactly,
\[
 \frac1{2^j}\!\!\sum_{\substack{x\ {\rm odd}\ \in B_j\\ L_0\le{\rm dwell}_j(x)<L^*(j)}}\!\!
 {\rm dwell}_j(x)\;\le\;\delta'(L_0)+Q_j(L_0)2^{-j}.                 \tag{1}
\]
This is cited, not re-derived: L335 stands at tier 1 on the refutation review
filed under its card at `evidence/verify/refutation_review_4/`. The
two quantifiers in (1) are independent — it holds for *every* admissible pair
\((j,L_0)\) — so \(L_0\) may be chosen as any function of \(j\), which is the
whole leverage used below. On an orbit with pairwise distinct values the
entries of distinct \(j\)-runs are distinct, so the orbit's mid-band run mass
in \(B_j\) is dominated by the block census on the left of (1).

## 2. The exact envelope for \(\delta'\)

Write \(m=L-1\), so \(E_{\min}(L)=m+\lfloor m/2\rfloor\). Separating parities,
\[
 E_{\min}(L)=
 \begin{cases}
  (3L-4)/2,&L\ {\rm even},\\
  (3L-3)/2,&L\ {\rm odd},
 \end{cases}
 \qquad\text{hence}\qquad
 2^{-E_{\min}(L)}\le 4\cdot2^{-3L/2}.                                \tag{2}
\]
By [[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]](e)'s
closed forms, \(\operatorname{tail}(L)=\frac{12}7 8^{-L/2}\) for even \(L\) and
\(\frac57 8^{-(L-1)/2}=\frac{10\sqrt2}7\,2^{-3L/2}\) for odd \(L\), so
\(\operatorname{tail}(L)\le\frac{41}{20}2^{-3L/2}\) for every \(L\ge2\)
(\(10\sqrt2/7<2.0204<41/20\)). Adding (2),
\[
 \delta'(L)\;\le\;\Bigl(4L+\tfrac{41}{20}\Bigr)2^{-3L/2}
 \qquad(L\ge2).                                                       \tag{3}
\]
This is the step the fixed-slope argument does not take: the crude bound
\(\delta'(L+1)\le\frac34\delta'(L)\) is true but loses the factor
\(2^{-3/2}/\,(3/4)\approx0.47\) per dwell step; with it alone the grouping
of §3 converges only for \(c>1/\log_2(4/3)\approx2.41\), and it is the exact
rate that brings the threshold down to \(c=2/3\).

## 3. Convergence above the threshold

Fix \(c>0\) and put \(L_0^{(c)}(j)=\max(2,\lceil c\log_2 j\rceil)\). Group the
blocks by the *value* of the corset: \(L_0^{(c)}(j)=n>2\) forces
\[
 2^{(n-1)/c}<j\le2^{n/c},
\]
so at most \(2^{n/c}\) indices \(j\) carry the value \(n\). With (3), the
\(\delta'\) part of \(C_{\log}(c)\) is therefore dominated by
\[
 \sum_{n}2^{n/c}\Bigl(4n+\tfrac{41}{20}\Bigr)2^{-3n/2}
 =\sum_{n}\Bigl(4n+\tfrac{41}{20}\Bigr)2^{\,n(1/c-3/2)} .            \tag{4}
\]
The geometric factor decays precisely when \(1/c<3/2\), i.e. when
\[
 \boxed{\,c>2/3\,}
\]
and a linear factor cannot defeat a decaying geometric one, so (4) converges
for every such \(c\). The \(Q\) part is unconditional: on a nonempty band
\(L_0<L^*(j)\le j+3\), so \(Q_j(L_0)\le L_0^2+L^*(j)^2/2\le\frac32(j+3)^2\),
and \(\sum_j\frac32(j+3)^22^{-j}<\infty\). Summing (1) over \(j\) at
\(L_0=L_0^{(c)}(j)\) gives clause (a). Clause (a)'s display \(C_{\log}(1)<21\)
is the exact partial sum through \(j=2^{12}\) plus a certified tail, computed in
`evidence/main.py`.

## 4. Sharpness of the majorant at \(c\le2/3\)

Let \(c\le2/3\), let \(j\ge2\) carry a nonempty band, and write
\(L_0=L_0^{(c)}(j)\).  Split on whether the corset's floor binds.  If
\(c\log_2 j\le1\) then \(L_0=2\) and, trivially,
\[
 \delta'(L_0)\;\ge\;\delta'(2)=\frac{17}{14}\;>\;\frac1j\;\ge\;\frac{c\log_2 j}{j}.
\]
If \(c\log_2 j>1\) then \(\lceil c\log_2 j\rceil\ge2\), so
\(L_0=\lceil c\log_2 j\rceil\) and \(L_0-1\le c\log_2 j\).  Since
\(\operatorname{tail}>0\) and \(E_{\min}(L)\le\frac32(L-1)\),
\[
 \delta'(L_0)\;>\;L_0\,2^{-E_{\min}(L_0)}\;\ge\;L_0\,2^{-\frac32(L_0-1)}
 \;\ge\;L_0\,2^{-\frac32c\log_2 j}\;\ge\;\frac{L_0}{j}\;\ge\;\frac{c\log_2 j}{j},
                                                                      \tag{5}
\]
the second-to-last step using \(\frac32c\le1\).  In both cases the block-\(j\)
term of the defining series is at least \(c(\log_2 j)/j\).
Since \(\sum_j(\log_2 j)/j=\infty\), the series defining \(C_{\log}(c)\)
diverges. This is clause (b), and it is a statement about the majorant only:
(1) is an upper bound, so its failure to converge leaves the mid-band mass
itself unbounded *by this route*, not proved infinite.

## 5. The pivot, with the hover channel discharged

Partition every \(j\)-run by dwell into short (\(<L_0^{(c)}(j)\)), mid-band
(\(L_0^{(c)}(j)\le{\rm dwell}<L^*(j)\)) and hover (\(\ge L^*(j)\)).

*Short.* Integrality gives \({\rm dwell}\le L_0^{(c)}(j)-1\le c\log_2 j+1\),
and there are at most \(R_j\) runs, so the short mass is at most
\(\sum_j(c\log_2 j+1)R_j2^{-j}\).

*Mid-band.* At most \(C_{\log}(c)\), by clause (a).

*Hover.* Not a hypothesis and not an open channel:
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](a) caps every run at
\({\rm dwell}\le2L^*(j)-1\) on pairwise-distinct-values orbits, and L343(b)'s
per-block ledger \(\sum_{\rm hover\ runs\ in\ }B_j{\rm dwell}\le L^*(j)^2\)
gives total hover mass \(\le\sum_{j\ge2}L^*(j)^22^{-j}=787/98<9\),
unconditionally.

Hence, for every \(c>2/3\),
\[
 \sum_{\rm runs}{\rm dwell}\,2^{-j({\rm run})}
 \;\le\;\sum_{j\ge2}\bigl(c\log_2 j+1\bigr)R_j2^{-j}
 \;+\;C_{\log}(c)\;+\;\frac{787}{98},                                 \tag{6}
\]
with the finitely many odd points of \(B_0\cup B_1\) carried as an exceptional
prefix (pairwise distinctness makes it finite).

## 6. The log-weighted floor and the enemy form

If \(\sum_j(\log_2 j)R_j2^{-j}<\infty\) then, since \(\log_2 j\ge1\) for
\(j\ge2\), also \(\sum_jR_j2^{-j}<\infty\); so the right side of (6) is finite
and the total run mass is finite. The universal run-mass identity
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](a) converts
finite run mass into a finite reciprocal sum. That is clause (c) — and note
what is absent: no hover hypothesis, because §5 discharged it.

Contrapositive with the middle and hover terms of (6) finite: if the run mass
is infinite then \(\sum_j(c\log_2 j+1)R_j2^{-j}=\infty\), hence — since
\(c\log_2 j+1\le(c+1)\log_2 j\) for \(j\ge2\) — also
\(\sum_j(\log_2 j)R_j2^{-j}=\infty\); and moreover the short-channel mass of
the exact partition is infinite for every \(c>2/3\), the other two channels
being finite. The short channel differs from
\(\{\operatorname{dwell}<c\log_2 j\}\) only at the finitely many blocks with
\(c\log_2 j\le1\), where the corset's floor \(L_0=2\) binds; a block's runs
have pairwise distinct entries among the \(2^{j-1}\) odd integers of \(B_j\),
so each such block carries at most \(2^{j-1}\cdot2^{-j}=\frac12\) of
dwell-one mass, and the discrepancy is finite. Hence the actual mass carried
by runs of dwell \(<c\log_2 j\) is itself infinite. That is clause (d).

## 7. Closing cap

Suppose \(R_j\le K2^j/(j(\log_2 j)^{2+\varepsilon})\) for all large \(j\). Then
\((\log_2 j)R_j2^{-j}\le K/(j(\log_2 j)^{1+\varepsilon})\), and grouping
\(2^k\le j<2^{k+1}\) gives at most \(2^k\cdot K2^{-k}k^{-(1+\varepsilon)}
=Kk^{-(1+\varepsilon)}\) per group, a convergent series. Clause (c) then applies.
Against the linear-weighted criterion, whose admissible shape is
\(O(2^j/(j^2(\log_2 j)^{1+\varepsilon}))\), the admissible entry count has risen
by exactly the factor \(j/\log_2 j\). That is clause (e).
