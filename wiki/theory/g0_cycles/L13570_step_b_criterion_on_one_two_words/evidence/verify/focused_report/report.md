---
name: theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/focused_report/report
title: "A second reader's report on the criterion for step B and two further results"
desc: |
  Focused report of a second reader, examined 2026-12-05, on three
  results of the closing text of working notes of October 2026: the
  criterion for step B on words of 1s and 2s (stands after one repair,
  the count taken on nonzero classes), its consequence for a class on
  which step B holds (stands), and a threshold for words whose windows
  have excess at most 21/20 (stands on L328, and adds no exclusion to
  L2170). Line by line, with three programs of the reader's own. The
  report asserts no tier.
tags: []
sources: []
created: 2026-12-05T09:31:23Z
updated: 2026-12-05T09:31:23Z
---

# A second reader's report on the criterion for step B and two further results

***

VERDICT: REPAIRED STANDS STANDS

Referee, GPT-6. Examined 2026-12-05 UTC. Focused report under `docs/verification.md`, without a tier. Bare line numbers refer to `wiki/theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/assets/focused_report/judge_proofs.txt` and S numbers to `statement.txt` in that folder.

B7.2 needs \(t\ne0\) in its class count. B7.5 gives a coverage obligation for step B. The count \(F(120)=5280\) and the C11 threshold hold on qualified L328. For integral words in that strip, L2170 already gives the stronger period bound \(K<2^{36}\).

### 1. Conventions and domain (13–25, S26–45, S51–53, S86, S94)

Take \(K\in\mathbb Z_{\ge1}\) and a word \(w=(e_0,\ldots,e_{K-1})\) of positive integers, indexed periodically. Primitive means that its least cyclic period is \(K\). Put \(A=\sum e_i\), \(E_0=0\), \(E_{i+1}-E_i=e_i\), \(E_{i+K}=E_i+A\). For integers \(a\le b\), \(W(a,b)=(e_a,\ldots,e_{b-1})\) and \(E(a,b)=E_b-E_a\). Throughout the three results \(\Delta=2^A-3^K>0\). Put \(\alpha=\log_2 3\), \(\epsilon=A-K\alpha>0\), \(u=2^\epsilon-1=\Delta/3^K\), \(X(a,b)=E(a,b)-(b-a)\alpha\) and \(F(a,b)=2^{X(a,b)}\). Thus \(X\) denotes the source's excess. Each \(\delta_\pm\) is the maximum of zero and \(\pm X(a,b)\) over \(1\le b-a\le K\).

Define \(r_i=\sum_{d=0}^{K-1}3^{K-1-d}2^{E(i,i+d)}\), \(\rho=r_0\), \(n_i=r_i/\Delta\), \(g=\gcd(\Delta,\rho)\), \(q=\Delta/g\). The edge identity \(2^{e_i}r_{i+1}-3r_i=\Delta\) is verified below. Since \(\Delta\) is coprime to 6, \(\gcd(\Delta,r_i)\) is constant around the word. A common divisor of the \(r_i\) divides \(\Delta\) by the edge identity, so \(\gcd_i r_i=g\). Every state has reduced denominator \(q\). The \(r_i\) are positive odd integers, since only the \(d=0\) summand is odd. Thus \(g=\Delta\) is equivalent to having integral states, which are then positive and odd. An integer \(N\) with \(g\mid N\) and \(0<|N|<\Delta\) proves \(g<\Delta\) (K1).

Write \((Lx)_i=2^{e_i}x_{i+1}-3x_i\), \(\Lambda=L^{-T}\mathbb Z^K\), and \(\mathbf b_i\) for a coordinate unit vector. \(B(w)\) means there exists \(\lambda\in\Lambda\) with \(\lambda\ge0\) and \(0<\sum_i\lambda_i<1\). Its integer forcing is \(m=L^T\lambda\), with \(m_j=2^{e_{j-1}}\lambda_{j-1}-3\lambda_j\). Positions, including positions counted in periodic words, are residues modulo \(K\).

### 2. The lattice and the forcing bounds (32–69)

**32–54 are correct.** Iterating \(Lz=y\) for \(t\ge0\) gives \(2^{E(i,i+t)}z_{i+t}=3^tz_i+\sum_{d=0}^{t-1}3^{t-1-d}2^{E(i,i+d)}y_{i+d}\). At \(t=K\) the left endpoint returns. Hence \(H=\Delta L^{-1}\) has entries \(H_{ij}=3^{K-1-d}2^{E(i,i+d)}\), \(d=(j-i)\bmod K\) in \(0,\ldots,K-1\). All are positive, and \(L^{-1}\mathbf1=n\). The diagonal and cyclic-shift determinant terms give \(\det L=(-1)^{K+1}\Delta\), also true for the single entry at \(K=1\). Thus \(\mathbb Z^K\subseteq\Lambda\subseteq\Delta^{-1}\mathbb Z^K\), the quotient has order \(\Delta\), and \(\sum\lambda=n\cdot m=r\cdot m/\Delta\).

For \(U=\Delta\lambda\), \(3U_j\equiv2^{e_{j-1}}U_{j-1}\pmod\Delta\). One integral coordinate forces all coordinates integral, which is impossible for a witness. Every witness therefore has every entry strictly between 0 and 1. Setting \(v_i=2^{E_i}3^{-i}\bmod\Delta\), the unique representative in the half-open cube is
\[
 h_i(t)=(t v_i\bmod\Delta)/\Delta,\qquad 0\le t<\Delta.
\]
Use least nonnegative residues. The parameter is \(t=U_0\bmod\Delta\). The congruences give injectivity on classes and the closing row follows from \(2^A\equiv3^K\). This also constructs every class. A nonnegative representative differs from \(h(t)\) by a nonnegative integer vector. The witness test is exactly \(t\ne0\) and \(J(t)=\sum_i h_i(t)<1\).

**56–69 need two qualifications.** For \(m_j<0\), \(|m_j|<3\lambda_j\), giving total negative mass at most 2. For \(m_j>0\), \(m_j<2^{e_{j-1}}\lambda_{j-1}\), giving \(m_j\le2^{e_{j-1}}-1\) and, by summing over distinct predecessors, \(\sum_{m_j>0}m_j2^{-e_{j-1}}<1\). These bounds are correct. The parenthesis at 60 omits the zero negative part. For \(w=(3)\), \(L=(5)\) and \(\lambda=1/5\) has \(m=1\). Include zero alongside \(\mathbf b_i,2\mathbf b_i,\mathbf b_i+\mathbf b_j\) for \(i\ne j\). At 63–65, for each \(m\in\mathbb Z^K\), \(L^{-T}m\) is a witness exactly if it is nonnegative and \(0<r\cdot m<\Delta\). Invertibility gives the bijection with the admissible forcings, with the nonzero-class restriction from 49–50 on its class side. A nonzero \(m\ge0\) gives height at least \(\min n_i\), attained by a unit vector there. On \(q=1\) every height is an integer.

### 3. State identities (71–83)

**72–81 are correct.** For a window of length \(s\), let \(R=\sum_{d=0}^{s-1}3^{s-1-d}2^{E(a,a+d)}\). The affine map is \((3^sx+R)/2^{E(a,a+s)}\). Its constant term lies between zero and \(\sum_{h=1}^s3^{h-1}/2^h=(3/2)^s-1\), since the last \(h\) letters sum to at least \(h\). Multiplying the edges gives
\[
 X(a,b)=\log_2(n_a/n_b)+\sum_{a\le i<b}\log_2(1+1/(3n_i)).
\]
The full sum is \(\epsilon\). For \(K\ge2\) each summand is strictly smaller, so \(n_i>1/(3u)\). On lengths at most \(K\), the partial sum is between 0 and \(\epsilon\). Hence \(\delta_-\le\log_2(n_{\max}/n_{\min})\) and \(\delta_+\le\log_2(n_{\max}/n_{\min})+\epsilon\). Length one gives \(e_{\max}-\alpha\le\delta_+\).

Dividing the rotation sum by \(\Delta\) gives \(n_k=(3u)^{-1}\sum_{d=0}^{K-1}F(k,k+d)\). Bounding the terms gives \(K2^{-\delta_-}/(3u)\le n_k\le K2^{\delta_+}/(3u)\) and the spread bound in 80. Using \(E(k,k+d)\ge d\) gives \(r_k\ge\sum_{d=0}^{K-1}3^{K-1-d}2^d=3^K-2^K\). Line 82 is correct on the qualified premise in finding 11.

### 4. Result 1 as it may be filed (194–201, 231)

For every \(w\in\{1,2\}^K\) with \(\Delta>0\), primitive or otherwise, every \(n_i\ge1\). If \(K\ge3\), put \(I=\{r\bmod K:(e_r,e_{r+1})=(1,2),\ n_r<3\}\). All witnesses, each exactly once, are
\[
 \lambda=L^{-T}(\mathbf b_{r+2}-\mathbf b_r),\qquad r\in I.
\]
Consequently \(B(w)\) holds exactly when \(I\ne\varnothing\), and \(\#\{1\le t<\Delta:J(t)<1\}=|I|\). For \(K=1,2\) there is no witness. In particular, at every length, if all states are at least 3 then \(B(w)\) fails.

**194–197 are correct.** If all states were below 1, the product of \(1+1/(3n_i)\) would exceed \((4/3)^K\), forcing \(2^A>4^K\) although \(A\le2K\). From any \(n_i\ge1\) the next state is at least \((3+1)/4=1\). This propagates through all positions.

### 5. Necessity in B7.2 (202–223)

- **202–206, correct.** Let \(\sigma_j=\sum_{e_i=j}\lambda_i\) for \(j=1,2\). Cyclic reindexing gives the integer \(\sum m_i=\sum(2^{e_i}-3)\lambda_i=\sigma_2-\sigma_1\). Its absolute value is at most \(\sigma_1+\sigma_2<1\). Thus both masses equal some \(\sigma<1/2\).
- **207–212, correct.** A drop after a 1 requires \(\lambda_{j-1}>1/2\). After a 2 it requires \(m_j/4<\lambda_{j-1}\le\sigma<1/2\), hence \(m_j=1\). The weak middle inequality suffices at 208. For \(K\ge3\) there are at least two 2s since \(2^{K+1}<3^K\), so strictness there also follows from positive coordinates. Two drops cost more than \(1/2\) in distinct letter-2 coordinates. Since \(m\ne0\) has sum zero, there is exactly one drop \(d\) and one rise \(r\), with \(m=\mathbf b_d-\mathbf b_r\), \(\lambda_{d-1}>1/4\) and \(\lambda_r>1/3\).
- **213–215, correct.** If \(e_r=2\) and \(r\ne d-1\), the two coordinates cost more than \(7/12\) in \(\sigma_2\). If \(r=d-1\), the witness height is \(n_{r+1}-n_r=(1-n_r)/4\le0\). Both cases are impossible.
- **216–223, correct including wraparound.** Now \(e_r=1\), so \(d\notin\{r,r+1\}\). The unforced \(r+1\) has \(\lambda_{r+1}=2\lambda_r/3>2/9\). If \(d=r+2\), its preceding letter is 2. This exhausts \(K=3\). Otherwise \(K\ge4\). A 1 at \(r+1\) would cost more than \(5/9\) with \(r\). A 2 there leaves \(\lambda_{d-1}<1/2-2/9=5/18\), since \(r+1\ne d-1\). The unforced \(r+2\) then has \(\lambda_{r+2}=8\lambda_r/9>8/27\). If \(r+2=d-1\) this exceeds \(5/18\) by at least \(1/54\). This is the only outstanding case when \(K=4\). Otherwise a 1 at \(r+2\) costs more than \(17/27\) with \(r\), and a 2 costs more than \(14/27\) with \(r+1\). Both exceed \(1/2\).

### 6. Sufficiency, short words and the repair (224–231, 248–252)

**224–228 are correct.** At a \(1,2\) pair, \(n_{r+2}=(9n_r+5)/8\), so the height is \((n_r+5)/8\), positive and below 1 exactly for \(n_r<3\). To check all coordinates, rotate \(r\) to zero. For \(2\le i\le K-1\), \(H_{2i}/H_{0i}=9/8\), since two steps and exponent sum 3 are removed. For \(i=0,1\), the distance wraps to \(K+i-2\), giving ratio \((9/8)2^A/3^K\). Both exceed 1, hence the transposed row difference is strictly positive. Distinct rises give distinct forcings and distinct witnesses in the half-open cube. **229–231 are correct.** At \(K=1,2\) the only positive-determinant words in the alphabet are \((2)\) and \((2,2)\). Their states are 1, so the integer-height obstruction settles both without using \(r+2\ne r\).

**201 is wrong as an unrestricted class count.** The zero class always has \(J(0)=0\). If \(J\) is read only on nonzero classes as in the corpus's `dual_rounding.md`, the intended count already agrees with finding 4. On the whole quotient the count is \(1+|I|\). For \((1,2,2,2)\), \(\Delta=47\), \(n_0=101/47\), and the witness is \((21,14,3,4)/47\) of height \(42/47\). Both \(t=0\) and \(t=21\) have height below 1, with only one eligible rise. Line 250 likewise identifies the *forcing* when it writes a difference of unit vectors. B7.1, the witness classification, the existence criterion and B7.3 survive.

**Independent finite check.** I scanned every nonzero \(t\) on all 647 positive-determinant necklaces through \(K=14\), including imprimitive words. The scan found 383 witnesses in 3,619,868,462 classes. One further word at each of \(K=15,16,17,18,19,20,22\) gave respectively \(1,4,0,0,0,0,0\) witnesses, including the four distinct classes on \((1,2,2,2)^4\). All 8,791,074,538 scanned classes agreed with the predicted sets of \(t\). Separately, enumerating the criterion through \(K=20\) recovered 26,367 necklaces, 6,318 holders and largest holder minimum \(2057990509/686321335\) at \(K=18\). The corpus's different control \((1,1,1,3,1,3)\) gives \(\Delta=295,\ g=5\) and least nonzero-class height \(66/59\) at \(t=27\). The B7 results extend the examples in proof-map B consistently. Its volume comparison \(1/K!\) against \(1/\Delta\) supplies no positive witness.

### 7. Result 2 as it may be filed (240–245, S51–76, S94, proof-map B)

For **every** class \(H\) of positive words with \(\Delta>0\) satisfying \(\forall w\in H,\ B(w)\), \(H\) is disjoint from the \(\{1,2\}\)-words satisfying
\[
 \forall r\bmod K,\quad (e_r,e_{r+1})=(1,2)\ \Longrightarrow\ n_r\ge3 .
\]
This includes a word with no such position, and includes rational or integral words with all states at least 3. This follows directly from finding 4, with its small-length clause.

Let \(\Omega\) be the primitive positive words other than \((2)\) with \(\Delta>0,\ \Delta\mid\rho\), modulo rotation. Let \(D=\Omega\setminus(\mathcal E\cup\mathcal F)\) for the exclusions of S56–76, and let \(D_{12}\) be its \(\{1,2\}\) sector. An integral state 1 has successor 1, since \(3+1=4\) and the successor must be odd. Thus a nontrivial integral cycle has all states odd and at least 3. It follows that \(D_{12}\cap H=\varnothing\) for every such \(H\). A proof of \(D_{12}\subseteq H\), or of \(B(w)\) for all \(w\in D_{12}\), must therefore establish \(D_{12}=\varnothing\). This is the precise coverage obligation in 243–245. It can be discharged within an argument. Neither B7.2 nor the implication \(w\in H\Rightarrow B(w)\) discharges it.

This agrees with proof-map B and its exact integral domain. The result concerns a nonnegative dual vector of height strictly between zero and one. A prohibition on all lattice arguments would exceed it. Indeed the whole lattice detects integrality by the condition that every sum is integral, since the sums for \(m=\mathbf b_i\) are \(n_i\). Whether the held exclusions cover this integral sector remains open. L526, the assertion that every positive periodic point of the shortcut map belongs to \(\{1,2\}\), also remains open. Lines 246–247 are outside this verdict.

### 8. C2 and the filed C10(b) certificate (361–369, 481–487)

**361–369 are correct.** On rationals of odd denominator, \(T(x)=x/2\) on even inputs and \((3x+1)/2\) on odd inputs. A nonempty binary word of length \(N\) with \(k\) ones has affine slope \(3^k/2^N\ne1\) and a unique rational fixed point of odd denominator. Moving its first branch to the end sends that fixed point to the next rotation's fixed point. The inverse branch writes the current point as \(2y\) or \((2y-1)/3\), of the specified parity. Thus the itinerary of the fixed point of a binary word \(V\) is \(V^\infty\). For two such rationals with different parities the 2-adic valuation of their difference is zero. Each common branch reduces that valuation by one. Hence it equals the length of the common itinerary prefix, with infinity exactly at equality.

In exponent notation the binary word is the concatenation of \(1\,0^{e_i-1}\). Also \(v_2(3n_i+1)=e_i\) by the edge identity and oddness of \(n_{i+1}\) in the odd-denominator ring. Equal states thus determine equal future exponents indefinitely. At distinct residues modulo \(K\) that would give a rotational symmetry of \(w\). **Primitive words have pairwise distinct states**, including at the two endpoints of equal windows.

**481–487 are correct.** For every primitive positive \(w\) with \(\Delta>0\), every integer \(n\ge0\), and all distinct residues \(i,j\bmod K\) with \(W(i,i+n)=W(j,j+n)\), put \(b=E(i,i+n)\) and \(x=r_{i+n}-r_{j+n}\). Then
\[
 2^b x=3^n(r_i-r_j),\qquad
 0<N=\operatorname{sf}_6(x)\le\frac{\Delta|n_{i+n}-n_{j+n}|}{2\,3^n},\qquad g\mid N.
\]
Here \(\operatorname{sf}_6(x)\) removes every factor 2 and 3 from \(|x|\). Subtract the two affine maps to obtain the identity. The terminal difference of odd numerators is even, and \(3^n\mid x\) because \(3\nmid2^b\). Dividing by \(\Delta\) preserves both valuations. This proves the claimed bounds \(|n_{i+n}-n_{j+n}|_2\le1/2\) and \(|n_{i+n}-n_{j+n}|_3\le3^{-n}\), with \(|p|_p=1/p\). In the source's height notation, multiplying the absolute value and the two local absolute values by the corresponding factors for \(\Delta\) multiplies the height by exactly \(\Delta\). Distinctness gives \(x\ne0\), and \(g\mid x,\ \gcd(g,6)=1\) give \(g\mid N\). A terminal state gap \(<2\,3^n\) therefore implies \(g<\Delta\). This includes overlap and \(n=0\). Equal windows of length at least \(K\) at distinct residues are impossible for a primitive word. Both valuation bounds are attained on \(w=(1,2,2)\) at starts 1 and 2 with \(n=1\), where \(|x|=6\).

### 9. Filed C10(c) and the held repeated-factor statements (488–492, sketch class 10, proof-map “Common held consumers”)

For the same primitive positive \(w,\Delta>0\), any \(n\ge0\) integral, and any upper bound \(F\ge p_w(n)\) on the number of distinct length-\(n\) cyclic exponent windows, put \(S=\max_i n_i-\min_i n_i\). Then
\[
 S<2\,3^n(K/F-1)\quad\Longrightarrow\quad g<\Delta,\qquad
 S\le\frac{K(2^{\delta_+}-2^{-\delta_-})}{3u}.
\]
**488–492 are correct with the inherited hypotheses.** The strict premise forces \(F<K\). Some window occurs \(m\ge\lceil K/F\rceil\ge2\) times. Sort its distinct terminal states. The least of the \(m-1\) adjacent gaps is at most \(S/(m-1)<2\,3^n\). Apply finding 8. At \(n=0\) one may use \(F=1\), giving \(S<2(K-1)\). Primitivity matters here. For \((2,2)\), \(S=0\) and \(g=\Delta=7\).

The texts agree on the identity. On a repeated proper nonempty factor the sketch uses the signed integer
\[
 T_*=\frac{r_i-r_j}{2^{b+1}}=\frac{x}{2\,3^n},\qquad g\mid T_* .
\]
Thus its \(|T_*|<\Delta\) is exactly the raw terminal-gap test of C10(b). Stripping gives \(N=\operatorname{sf}_6(T_*)\), which can be smaller. For \((1,1,1,2,3)\), starts 0 and 1 at length 1 give \(\Delta=13,\ |x|=180,\ |T_*|=30,\ N=5\). Class 10 also records separate sufficient conditions for obtaining a useful repeat.

The spread thresholds **differ**. With actual \(p=p_w(n)<K\), the sketch and the map's second row use \(2\,3^n(\lceil K/p\rceil-1)\). This is at least the judge's threshold and strictly larger for \(F=p\) when \(p\nmid K\). A loose upper bound \(F\) can lose more. For \(w=(1,1,2,3)\), \(n=1,\ p=3,\ K=4\) and \(r=(73,133,223,179)\), \(\Delta=47\). The spread \(150/47\) passes the held cutoff 6 and fails the printed cutoff 2. The descriptions in section 6.3 of the assignment, which the repository does not hold, agree in substance about the consumer but identifying the bounds as equal would be incorrect.

### 10. Result 3 as it may be filed, and the factor count (494–503)

Along with C10(b,c) in findings 8–9, the following may be stated on qualified L328. For **every primitive** word \(w\) of positive integers with \(\Delta>0\), if
\[
 K\ge K_0=2\cdot5280^{14}
 \quad\text{and}\quad |X(i,i+s)|\le21/20
 \quad\text{for every }i\bmod K,\ 1\le s\le K-1,
\]
then \(g<\Delta\), equivalently \(\Delta\nmid\rho\). In fact the proof supplies two matching windows with a strict small-integer certificate from finding 8. The independent arithmetic below confirms the threshold.

**497–498 are correct.** Length one is available and \(\alpha-21/20>0,\ \alpha+21/20<3\), so the letters are 1 or 2. In the state sum of finding 3 only lengths \(0,\ldots,K-1\) occur. The empty factor contributes 1. Termwise bounds give \(S\le K(2^{21/20}-2^{-21/20})/(3u)\) directly. The definitions of \(\delta_\pm\) include length \(K\), but no bound on that window is needed here.

**499–502 are correct.** Define \(F(n)\) for \(n\ge0\) to count linear \(\{1,2\}\)-words of length \(n\) whose prefix heights \(H_t=E_t-t\alpha\), \(0\le t\le n\), have range at most \(21/20\). Every linear subwindow excess is a difference of two prefix heights. The absolute difference of the extreme heights occurs on a subwindow in one time order or the other. Thus the range test is equivalent to testing all internal windows. A length-\(n\le K-1\) cyclic factor of \(w\), read linearly, satisfies it. Splitting after \(a\) letters gives an injection into the Cartesian product of the admissible prefixes and suffixes, so \(F(a+b)\le F(a)F(b)\) for all \(a,b\ge0\).

I counted by fixing the unique index \(j\) of the minimum, unique since \(\log_2 3\) is irrational. At \(t\), relative to the integer prefix at \(j\), the allowed integers \(h\) satisfy \(0\le h-(t-j)\alpha\le21/20\), with \(h=0\) at \(j\). Count paths between these lists by increments 1 and 2, then sum over \(j=0,\ldots,n\). Each path reconstructs exactly one word by differences. This differs from the judge's recursion on the distances to running extrema. A second count directly generated the words through length 121, pruning a prefix only upon finding a forbidden suffix. All comparisons were integer power comparisons or exact fractions.

| \(n\) | 0 | 10 | 20 | 40 | 120 | 121 | 240 |
|---|---:|---:|---:|---:|---:|---:|---:|
| \(F(n)\) | 1 | 11 | 30 | 116 | 5,280 | 5,552 | 880,640 |

### 11. The outside premise and the constant (82, 496, 498, 504)

**The implication from L328 is correct.** Rhin's 1987 Proposition, p. 160, display (7), as held in `library/rhin_1987_pade_effective_measures/proposition.md`, states that for rational integers \(u_0,u_1,u_2\), with \(H=\max(|u_1|,|u_2|)\ge2\),
\[
 |u_0+u_1\ln2+u_2\ln3|\ge H^{-133/10}.
\]
The logarithms are natural and \(u_0\) is unrestricted. The companion exponent 7.616 has an effectively calculable, unspecified threshold \(H_0\) and is unused. The library records “claims checked, proof not verified”. Rhin's underlying computation for (7) has not been reverified.

L328 gives \(|\alpha-p/q|>1/(360q^{143/10})\) for **all integers \(p\)** and **all integers \(q\ge1\)**. In its proof, outside \(79/50<p/q<8/5\), the distance is \(>1/205\), by \(3^{2050}>2^{3249}\), \(3^{205}<2^{327}\) and the two endpoint margins \(1/205\). This includes \(q=1\). Inside the window \((u_0,u_1,u_2)=(0,-p,q)\) has \(H=p>q\ge1\), hence \(H\ge2\). Dividing the published bound by \(q\ln2\), using \(p<(8/5)q\) and \((8/5)^{133}(\ln2)^{10}<360^{10}\), gives the strict L328 inequality. The program verifies the power and logarithm brackets. L328 is proved at tier 1 for this derivation from Rhin's published input.

Use \(p=A,q=K\), allowed regardless of \(\gcd(A,K)\). Positivity of \(\Delta\) fixes the sign. Multiplication by \(K\) gives \(\epsilon>1/(360K^{133/10})\), and \(u\ge\epsilon\ln2\) gives \(1/(3u)<(120/\ln2)K^{133/10}<173.13K^{133/10}\). In 504 the actual constant \(C=(2^{21/20}-2^{-21/20})120/\ln2\) lies between 274.844083 and 274.844085. The printed 274.868047 is a rounded **upper bound**. In fact \(2^{21/20}<2.0706,\ 2^{-21/20}>0.4829\) by twentieth powers, and \(\ln2>\sum_{j=1}^{20}1/(j2^j)\) by the positive logarithm series. These give \(C<C_{\rm up}=290669000795357184/1057485596201975<275\).

### 12. All periods at the threshold (502–507)

For every integer \(K\ge K_0\) there is a unique \(m\ge14\) with \(2\cdot5280^m\le K<2\cdot5280^{m+1}\). Set \(n=120m\). Then \(n<K\), since \(120m<2\cdot5280^m\) at 14 and \(5280m>m+1\) thereafter. Thus \(n\le K-1\) and \(F(n)\le5280^m\le K/2\). Since \(2(K/F(n)-1)\ge K/F(n)\), the sufficient inequality \(3^n/F(n)>CK^{133/10}\) makes the actual spread strictly smaller than the C10(c) cutoff.

**503–507 are correct.** Raise the sufficient worst-case comparison to the tenth power. The two integers are
\[
 3^{1200m}\quad\hbox{and}\quad 275^{10}5280^{10m}(2\cdot5280^{m+1})^{133}.
\]
Their respective bit lengths are 24,726 and 24,848 at \(m=13\), then 26,628 and 26,617 at \(m=14\). Thus this particular test fails at 13 and passes at 14. The ratio grows by \(3^{1200}/5280^{143}>1\) at each step, with bit lengths 1,902 and 1,769. Line 506's factors \(3^{120}/5280\) and \(5280^{13.3}\) refer to the inequality after division by \(5280^m\). This covers every interval endpoint, including \(K_0=26176098192840802563322058214808014028800000000000000\). Only the sufficient comparison has been shown to start at \(m=14\).

### 13. What C11 adds on the integral domain (77–78, 495–496, line 8, L2170)

**Yes, L2170 already excludes the integral sector from \(K=2^{36}\) onward on the same published premise.** Take a largest state and go forward to a smallest one. If they differ this is a window of length \(1,\ldots,K-1\). Finding 3 gives its excess as \(\log_2(n_{\max}/n_{\min})\) plus a strictly positive sum. Consequently \(n_{\max}/n_{\min}<2^{21/20}<209/100\). For equal states the ratio is 1. The direction of this window matters.

L2170 (proved, tier 0, consuming qualified L328) states that for \(K\ge2\), distinct positive odd integers \(y_i\), \(y_K=y_0\), and positive integer \(e_i\) with \(3y_i+1=2^{e_i}y_{i+1}\), a ratio \(\max y_i/\min y_i\le209/100\) implies \(K<2^{36}\). If \(g=\Delta\) the states satisfy every one of these hypotheses, with distinctness from primitivity. Since \(2^{36}<K_0\), C11's nonintegrality conclusion already follows. C11 supplies a direct repeated-factor certificate for rational words in the strip and an independent count. Line 8, read literally as denying a sector exclusion, conflicts with 495–496. The corpus may exclude integral cycle words in the stated sector on the qualified premise. Neither unrestricted L526 nor a smaller-period exclusion follows from the displayed C11 threshold itself.

### 14. A word above \(K_0\) outside all three shapes (495–496, L411, L1093, L1094)

Use the following integers, writing \(P,Q\) for the cell parameters to distinguish them from the reduced state denominator.
\[
\begin{aligned}
 P&=150698572731878288232467542102014409941124403868859178,\\
 Q&=95080213357294323768489401787790727620245610958820049.
\end{aligned}
\]
Let \(M=\{Q-6,Q-4,Q-2\}\), \(f(x)=\mathbf1_M(x)\) on residues \(0,\ldots,Q-1\), and set \(E_i=\lfloor Pi/Q\rfloor+f(Pi\bmod Q)\), \(e_i=E_{i+1}-E_i\). This specifies every letter. The exact checks give \(\gcd(P,Q)=1,\ Q\ge K_0,\ Q<P<2Q,\ 0<\eta=P-Q\alpha<1/Q\). To certify the last comparison, the program encloses \(\ln2,\ln3\) using 245 terms of \(2\sum_{j\ge0}z^{2j+1}/(2j+1)\), \(z=(k-1)/(k+1)\) for \(\ln k\). Its tail is bounded by the first omitted term divided by \(1-z^2\).

Here \(K=Q,A=P\). The heights \(E_i-iP/Q\) lie in \([-(Q-1)/Q,6/Q]\). Every proper window has absolute excess at most \(1+5/Q+(Q-1)\eta/Q<1+6/Q<21/20\). In particular the letters are 1 or 2. Coprimality forces primitivity, since a proper power would divide both totals by its repetition count. We have \(\Delta>0\), and \(\Delta>1\) also follows modulo 8.

**L411.** For lower Christoffel words \(u,v\) of Farey determinant of absolute value 1, with \(D(u),D(v)\) of the same sign and \(|D(u)D(v)|\ge2\), it gives \(\gcd(\rho_c(z),D(z))\le|D(z)|/2\) for \(z=u^mv^n,\ m,n\ge1,\ c=\pm1\), excluding every rotation as an integer cycle word. Here \(D(u)=2^N-3^b\) for binary length \(N\) and number of ones \(b\). Even a same-sign split is impossible for this example. In such a split both errors \(N-b\alpha\) must be positive because their positive-multiplicity sum is \(\eta>0\). Each is strictly smaller than \(\eta\) and \(0\le b\le Q\). Then \(QN-bP=Q(N-b\alpha)-b\eta\) is an integer strictly between \(-1\) and 1. Coprimality forces \((N,b)=(0,0)\) or \((P,Q)\), and neither has error strictly between 0 and \(\eta\). Rotation does not affect the argument.

**L1093 and L1094.** Both require a coprime cell \(K<A<2K\) and prefixes \(C_i+b_0-b_i\), \(C_i=\lfloor Ai/K\rfloor,\ b_i\in\{0,1\}\), starting at 0, strictly increasing and ending below \(A\) at \(K-1\). The high level \(b_i=0\), indexed by \(Ai\bmod K\), must be nonempty and proper. L1093 needs one cyclic interval and \(|\Delta|>1\). L1094 allows at most two components and needs \(\Delta>1\). Both conclude \(\Delta\nmid\sum_{i=0}^{K-1}3^{K-1-i}2^{C_i+b_0-b_i}\), also after rotation.

At a cut \(t\), put \(c=Pt\bmod Q,\ y=P(t+i)\bmod Q\). The rotated prefix minus \(C_i\) is \(f(y)+\mathbf1_{y<c}-f(c)\), by the carry in the sum of two residues. If \(c>Q-6\), the first two terms take values 2 at \(Q-6\) and 0 at \(Q-1\), precluding binary levels. If \(c\le Q-6\), the high set before translating residues is \(M\cup[0,c)\). Its three marked points remain separated by the gaps at \(Q-5,Q-3,Q-1\). Translation to \(Pi\bmod Q\) preserves component count. This rules out both shapes at every rotation. At the smaller analogue \((P,Q)=(485,306)\), direct inspection of every proper window and every cut gave two cuts with three components, 299 with four, and five without binary levels.

The construction is also unbalanced on the individual letters. For \(sP\equiv1\bmod Q,\ 1\le s<Q\), the length-\(s\) sums starting at residues \(Q-7\) and \(Q-6\) differ by 2. The sketch's class 11 concerns a literal mechanical order of specified blocks with its own mismatch bound. The three shape comparisons above do not classify all possible block parses or establish a new integral exclusion beyond L2170.

### 15. Read set, computational coverage and limits

The supplied subjects were the assignment, which the repository does not hold, the conventions and named proof ranges of `judge_proofs.txt`, and the mathematical definitions and held implications in `statement.txt`. I compared `runs.txt`, `j03_onetwo.py`, the relevant routines of `jlib.py`, both `j03_onetwo` output files, `j14_complexity_exact.py` and `j18_sector_K0.py` with their output files. All computations used for this report are in the independent programs below. The class scan tests \(t=1,\ldots,\Delta-1\) directly. It may stop adding coordinates of a class once their nonnegative integer sum reaches \(\Delta\). The cutoff never skips a class. The zero class is handled explicitly in finding 6.

In the corpus on `main` I used `docs/verification.md`, the named sections of `whole_conductor_sketch.md`, `whole_conductor_proof_map.md` and `routes/additive_rotation_support/dual_rounding.md` under `wiki/research/spine_potential/no_nontrivial_t_cycles_l526/`. I used the `_index.md` statement fields of L328 in `wiki/theory/g1_tower/`, L526 in `wiki/theory/spine_potential/`, and L411, L1093, L1094 and L2170 in `wiki/theory/g0_cycles/`. I consulted `_proof.md` for the L328 derivation, the L2170 strip argument and the L1093–1094 level conventions, and the library Proposition in finding 11. The shape comparison uses only the hypotheses of L411 and L1093–1094.

The programs check determinant signs, inverse rows, state recurrences, affine constants, product and spread bounds, binary itineraries and common-prefix valuations. The main repeated-window run checks 190,461 matching pairs counted over lengths and words, including a 127-letter word with exponents up to 4. Explicit cases also test the strict inequalities in findings 8–9. At large \(P,Q\) the shape example is verified by its formula and exact logarithm brackets. The 306-letter instance is expanded.

**Limits.** The all-class enumeration stops at the listed words. The full \(K\le20\) census outside that enumeration checks the criterion. The universal conclusions rest on the proofs. I did not audit the judge's general B11 decider, B6/B6.1 or 246–247, the calibration at 512–516, other strip widths or historical priority at 508–511, Rhin's proof or computation, or the proofs of the comparison exclusions. This report decides neither coverage of the whole residual by \(\mathcal E\cup\mathcal F\) nor L526.

### Reproduction

From the working folder, create `tmp` with `mkdir -p tmp` if needed. The programs below require a C11 compiler and Python 3.9 or later with its standard library.

**classes.c** — `TMPDIR="$PWD/tmp" cc -O3 -std=c11 classes.c -o tmp/classes`

```c
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>

static uint64_t advance(uint64_t x, uint64_t v, uint64_t d) {
    x += v;
    return x >= d ? x - d : x;
}

int main(void) {
    unsigned k;
    uint64_t d;
    while (scanf("%u %" SCNu64, &k, &d) == 2) {
        uint64_t v[64] = {0}, a = 0, b = 0, c = 0;
        if (!k || k > 64 || !d || d > UINT32_MAX) return 1;
        for (unsigned i = 0; i < k; ++i)
            if (scanf("%" SCNu64, &v[i]) != 1 || v[i] >= d) return 1;
        for (uint64_t t = 1; t < d; ++t) {
            a = advance(a, v[1], d);
            b = advance(b, v[2], d);
            c = advance(c, v[3], d);
            uint64_t sum = t + a + b + c;
            for (unsigned i = 4; i < k && sum < d; ++i)
                sum += t * v[i] % d;
            if (sum < d) printf(" %" PRIu64, t);
        }
        putchar('\n');
    }
    return 0;
}
```

**word_checks.py** — `python3 -I -B word_checks.py`

```python
from fractions import Fraction as Q
from itertools import accumulate, combinations
from math import gcd
from subprocess import run


def row(w, i):
    k = len(w)
    h = [0] * k
    power = 1
    for s in range(k):
        j = (i + s) % k
        h[j] = 3**(k-1-s) * power
        power <<= w[j]
    return h


def data(w):
    k = len(w)
    d = 2**sum(w) - 3**k
    r = [sum(row(w, 0))]
    for e in w:
        z, rem = divmod(3*r[-1] + d, 2**e)
        assert rem == 0
        r.append(z)
    assert r.pop() == r[0]
    return d, r


def residues(w, d):
    return [pow(2, s, d)*pow(3, -i, d) % d
            for i, s in enumerate(accumulate(w, initial=0)) if i < len(w)]


def positions(w, r, d):
    k = len(w)
    return [i for i in range(k) if k >= 3 and w[i] == 1
            and w[(i+1) % k] == 2 and r[i] < 3*d]


def necklaces(k):
    for b in range(k+1):
        if 2**(k+b) <= 3**k:
            continue
        for places in combinations(range(k), b):
            w = [1]*k
            for i in places:
                w[i] = 2
            if all(w <= w[i:] + w[:i] for i in range(1, k)):
                yield tuple(w)


def scan(words):
    lines, expected = [], []
    total = hits = 0
    for w in words:
        k = len(w)
        d, r = data(w)
        v = residues(w, d)
        coef = {}
        for i in positions(w, r, d):
            j = (i+2) % k
            h = [b-a for a, b in zip(row(w, i), row(w, j))]
            assert min(h) > 0 and 8*sum(h) == r[i]+5*d < 8*d
            assert h == [h[0]*x % d for x in v]
            assert sum(x for e, x in zip(w, h) if e == 1)*2 == sum(h)
            for z in range(k):
                assert (h[z-1] << w[z-1])-3*h[z] == d*((z == j)-(z == i))
            assert 3*h[i] > d and 4*h[(j-1) % k] > d
            assert h[0] not in coef
            coef[h[0]] = i
        lines.append(" ".join(map(str, [k, d, *v])))
        expected.append(set(coef))
        total += d-1
        hits += len(coef)
    out = run(["./tmp/classes"], input="\n".join(lines)+"\n", text=True,
              capture_output=True, check=True).stdout.splitlines()
    assert len(out) == len(words)
    for line, want in zip(out, expected):
        assert list(map(int, line.split())) == sorted(want)
    print("class scan", len(words), total, hits)


def factor_tests(w):
    k = len(w)
    d, r = data(w)
    g = gcd(d, r[0])
    assert g == gcd(*r) and all(gcd(z, d) == g and z % 2 for z in r)
    matrix = [[0]*k for _ in w]
    for i, e in enumerate(w):
        matrix[i][i] = -3
        matrix[i][(i+1) % k] += 2**e
    det = 1
    for j in range(k):
        det *= matrix[j][j]
        for i in range(j+1, k):
            if matrix[i][j]:
                scale = Q(matrix[i][j], matrix[j][j])
                matrix[i] = [a-scale*b for a, b in zip(matrix[i], matrix[j])]
    assert det == (-1)**(k+1)*d
    matrix = [row(w, i) for i in range(k)]
    assert list(map(sum, matrix)) == r
    ratios = []
    groups = [{} for _ in range(k)]
    for i in range(k):
        z = i
        power = three = 1
        offset = 0
        gain = Q(1)
        word = ()
        local = []
        for s in range(k+1):
            ratio = Q(power, three)
            assert ratio == Q(r[i], r[z])*gain
            assert power*r[z] == three*r[i] + offset*d
            assert Q(offset, power) <= Q(3, 2)**s - 1
            if s == k:
                assert ratio == Q(2**sum(w), 3**k)
                break
            local.append(ratio)
            groups[s].setdefault(word, []).append((i, r[z]))
            word += (w[z],)
            gain *= Q(3*r[z]+d, 3*r[z])
            offset = 3*offset + power
            power <<= w[z]
            three *= 3
            z = (z+1) % k
        assert sum(local)*3**(k-1) == r[i]
        ratios.extend(local)
        nxt = matrix[(i+1) % k]
        assert all((b << w[i])-3*a == d*(i == j)
                   for j, (a, b) in enumerate(zip(matrix[i], nxt)))
        if k >= 3 and (w[i], w[(i+1) % k]) == (1, 2):
            end = matrix[(i+2) % k]
            for j in range(k):
                ratio = Q(9, 8)
                if (j-i) % k < 2:
                    ratio *= Q(2**sum(w), 3**k)
                assert end[j] == ratio*matrix[i][j]
    assert max(r)-min(r) <= k*3**(k-1)*(max(ratios)-min(ratios))
    assert min(r) >= 3**k-2**k
    if k >= 2:
        assert min(r) > 3**(k-1)
    full = Q(2**sum(w), 3**k)
    assert min(ratios+[full]) >= Q(min(r), max(r))
    assert max(ratios+[full]) <= Q(max(r), min(r))*full
    binary = "".join("1" + "0"*(e-1) for e in w)
    numerators = []
    value = r[0]
    for bit in map(int, binary):
        assert value % 2 == bit
        numerators.append(value)
        value = (3**bit*value + bit*d)//2
    assert value == r[0]
    rotations = [binary[i:]+binary[:i] for i in range(len(binary))]
    for i, j in combinations(range(len(binary)), 2):
        x = abs(numerators[i]-numerators[j])
        if x:
            h = (x & -x).bit_length()-1
            assert rotations[i][:h] == rotations[j][:h]
            assert rotations[i][h] != rotations[j][h]
        else:
            assert rotations[i] == rotations[j]
    primitive = all(w != w[i:]+w[:i] for i in range(1, k))
    assert (len(set(r)) == k) == primitive
    if not primitive:
        return 0
    pairs = 0
    spread = max(r)-min(r)
    for s, classes in enumerate(groups):
        bound = 2*3**s
        for word, ends in classes.items():
            for (i, a), (j, b) in combinations(ends, 2):
                x = abs(a-b)
                assert x and (x << sum(word)) == 3**s*abs(r[i]-r[j])
                assert x % (g*bound) == 0
                stripped = x
                for p in (2, 3):
                    while stripped % p == 0:
                        stripped //= p
                assert stripped % g == 0 and stripped*bound <= x
                if x < bound*d:
                    assert g < d
                pairs += 1
        ends = sorted(a for _, a in max(classes.values(), key=len))
        if len(ends) > 1:
            gap = min(b-a for a, b in zip(ends, ends[1:]))
            assert gap*(len(ends)-1) <= spread
            p = len(classes)
            if spread < bound*d*((k+p-1)//p-1):
                assert gap < bound*d and g < d
    return pairs


small = []
count = holders = 0
largest = (Q(0), 0)
for k in range(1, 21):
    for w in necklaces(k):
        d, r = data(w)
        assert min(r) >= d
        count += 1
        if positions(w, r, d):
            holders += 1
            largest = max(largest, (Q(min(r), d), k))
        if k <= 14:
            small.append(w)
print("criterion census", count, holders, largest)
scan(small)
long = ["12"+"1"*4+"2"*9, "1222"*4, "1"*7+"2"*10,
        "1"*7+"2"*11, "1"*7+"2"*12, "1"*8+"2"*12, "1"*9+"2"*13]
for s in long:
    scan([tuple(map(int, s))])
control = (1, 1, 1, 3, 1, 3)
d, r = data(control)
v = residues(control, d)
print("control", d, gcd(*r), min((Q(sum(t*x % d for x in v), d), t)
                                  for t in range(1, d)))
wide = tuple(1 + (7*i+3)%4 for i in range(126)) + (4,)
for w, d, r in [((1, 2, 2), 5, [23, 37, 29]),
                ((1, 1, 2, 3), 47, [73, 133, 223, 179]),
                ((1, 1, 1, 2, 3), 13, [227, 347, 527, 797, 601])]:
    assert data(w) == (d, r)
    factor_tests(w)
assert [b-a for a, b in zip(row((1, 2, 2, 2), 0),
                            row((1, 2, 2, 2), 2))] == [21, 14, 3, 4]
print("matching pairs with multiplicity", sum(map(factor_tests, small +
      [tuple(map(int, s)) for s in long] + [control, wide])))
```

**strip_checks.py** — `python3 -I -B strip_checks.py`

```python
from fractions import Fraction as Q
from math import gcd


def direct(n):
    allowed = [set() for _ in range(n+1)]
    for s in range(1, n+1):
        z = 3**(20*s)
        allowed[s] = {h for h in range(s, 2*s+1)
                      if z <= 2**(20*h+21) and 2**(20*h) <= z*2**21}
    counts = [0]*(n+1)

    def visit(prefix):
        t = len(prefix)-1
        counts[t] += 1
        if t < n:
            for e in (1, 2):
                h = prefix[-1]+e
                if all(h-prefix[-s] in allowed[s] for s in range(1, t+2)):
                    visit(prefix + [h])

    visit([0])
    return counts


def anchored(n):
    levels = {0: [0]}
    for d in range(-n, n+1):
        if d:
            b = (3**abs(d)).bit_length()
            base = b-1 if d > 0 else -b
            z = Q(3)**(20*d)
            levels[d] = [h for h in range(base, base+3)
                         if z <= Q(2)**(20*h) <= z*2**21]
    total = 0
    for j in range(n+1):
        counts = dict.fromkeys(levels[-j], 1)
        for d in range(1-j, n-j+1):
            counts = {h: counts.get(h-1, 0)+counts.get(h-2, 0)
                      for h in levels[d]}
        total += sum(counts.values())
    return total


def log_bounds(k, terms=245):
    z = Q(k-1, k+1)
    low = sum(2*z**(2*i+1)/(2*i+1) for i in range(terms))
    tail = 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return low, low+tail


counts = direct(121)
assert all(counts[a+b] <= counts[a]*counts[b]
           for a in range(122) for b in range(122-a))
for n in (0, 10, 20, 40, 120, 121, 240):
    f = anchored(n)
    if n < len(counts):
        assert f == counts[n]
    print("F", n, f)
assert anchored(240) <= counts[120]**2

l2, h2 = log_bounds(2)
l3, h3 = log_bounds(3)
assert 2**79 < 3**50 and 3**5 < 2**8
assert 3**2050 > 2**3249 and 3**205 < 2**327
assert Q(3249, 2050)-Q(79, 50) == Q(8, 5)-Q(327, 205) == Q(1, 205)
assert 359**10 < Q(8, 5)**133*l2**10 < Q(8, 5)**133*h2**10 < 360**10
s20 = sum(Q(1, k*2**k) for k in range(1, 21))
a, b = Q(20706, 10000), Q(4829, 10000)
assert a**20 > 2**21 and b**20*2**21 < 1 and s20 < l2
cup = 120*(a-b)/s20
assert cup < 275 and 120/l2 < Q(17313, 100)
x = Q(2070529847, 10**9)
y = x+Q(1, 10**9)
assert x**20 < 2**21 < y**20 and y < Q(209, 100)
print("millionths, floors", int(10**6*120*(x-1/x)/h2),
      int(10**6*120*(y-1/y)/l2), int(10**6*cup+Q(1, 2)))
k0 = 2*5280**14
print("K0", k0)
for m in (13, 14, 15, 30):
    lhs = 3**(1200*m)
    rhs = 275**10*5280**(10*m)*(2*5280**(m+1))**133
    assert (lhs > rhs) == (m >= 14)
    assert 120*m < 2*5280**m
    print("bit lengths", m, lhs.bit_length(), rhs.bit_length())
assert 3**1200 > 5280**143 and 2**36 < k0
print("growth bits", (3**1200).bit_length(), (5280**143).bit_length())

p = 150698572731878288232467542102014409941124403868859178
q = 95080213357294323768489401787790727620245610958820049
assert q >= k0
for a, b in ((p, q), (485, 306)):
    assert gcd(a, b) == 1 and 120 < b < a < 2*b
    assert 0 < a-b*h3/l2 < a-b*l3/h2 < Q(1, b)
p, q = 485, 306
marks = {q-6, q-4, q-2}
prefix = [p*i//q + (p*i % q in marks) for i in range(2*q+1)]
arcs = []
for i in range(q):
    offsets = []
    for s in range(q):
        h = prefix[i+s]-prefix[i]
        assert 3**(20*s) <= 2**(20*h+21) and 2**(20*h) <= 2**21*3**(20*s)
        offsets.append(h-p*s//q)
    top = max(offsets)
    width = top-min(offsets)
    assert width in (1, 2)
    if width == 1:
        high = {p*s % q for s in range(q) if offsets[s] == top}
        arcs.append(sum((v-1) % q not in high for v in high))
assert all(a >= 3 for a in arcs)
print("cuts, 3 / 4 / other", arcs.count(3), arcs.count(4), q-len(arcs))
s = pow(p, -1, q)
i, j = ((r*s) % q for r in (q-7, q-6))
assert (prefix[i+s]-prefix[i])-(prefix[j+s]-prefix[j]) == 2
```
