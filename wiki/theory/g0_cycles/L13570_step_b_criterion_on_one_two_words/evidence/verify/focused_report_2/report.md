---
name: theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/focused_report_2/report
title: "A further reader's report on five repaired statements, the count of classes for step B among them"
desc: |
  Focused report of a further reader, examined 2026-12-05, on five
  statements that a first reading had prepared for filing. Its section
  5 concerns this claim: the criterion for step B on words of 1s and
  2s stands as repaired, with the count on nonzero classes; the proof
  is derived again line by line and tested on every class of every
  admissible word up to length 7 and of five longer words. Sections 1
  to 4 concern results filed elsewhere. With one program. The report
  asserts no tier.
tags: []
sources: []
created: 2026-12-05T09:49:47Z
updated: 2026-12-05T09:49:47Z
---

# A further reader's report on five repaired statements, the count of classes for step B among them

***

VERDICT: STANDS STANDS STANDS STANDS STANDS

Second referee, GPT-6. Examined 2026-12-05 UTC. Focused report under `docs/verification.md`. No tier.

The five verdicts concern the first reader’s **statements for filing**. The sources are the assignment, which the repository does not hold, and, among the texts supplied with it, `first_reader_phase_bound.md` (R1), `first_reader_dual_cone.md` (R2), `phase_bound/judge_proofs.txt` (P), `phase_bound/statement.txt` (PS), `g0_dual_cone/judge_proofs.txt` (G) and `g0_dual_cone/statement.txt` (GS). Line references below identify the passages reviewed.

**Conventions for findings 1–4.** For integers \(A\ge1,\ 0\le K\le A\), take all \(N=\binom AK\) binary words \(W(A,K)\), repetitions included, with \(b_0\) applied first. Put
\[
 S(w)=\sum_{i:b_i=1}2^i3^{\sum_{i<j<A}b_j},\qquad
 \Delta=2^A-3^K,\quad D=|\Delta|,\quad
 c(M)=\#\{w\in W(A,K):M\mid S(w)\},\quad H=c(D).
\]
Here \(M\) in \(c(M)\) is a positive integer. Write \(\widehat\mu(t)=N^{-1}\sum_w\exp(2\pi i tS(w))\), \(R=\sum_{h=1}^{D-1}\widehat\mu(h/D)\), \(\kappa=\log_3 2\), and \(h(p)=-p\log_2p-(1-p)\log_2(1-p)\), with \(h(0)=h(1)=0\). The strip is \(4/7<K/A<\kappa\). An even cell has even \(A\). The positive depth condition is \(\Delta\ge2^{A-1}\). For odd \(c\), \(T_c(y)=y/2\) for even \(y\) and \((3y+c)/2\) for odd \(y\). Write \(T=T_1,\ T'=T_{-1}\).

## 1. Phase equivalences — R1 15–39, P 18–105, PS 69–90

**(a) Stands. Statement for filing.** For each choice of real \(C\ge0,\ d\ge0,\ 0\le\eta\le\gamma=1-h(4/7)\) and integer \(A_s\ge1\), the following five assertions are equivalent.

1. For every integer \(x\ge1\), if there is an integer \(p\ge1\) with \(T^p(x)=x\), then \(x\in\{1,2\}\) (L526).
2. \(H=0\) in every strip cell.
3. \(1+R\le C(A+K)^d2^{\eta A}\) in every strip cell with \(A\ge A_s\).
4. The same bound holds in every even strip cell with \(A\ge A_s\) and \(\Delta\ge2^{A-1}\).
5. There exist an integer \(A_1\ge1\) and a real polynomial \(P(A,K)\), nonnegative on the strip tail \(A\ge A_1\), such that \(1+R\le P(A,K)\) throughout that tail.

Also, fix **any** integer \(A_1\ge1\) and any real-valued function \(P\) nonnegative on that strip tail. If for **each** integer strip base \((a,k)\)
\[
 \lim_{r\to\infty,\ r\in\mathbb Z_{\ge1}}
 \frac{\log_2\max(1,P(ra,rk))}{ra}=0,
\]
then its prescribed bound on the whole tail is equivalent to L526. Only \(ra\ge A_1\) enters the limit. The cutoff for the bound is common to all cells. The convergence need not be uniform in the base. Existence of one such function and cutoff is equivalent as well.

**(b) Yes, with a distinction at P 88.** The judge’s strict range is valid. The first reader extends it. P 104–105 is wrong in declaring \(C=0\) impossible, and P 94–95 leaves the function’s domain, zeros and ray quantifiers loose.

**R1 29–33, correct with the stated qualification to P 52.** Appending 0 preserves \(S\), and appending 1 gives \(3S+2^A\). Thus \(2^AF_w(x)=3^Kx+S(w)\). Splitting at \(uv\) gives \(S(uv)=3^{|v|_1}S(u)+2^{|u|}S(v)\), with the identical identity for signed \(\Delta\). Moving a prefix \(u\) of length \(i\) to the end gives \(2^i S(vu)=3^{|u|_1}S(uv)+S(u)\Delta\). At \(i=1\) this is \(2S(\operatorname{rot} w)=3^{b_0}S(w)+b_0\Delta\). For \(K\ge1\), \(D\) is prime to 6, so the gcd and closure survive rotation. The integers \(S(\operatorname{rot}^i w)/\Delta\), \(0\le i<A\), obey the branches cyclically. Integrality of the successor forces parity \(b_i\). They are positive for \(\Delta>0\), and their negatives follow \(T'\) for \(\Delta<0\). Conversely the fixed-point equation gives the divisibility. At fixed shape the first bit is \(S\bmod2\), and the suffix carry is \((S-b_0 3^{K-b_0})/2\). This proves injectivity. A cycle of least period \(p\mid A\) contributes exactly \(p\) starting words whenever its traversal has weight \(K\).

For \(Q=2^a,\ B=3^k,\ r\ge1\) integral, concatenation multiplies both \(S\) and \(\Delta\) by \(\Phi_r=\sum_{i=0}^{r-1}Q^iB^{r-1-i}=(Q^r-B^r)/(Q-B)>0\) on repetition. P 52’s assertion \(3\nmid\Phi_r\) requires \(k\ge1\), as \(w=0,\ r=2\) gives 3. For \(u=(Q-B)/Q\in(0,1)\), \((1-u)^{-r}=(1+u/(1-u))^r\ge1+ru/(1-u)\ge1+ru\), so \(r\ge Q/(Q-B)\) suffices for depth. At \(p=K/A\in(0,1)\) the ratio of consecutive binomial masses is \((A-j)p/((j+1)(1-p))\). It crosses 1 between \(j=K-1\) and \(j=K\). The largest mass \(N2^{-Ah(p)}\) lies between \(1/(A+1)\) and 1. The endpoint entropy inequalities hold directly. Finite geometric summation gives \(1+R=DH/N\), the subgroup sum \(qc(q)/N\) for \(q\mid D\), and, on differences, \(\sum_{h\bmod D}|\widehat\mu(h/D)|^2=D\sum_{z\bmod D}\#\{w:S(w)\equiv z\}^2/N^2\). These formulas include \(D=1\).

**R1 35–39, correct.** On a nontrivial positive cycle of shape \((a,k)\), some step is odd since repeated halving cannot close. Every odd point is at least 3. Telescoping gives \(1<2^a/3^k=\prod_{\rm odd}(1+1/(3x))\le(10/9)^k\). Since \(10^4<2^7 3^4\), \(4/7<k/a<\kappa\). The trivial cycle has density \(1/2\). This proves the vanishing implication. The integer comparisons \(7^{700}<2^{1493}3^{300}\) and \(7^{476}<2^{1013}3^{204}\) give \(h(4/7)<693/700\) and \(h(4/7)<469/476=67/68\). Entropy decreases strictly above \(1/2\). Hence on a deep strip cell \(D/N>2^{\gamma A-1}\).

For the converse, fix the putative cycle’s word \(w\), density \(\rho=k/a\), and \(\Delta_0=2^a-3^k\). At every even \(r\ge2^a/\Delta_0\) beyond the cutoff, \(w^r\) closes and \(1+R\ge2^{(1-h(\rho))ra-1}\). Even at \(\eta=\gamma\) the gap \(g=1-h(\rho)-\eta\) is strictly positive. Then \(2^{gra-1}>C2^d(ra)^d\) eventually. For \(C=0\) a single such closing word suffices. On this same ray a function satisfying the limit is eventually at most \(2^{(1-h(\rho))ra/2}\). Every fixed polynomial in assertion 5 meets the ray test. Vanishing gives all the forward bounds, including \(P=1\) for existence. This proof also works for every real \(\eta<0\). For \(C<0\) the inequality fails even at zero count on a nonempty tail, for example along even repetitions of \((5,3)\). A prescribed negative value on the required tail likewise precludes the bound.

The ray condition is **sufficient only**. For example set \(P=0\) on even lengths and \(P=2^A\) on odd lengths. Its bound is equivalent to L526 by even repetition, but the limit fails on the \((5,3)\) ray. There is no optimal exponent or unconditional phase estimate established here. The L526 card’s statement and `balanced_phase_exclusion/repetition_consumer.md` (7)–(11) and `argument_map.md` agree on the common range of (8). The exact test at \((50010,30006)\) gives \(2^{A-1}/N>7(A+K)^3 2^{\gamma A}\). This tests the size of an atom without assuming that the cell closes.

## 2. Cofactor fence — R1 58–80, P 266–286, 293–310, 317–318

**(a) Stands. Statement for filing.** For all integers \(a\ge1,\ 0\le k\le a,\ \Delta_0=2^a-3^k>0,\ r\ge1\), put \(A=ra,\ K=rk,\ \Delta_r=2^A-3^K,\ q_r=\Delta_r/\Delta_0\). Every \(v\in W(a,k)\) has \(q_r\mid S(v^r)\). Thus \(c(q_r)\ge\binom ak\) and
\[
 q_rc(q_r)/N=\sum_{j=0}^{q_r-1}\widehat\mu(j\Delta_0/\Delta_r).
\]
For each odd integer \(e\ge1\) prime to 3 with \(e\mid\Delta_0\), take any set of \(H_0\ge0\) distinct base words of positive \(T_e\)-cycles through points coprime to \(e\). Then \(M_r=\Delta_r/e\) satisfies \(c(M_r)\ge H_0\), and if \(\Delta_r\ge2^{A-1}\),
\[
 M_rc(M_r)/N\ge (H_0/(2e))\,2^{(1-h(k/a))A}.
\]
For every real \(C>0,\ d\ge0,\ \eta<1-h(3/5)\) and integer starting length \(A_s\ge1\), there is an \(r_0\) such that **every even integer** \(r\ge r_0\) gives a deep strip cell \((5r,3r)\) with \(5r\ge A_s\) and
\[
 M c(M)/N>C(8r)^d2^{5r\eta},\qquad M=(32^r-27^r)/5.
\]
For every integer \(r\ge1\) on this ray, \(c(M)=10\) and \(c(\Delta_r)=0\). Consequently an upper bound of the indicated form required at every divisor \(M\mid\Delta_r\) with \(M\ge\Delta_r/5\) fails at cofactor 5.

**(b) Yes.** A nonempty base set forces \(e\mid\Delta_0\). Allowing the empty set in P 297 without the divisor hypothesis gives \(c(5/7)\) at \((a,k,e,r)=(5,3,7,1)\), outside the definition. The judge’s strict-exponent obstruction was valid. The reader supplies its larger range and exact multiplicity.

**R1 58–70, correct.** The \(T_e\) composition has numerator \(3^K y+eS\). For \(g=\gcd(S,\Delta)\), the choice \(y=S/g,\ e=\Delta/g\) fixes \(y\), with \(\gcd(y,e)=1\). Positivity uses \(K\ge1\). After the first bit \(b\) the next point is both \((3^b y+be)/2\) and \((2^{A-1}y-eS(v))/3^{|v|_1}\) for remaining suffix \(v\). The two denominators force integrality and \(e\) odd forces the parity. Rotate and repeat. Conversely \(\Delta y=eS\) and coprimality give \(e\mid\Delta\) and \(\gcd(S,\Delta)=\Delta/e\). For any divisor \(M\mid\Delta\) the same proof with \(e=\Delta/M,\ y=S/M\) counts **all** integral cycle points of this shape, including noncoprime ones, when \(K\ge1\). For \(k=0\) the repetition claim still holds directly and there is no positive all-even cycle. The first \(a\) bits distinguish the repeats. Their carries are \(q_r S(v)\), and for the selected base set these equal \(M_r y\). The subgroup indices are exactly \(j\Delta_0,\ 0\le j<q_r\). Depth gives \(M_r\ge2^{A-1}/e\) and \(N\le2^{Ah(k/a)}\), giving the stated constant.

**R1 72–78, correct.** For any positive \(T_5\)-cycle of density \(3/5\), telescoping at its odd minimum \(m\) gives \(32m^3\le(3m+5)^3\). The two sides at 28 are 702464 and 704969, and at 29 are 780448 and 778688. Since \(3+5/m\) decreases, 28 is the integer cap. Here is a short exhaustive certificate. For starts \(1,3,\ldots,27\) in order, the next odd value at most 28 and the number of shortcut steps to it are
\[
 (1,3),(7,1),(5,2),(13,1),(1,5),(19,1),(11,2),
 (25,1),(7,3),(19,5),(17,2),(23,5),(5,4),(13,14).
\]
Following this finite map gives exactly the triples (minimum, least period, odd steps) \((1,3,1),(5,2,1),(19,5,3),(23,5,3)\) among cycles meeting the cap. The circuits at the required density are \(19,31,49,76,38,19\) and \(23,37,58,29,46,23\). Their parity words are the rotations of \(11100\) and \(11010\). At the base their carries equal their ten distinct starting points, all prime to 5. At every repetition each cycle still contributes five words. The \(T_1\) comparison \(32m^3\le(3m+1)^3\) has cap 5. The only circuit meeting it is \((1,2,1)\) in triple notation. This proves both exact counts. The cap is density-specific. At \((27,17)\) the positive \(T_5\)-cycles with minima 187 and 347 each have period 27.

**R1 68, 76–80, correct.** \(4/7<3/5<\kappa\), and \(2\cdot27^4>32^4,\ 2\cdot27^5<32^5\). Depth starts at \(r=5\), with first even depth 6. The conductor is odd, prime to 3 and divisible by 5. Thus the only divisors \(\Delta_r/M\le5\) are 1 and 5. The exact entropy powers \(2^{a(1-h(k/a))}=2^ak^k(a-k)^{a-k}/a^a\) give \(1-h(3/5)>1/35>1/100\) and \(1-h(5/8)>1/22\). Here \(H_0/(2e)=1\), so the positive exponent gap proves the strict inequality for all large even \(r\). At **equality** the exact count and the lower binomial bound give the explicit upper estimate
\[
 \frac{2(32^r-27^r)}{\binom{5r}{3r}}
 \le 2(5r+1)2^{(1-h(3/5))5r}.
\]
The polynomial-prefactor remark may be filed on this ray. It gives no upper estimate throughout the strip and no failure for every polynomial at equality.

For \(\Delta_0<0\), use \(D_r=|\Delta_r|,\ q_r=D_r/D_0,\ e\mid D_0,\ M_r=D_r/e\), positive \(T_{-e}\)-cycles and \(D_r\ge2^{A-1}\) for the depth bound. The affine equation is \(D_r y=eS\). On the \((3,2)\) and \((11,7)\) rays the \(T'\) caps are 5 and 35. The cycles meeting the latter cap have triples \((1,1,1),(5,3,2),(17,11,7)\), giving respectively 3 and 11 words at the two specified densities, for every repetition. The independent count gives \(330,330,418\) for \(D_r/139\) at \(r=1,11,40\). It also gives \(54,80,31,38,43\) in P 303–304 order, the rounded values \(15.8699,26.0002,39.0420\) at \(r=6,8,10\), and the repetition lower bounds in \((2160276514,2160276515)\) and \((38.78469,38.78470)\). The tests include \(r=10002\) on the cofactor-5 ray. The corpus’s `conditional_flattening/minimum_pinning/_index.md`, “Reduced-denominator attempt,” gives the same primitive recurrence (12). Its question about separation survivors imposes a different hypothesis.

## 3. Pinning law — R1 84–99, P 174–200

**(a) Stands. Statement for filing.** For all integers \(1\le K\le A\), put \(M=\lfloor1/|2^{A/K}-3|\rfloor\).

- **(a)** Each closing word traverses a positive integer cycle of \(T\) for \(\Delta>0\), of \(T'\) for \(\Delta<0\), with odd minimum \(m\le M\).
- **(b)** \(H\le AM\). If \(\Delta>0,\ A\ne2K\) and every positive integer through \(X_0\in\mathbb Z_{\ge0}\) reaches 1 under \(T\), then \(H\le A\max(0,M-X_0)\). Use \(\lfloor X_0\rfloor\) for a real cutoff.
- **(c)** \(3DM\le K\max(2^A,3^K)\).
- **(d)** \(1+R=DH/N\le AK\max(2^A,3^K)/(3N)\), and \(H\ge1\) implies \(1+R\ge D/N\).
- **(e)** If \(\Delta>0,\ 2K\ge A\), then \(1+R\le (A+1)AK\,2^{(1-h(K/A))A}/3<(A+K)^3 2^{0.0501A}/3\).
- **(f)** If \(D\ge2^{A-1}\) and \((A,K)\ne(1,1)\), then \(1+R\in\{0\}\cup[D/N,(2/3)AKD/N]\). At the exceptional cell \(1+R=1\).

**(b) Yes.** At \((1,1)\) the word 1 has \(\Delta=-1,\ D=N=H=M=1\), and \(T'(1)=1\). P 182 requires \(1\le2/3\). P 196’s \(2^A\le2D\) is true at the requested depth. Its use as a bound on the maximum in (d) is wrong. At \((12,8)\), \(D=2465\ge2048\) and \(2D=4930<6561=3^8\).

**R1 86, 95–99, correct.** Taking positive \(K\)-th roots in P 174–176 gives \(m|2^{A/K}-3|\le1\) on either sign. The coefficient cannot vanish since \(2^A=3^K\) is impossible. As \(2^{A/K}\ge2\), the integer set is empty exactly for \(A>2K\). For (f) the inputs from (a)–(e) are exactly the odd-minimum bound, at most \(A\) starting points per minimum, (c), and the count identity. R1 95–97 establishes them. In particular the negative-sign product uses the positive factors \(1-1/(3y)\) at the odd steps. With \(z=2^{A/K}/3\), \(3M|z-1|\le1\). For \(z>1\), \(1-z^{-K}\le K(1-1/z)\le K(z-1)\). For \(z<1\), \(1-z^K\le K(1-z)\). These are the comparisons used in (c). The verification-floor hypothesis and the entropy estimate in (e) play no role in (f).

At depth on the positive sign, (c) gives \(3M\le2K\), so \(H\le AM\le2AK/3\). On the negative sign, \(3^K=2^A+D\le3D\), giving \(M\le K\). Distinct cycles have distinct odd minima, hence \(H\le A\lceil M/2\rceil\). For even \(K\ge2\), \(\lceil K/2\rceil=K/2\), and for odd \(K\ge3\), \((K+1)/2\le2K/3\). Integrality of \(H\) supplies the lower endpoint when it is positive. Negative sign with \(K=1\) forces \(A=1\). Positive sign with \(K=1\) has \(A=2\) outside depth, or \(A\ge3\) with \(M=0\). When \(K=A\) the all-ones word gives \(M=H=1\). When \(A=2K\), \(M=1\) and the only possible cycle has minimum 1, giving \(H=2\). This exhausts the exceptions on both signs.

I tested the integer cut defining \(M\) and the bounds used for (f) on every \(1\le K\le A\le600\). The maxima of \(3DM/(K\max(2^A,3^K))\) over \(K<A\le300\) occur at \((233,147),M=6724\) on positive sign and \((84,53),M=8460\) on negative sign, as in P 197–200. Direct period counts include \(H(6001,6001)=1\) and \(H(60006,30003)=2\). In the corpus’s `g0_cycles/L3_cycle_product_identity`, (i) telescopes the shortcut ratios on a nonzero integer cycle traversal, and (ii) bounds the positive log excess by \(K\ln(1+1/(3m))<K/(3m)\) for \(K\ge1\). `L6_cycle_algebra_package` (v) gives \(3^K<2^A\le(3+1/m)^K\) for positive integer \(T\)-cycles. Its (vi) excludes a nontrivial such cycle under the verified-floor hypothesis \(H(V)\) and \((3V+1)^K\le V^K2^A\). The sign, traversal and odd-step hypotheses match (a). The floor is an explicit conditional premise in (b).

## 4. Sign fence — R1 135–179, P 378–386, 395–403, 422–425, 446–471

**(a) Stands. Statement for filing.** On \(\Delta<0\) use \(D=3^K-2^A\), \(q=3^m\) for integer \(m\ge1\), and \(\theta_q=(S(w)q^{-1}\bmod D)/D\) in \(\mathbb R/\mathbb Z\). Let \(n=\lfloor q/4\rfloor\),
\[
 F_n(t)=\frac{\sin^2(\pi(n+1)t)}{(n+1)\sin^2(\pi t)},\qquad
 J_q(t)=\frac{F_n(t)^4}{(n+1)^3},\qquad
 G'^J_q=N^{-1}\sum_wJ_q(\theta_q(w)).
\]
Use \(F_n(t)=n+1\) at integers. Thus \(J_3=1\), and changing \(S\) to \(-S\) leaves the average equal. For each \((y,a,b)\in\{(1,1,1),(5,3,2),(17,11,7)\}\), let \(B_0=\kappa^b(1-\kappa)^{a-b}\), \(E_y=1+\log_3(B_0)/b\). For every real \(\delta>0,\ \epsilon<E_y,\ C\ge1,\ d\ge0\) and integer \(A_*\ge1\), there exist integers \(A\ge A_*,\ 1\le K\le A,\ 1\le m\le\sqrt K\) with
\[
 3^K\ge2^{A+1},\qquad \kappa<K/A<\kappa+\delta,\qquad G'^J_{3^m}>CA^d3^{\epsilon m}.
\]
In particular take \(\kappa_1=\ln2/(\ln3+1/600000)\) and \(\delta=\kappa-\kappa_1\). This open reflected window suffices also for a mirror that includes its outer endpoint. The universal upper bound there fails for every \(\epsilon<0.58\) using \(y=1\), and for every \(\epsilon<\alpha_*=1-h(\kappa_1)/(\kappa_1\log_2 3)\) using any one of the three decorations.

**(b) Yes.** P 449 requires a centered modular distance. P 450–456 leaves the primed average and the mirrored window unspecified, and an upper order of growth for a prefix length alone does not ensure pinning. The construction supplies both the prefix lower requirement and enough growth of \(m\) for the contradiction.

**R1 148–154, correct.** The positive \(T'\)-cycles at 1, 5, 17 have parity words \(v\) of respective shapes \((1,1),(3,2),(11,7)\). The last two circuits start \(5,7,10\) and \(17,25,37,55,82,41,61,91,136,68,34\), then return. For \(x_0=-y,\ i\ge0,\ j\ge1,\ u\in W(L,k)\), put \(w=v^iuv^j,\ q=3^{jb},\ \Delta_u=2^L-3^k\). Concatenating the three carries gives the **integer equality**
\[
 S(w)=x_0(2^A-3^K)+q\,2^{ia}(S(u)-x_0\Delta_u).
\]
The modulus is prime to \(q\). If \(3^k\ge2^{L+1}\), put \(d_u=3^k-2^L,\ \xi'=S(u)/d_u,\ \rho=3^b/2^a>1\). Then \(D\ge3^{(i+j)b}d_u\), and the last parenthesis is \(d_u(\xi'-y)\). Reduction and division give \(\operatorname{dist}(q\theta_q,q\mathbb Z)\le\rho^{-i}|\xi'-y|\). For \(y=5,\ v=110,\ u=11,\ i=j=1\), \(D=473,\ q=9\). The nonnegative value \(2817/473\) exceeds \(32/9\), while the centered value \(-1440/473\) satisfies the bound.

At every rotation of \(u\) the forced rational \(T'\)-orbit value is positive. Its odd-step factors \(1-1/(3\xi'_s)\) are positive by the successor equation. Their product is \(2^L/3^k\le1/2\). If all odd-step values exceeded \(2k/3\), the product would exceed \((1-1/(2k))^k\ge1/2\). Each rotation orbit therefore has a good representative and at most \(L\) words. At least \(\binom Lk/L\) distinct middle words have \(\xi'\le2k/3\). Fixed prefix and suffix preserve distinctness. Taking \(\rho^i\ge4(2k/3+y)\) gives \(\|\theta_q\|\le1/(4q)\).

Expanding the squared geometric sum gives \(F_n=(n+1)^{-1}|\sum_{\ell=0}^n e^{2\pi i\ell t}|^2\), with coefficients \(1-|h|/(n+1)\) for \(-n\le h\le n\). Fourfold convolution gives nonnegative coefficients on \([-4n,4n]\), and averaging gives \(\sum_{|h|\le4n}\widehat J_q(h)\widehat\mu(hq^{-1}/D)\). On the specified arc \(0\le z=\pi(n+1)\|t\|\le\pi/2\). Concavity gives \(\sin z\ge2z/\pi\) on this interval and \(\sin(\pi\|t\|)\le\pi\|t\|\). Consequently \(F_n\ge4(n+1)/\pi^2\), \(J_q\ge256(n+1)/\pi^8\ge64q/\pi^8\), including the value at zero. Elsewhere \(J_q\ge0\).

**R1 156–168, correct at all four thresholds.** Take integer \(t\ge1,\ j=t,\ k=(bt)^2,\ L=\lfloor k\log_2 3\rfloor-1,\ B=4(1+y),\ i=\lceil\ln(Bk)/\ln\rho\rceil\). Require
\[
 t\ge2(1+\ln(Bb^2)/\ln\rho),\qquad
 t\ge(4/\ln\rho)^2,\qquad t\ge4a/b^2,\qquad k(\log_2 3-a/b)\ge2.
\]
Each threshold is finite since \(3^b>2^a\). The first two and \(\ln t\le\sqrt t\) bound \(i\le1+\ln(Bb^2)/\ln\rho+2\sqrt t/\ln\rho\le t\). Also \(Bk\ge4(2k/3+y)\). The last threshold yields \(L\ge ka/b\ge k\), and \(L+1\le k\log_2 3\), so \(\kappa<k/L\le b/a\) and the middle cell is deep. Write \(x=a(i+t),\ A=L+x,\ K=k+b(i+t)\). Then \(x\le2at\le k/2\), whence \(x/A\le1/2\) and \(x^2/A\le4a^2t^2/k=4(a/b)^2\). Multiplying the middle depth ratio by \(\rho^{i+t}\) gives whole-cell depth. The whole density is a length-weighted mean of \(k/L\) and \(b/a\), both above \(\kappa\), with \(x/L\to0,\ k/L\to\kappa\). It eventually lies in every required window. Finally \(b^2t^2\le K\le b^2t^2+2bt<b^2(t+1)^2\). Thus \(m=bt\le\sqrt K,\ j=\lfloor\sqrt K/b\rfloor\).

Write \(s=i+t,\ U=bs,\ V=(a-b)s\), so \(U+V=x\). The binomial ratio is \((K)_U(A-K)_V/(A)_x\), with descending indices \(0,\ldots,U-1\), \(0,\ldots,V-1\), \(0,\ldots,x-1\). It is at least \(k^U(L-k)^V/A^x\), with empty products equal to 1. This is \((L/A)^x[p^b(1-p)^{a-b}]^s\) for \(p=k/L\). Integrating \(1/(1-z)\le2\) for \(0\le z\le1/2\) gives \((L/A)^x\ge e^{-2x^2/A}\ge e^{-8(a/b)^2}\). The bracket increases up to \(p=b/a\) by its log derivative, so it is at least \(B_0\). Since \(0<B_0<1\), \(i\le1+\ln(Bk)/\ln\rho\) gives \(B_0^i\ge B_0(Bk)^{-\beta}\) with \(\beta=-\ln B_0/\ln\rho>0\). Using \(qB_0^t=q^{E_y}\) and \(L\le2k\), the count and kernel yield
\[
 G'^J_q\ge\frac{64q}{\pi^8 L}\frac{\binom Lk}{\binom AK}
 \ge\frac{32}{\pi^8}e^{-8(a/b)^2}B_0 B^{-\beta}\frac{q^{E_y}}{K^{1+\beta}}.
\]
Here \(k\le K\) justifies the last denominator. Both \(A,K\) grow quadratically, whereas \(q^{E_y-\epsilon}=3^{bt(E_y-\epsilon)}\) eventually exceeds every fixed power of \(t\).

**R1 170–179, correct.** Independent rational enclosures give
\[
\begin{array}{c|cc}
 &\text{strict lower bound}&\text{strict upper bound}\\ \hline
 \alpha_* & .0500422912 & .0500422913\\
 E_1 & .5807795407 & .5807795408\\
 E_5 & .1271307450 & .1271307451\\
 E_{17} & .0623237742 & .0623237743
\end{array}
\]
R1’s own tail estimate follows by integrating \(2/(1-s^2)\) from 0 to \(u=(z-1)/(z+1)\) for \(z>0\). Forty terms end at power 79, leaving at most \(2|u|^{81}/(81(1-u^2))\). My program reduces each logarithm to \(1\le u\le2\), sets \(v=1-1/u\), and bounds the tail after 100 terms of \(\sum_{j\ge1}v^j/j\) by \(v^{101}/(101(1-v))\). It checks the factorial inequality at \(t=400,4211\) and the actual lower bound against \(10^5 A^4q^{\alpha_*}\) in all three reflected windows at \(t=10^6,2000003\). For \(y=17,\ t=10^6\) I recover \((546,77663173541341,49000007003822,7000000)\) in R1 179. At \(t=2000003\) I get \((i,A,K,m)=(567,310653604106265,196000602004431,14000021)\). The corpus’s `actual_phase/coarse_bulk.md` (25)–(27), (33)–(37) agrees on \(J_3\), has the fixed-point exponent \(\log_3(9/5)<E_1\), and exhibits a positive-domain modular wrap. The negative-domain construction gives no decision on the positive upper bound (27). Its proof uses no finite convergence floor.

## 5. Step B class count — R2 19–23, 39–58, G 32–54, 194–231, GS 93–100

**(a) Stands. Statement for filing.** For every integer \(K\ge1\) and cyclically indexed word \(w=(e_0,\ldots,e_{K-1})\in\{1,2\}^K\), primitive or otherwise, assume \(A=\sum_i e_i,\ \Delta=2^A-3^K>0\). Let \(E_0=0,\ E_{i+1}-E_i=e_i,\ E_{i+K}=E_i+A\),
\[
 r_i=\sum_{s=0}^{K-1}3^{K-1-s}2^{E_{i+s}-E_i},\quad n_i=r_i/\Delta,\quad
 (Lx)_i=2^{e_i}x_{i+1}-3x_i,\quad \Lambda=L^{-T}\mathbb Z^K .
\]
A witness is \(\lambda\in\Lambda,\ \lambda\ge0,\ 0<\sum_i\lambda_i<1\), and \(B(w)\) means one exists. On \(0\le t<\Delta\) use \(h_i(t)=(t\,2^{E_i}3^{-i}\bmod\Delta)/\Delta\) with least nonnegative residues, and \(J(t)=\sum_i h_i(t)\).

Every \(n_i\ge1\). For \(K\ge3\) put \(I=\{r\bmod K:(e_r,e_{r+1})=(1,2),\ n_r<3\}\). All witnesses, each exactly once, are \(L^{-T}(\mathbf b_{r+2}-\mathbf b_r)\) for \(r\in I\), where \(\mathbf b_j\) is a coordinate unit vector. Hence \(B(w)\iff I\ne\varnothing\). There are \(|I|\) nonzero classes with \(J(t)<1\), and \(1+|I|\) such classes on the whole quotient. For \(K=1,2\) there is no witness and only zero has \(J(t)<1\). At every length, if every \(n_i\ge3\), then \(B(w)\) fails.

**(b) Yes for G 201 as an unrestricted count.** \(h(0)=0\), so \(J(0)=0<1\). G 50 already restricts the witness test to \(t\ne0\). If that restriction is inherited, G 201 gives the intended count. For \((1,2,2,2)\), \(\Delta=47,\ n_0=101/47,\ I=\{0\}\). The witness is \((21,14,3,4)/47\), of height \(42/47\). The classes below one are exactly 0 and 21. The qualification to the count is the only change needed.

**G 32–54, 194–206 and R2 19–23, 45–49, correct.** Iterating \(2^{e_i}z_{i+1}=3z_i+y_i\) for \(K\) steps gives the positive inverse entries \(\Delta(L^{-1})_{ij}=3^{K-1-s}2^{E_{i+s}-E_i}\), \(s=(j-i)\bmod K\) in \(0,\ldots,K-1\). The diagonal and cyclic permutation terms give \(\det L=(-1)^{K+1}\Delta\), also true of the single entry \(2^{e_0}-3\) for \(K=1\). Thus \(\Delta\Lambda\subseteq\mathbb Z^K,\ Ln=\mathbf1\), and for \(m=L^T\lambda\), \(\sum\lambda=n\cdot m\). The congruences \(3\Delta\lambda_j\equiv2^{e_{j-1}}\Delta\lambda_{j-1}\pmod\Delta\) propagate \(t=\Delta\lambda_0\bmod\Delta\), since \(\gcd(6,\Delta)=1\). The closing congruence holds since \(2^A\equiv3^K\). This constructs each class once. Every nonnegative representative is \(h(t)\) plus a nonnegative integer vector. Every witness therefore equals \(h(t)\) and has all coordinates strictly between 0 and 1. If every state were below 1, the edge product would give \(2^A>4^K\), impossible for \(A\le2K\). From any state at least 1 its successor \((3n_i+1)/2^{e_i}\) is at least 1. For a witness, putting \(\sigma_j=\sum_{e_i=j}\lambda_i\) gives \(\sum m_i=\sigma_2-\sigma_1\in(-1,1)\cap\mathbb Z\), hence \(\sigma_1=\sigma_2=\sigma<1/2\).

**G 207–223 and R2 50–52, correct.** At a drop \(m_d>0\), \(2^{e_{d-1}}\lambda_{d-1}>m_d\). A preceding 1 would require \(\lambda_{d-1}>1/2\). A preceding 2 gives \(m_d/4<\lambda_{d-1}\le\sigma<1/2\), so \(m_d=1\). Two drops cost more than \(1/2\) in distinct letter-2 coordinates. The weak inequality suffices at G 208. Indeed for \(K\ge3\) there must be at least two 2s, since \(2^{K+1}<3^K\), so the strict version holds too. Invertibility gives \(m\ne0\), and zero sum forces \(m=\mathbf b_d-\mathbf b_r\), with \(\lambda_{d-1}>1/4,\ \lambda_r>1/3\). If \(e_r=2\) and \(r\ne d-1\), the two coordinates cost more than \(7/12\) in \(\sigma_2\). If \(e_r=2,\ r=d-1\), the height is \((1-n_r)/4\le0\).

Thus \(e_r=1,\ d\notin\{r,r+1\}\). The unforced coordinate at \(r+1\) exceeds \(2/9\). If \(d=r+2\), \(e_{r+1}=2\), the desired case and the only one for \(K=3\). Otherwise \(K\ge4\). A 1 at \(r+1\) costs more than \(5/9\) with \(r\). A 2 leaves \(\lambda_{d-1}<5/18\) and gives \(\lambda_{r+2}=8\lambda_r/9>8/27\). If \(r+2=d-1\), then \(8/27-5/18=1/54>0\) gives a contradiction, settling also the outstanding \(K=4\) case. Otherwise letter 1 at \(r+2\) costs more than \(17/27\) with \(r\), and letter 2 costs more than \(14/27\) with \(r+1\). Both exceed \(1/2\). All these indices are modulo \(K\).

**G 224–230 and R2 56–58, correct.** The pair \(1,2\) gives \(n_{r+2}=(9n_r+5)/8\), so the height of its forcing is \((n_r+5)/8\), in \((0,1)\) exactly for \(n_r<3\). Rotate \(r\) to 0. The ratio of inverse row 2 to row 0 is \(9/8\) in columns \(2,\ldots,K-1\), and \((9/8)2^A/3^K\) in columns 0, 1, where the distance wraps to \(K+i-2\). Both exceed 1. The row difference is strictly positive. Its forcing has a unique negative coordinate \(r\), so different positions give different witnesses and different representatives in the half-open cube, including on repeated words. At lengths 1 and 2 only \((2)\) and \((2,2)\) have \(\Delta>0\). Their states are all 1, hence all lattice heights are integers.

I brute-forced all classes including zero on every admissible linear word through \(K=7\), on \((11222)^3\) (2,428,309 classes, only zero below one), and on \(111122222222122\) (19,205,525 classes, hits 0 and 708588). Here digits denote exponent letters. An independent exhaustive test groups progressions of classes while their residue numerators are affine. It discards a whole interval only when its partial height is already at least one, and accounts for every class. It finds only zero on \(1^9 2^{14}\) and \((11212222)^3\). On \((1222)^6\), of length 24 with \(\Delta=4{,}115{,}616{,}974{,}623\), it finds zero and six witnesses, one for each marked position. The corpus’s `whole_conductor_proof_map.md` section B and `routes/additive_rotation_support/dual_rounding.md` (2)–(4) use the nonzero-class convention. The criterion classifies witnesses in this alphabet. It gives no universal supplier of step B.

**Scope and limits.** The research paths above are under `wiki/research/spine_potential/no_nontrivial_t_cycles_l526/`, with the balanced phase pages under `routes/balanced_phase_exclusion/`. I used the statement fields of L526, L3 and L6 and the floor definition in L6’s proof. I found no contradiction with these corpus entries. No outside published theorem is needed by the five derivations. The geometric-series, binomial, Bernoulli and sine inequalities used above include their hypotheses. I did not use a logarithmic irrationality measure or a published computation of convergence. I did not audit the other verdicts, rerun the supplied programs, reproduce either reader’s entire sampling history, sum the full kernel on the enormous constructed cells, or establish L526. The large-cell kernel test certifies a lower bound by counting specified words. The periodic counts outside the directly enumerated cells rest on the proved minimum bounds and finite return maps.

**Independent program.** Save as `refcheck.py` and run `python3 -IBS refcheck.py` in the working folder. It takes no input files. For the batched class check, splitting the progression index modulo 3 cancels the next inverse 3 in its stride. Splitting again at each wrap makes the new numerator and the partial sum affine and increasing or constant. The assertion on the accounted total checks the partition size. The program completed with all assertions passing.

<details>
<summary>refcheck.py</summary>

```python
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import ceil, comb, floor, gcd, perm, prod


def carry(w):
    s = 0
    for i, b in enumerate(w):
        if b:
            s = 3*s + (1 << i)
    return s


def turn(y, c):
    return (3*y+c)//2 if y % 2 else y//2


def cap(a, k, c):
    g = gcd(a, k)
    a, k = a//g, k//g
    def fits(m):
        left, right = m**k << a, max(0, 3*m+c)**k
        return left <= right if c > 0 else left >= right
    lo, hi = 0, 1
    while fits(hi):
        hi *= 2
    while hi-lo > 1:
        mid = (hi+lo)//2
        if fits(mid):
            lo = mid
        else:
            hi = mid
    assert fits(lo) and not fits(lo+1)
    return lo


def cycles(a, k, c):
    found = []
    for m in range(1, cap(a,k,c)+1, 2):
        y, odds = m, 0
        for p in range(1, a+1):
            odds += y % 2
            y = turn(y, c)
            if y <= m:
                if y == m and a % p == 0 and odds*a == k*p:
                    found.append((m,p,odds))
                break
    return found


def phase():
    assert 7**700 < 2**1493*3**300 and 7**476 < 2**1013*3**204
    assert 10**4 < 2**7*3**4 and 2**100000 < 3**63093
    assert 100000**100000 > 2**94990*63093**63093*36907**36907
    for a in range(1,13):
        seen = set()
        for w in product((0,1), repeat=a):
            k, s = sum(w), carry(w)
            d = 2**a-3**k
            assert (k,s) not in seen
            seen.add((k,s))
            x = 7
            for j,b in enumerate(w):
                x = 3**b*x + (b << j)
            assert x == 7*3**k+s
            for j in {0,1,a//2,a}:
                u,v = w[:j],w[j:]
                assert s == 3**sum(v)*carry(u) + 2**j*carry(v)
                assert d == 3**sum(v)*(2**j-3**sum(u))+2**j*(2**len(v)-3**sum(v))
                assert 2**j*carry(v+u) == 3**sum(u)*s + carry(u)*d
            if k and s % d == 0:
                y = s//abs(d)
                for b in w:
                    assert y % 2 == b
                    y = turn(y, 1 if d>0 else -1)
                assert y == s//abs(d)
        for k in range(a+1):
            mass = comb(a,k)*k**k*(a-k)**(a-k)
            assert mass <= a**a <= (a+1)*mass
    for a,k,q in [(2,1,1),(11,7,139),(12,7,23),(12,7,83)]:
        assert (2**a-3**k) % q == 0
        hist = Counter(sum(2**j*3**(k-1-i) for i,j in enumerate(v)) % q
                       for v in combinations(range(a),k))
        dif = Counter()
        for i,ni in hist.items():
            for j,nj in hist.items():
                dif[(i-j)%q] += ni*nj
        for counts in (hist,dif):
            coeff = [0]*q
            for z,nz in counts.items():
                for h in range(q):
                    coeff[h*z%q] += nz
            coeff[0] -= q*counts[0]
            assert len(set(coeff)) == 1 and (q>1 or coeff == [0])
    for w,r in [((0,),2),((1,0),10009),((1,0,1,1,0),10002),((1,1,0),10011)]:
        a,k = len(w),sum(w)
        Q,B = 2**a,3**k
        phi,rem = divmod(Q**r-B**r,Q-B)
        assert not rem and carry(w*r) == phi*carry(w)
        if Q>B and r*(Q-B)>=Q:
            assert 2*B**r <= Q**r
    a,k = 50010,30006
    N = comb(a,k)
    assert 7**(7*a) > 2**7*(4**4*3**3)**a*(7*(a+k)**3*N)**7
    for a,k,sign in ((2,1,1),(5,3,5),(3,2,-1),(11,7,-1)):
        for m,p,_ in cycles(a,k,sign):
            y, factors = m, []
            for _ in range(a):
                if y%2:
                    factors.append(F(3*y+sign,3*y))
                y = turn(y,sign)
            assert y==m and len(factors)==k and prod(factors)==F(2**a,3**k)
    for a,k in ((1,0),(4,2),(5,3),(3,2)):
        for r in (1,2,3):
            A,K = a*r,k*r
            d = abs(2**A-3**K)
            q = d//abs(2**a-3**k)
            H = sum(sum(2**j*3**(K-1-i) for i,j in enumerate(v))%q==0
                    for v in combinations(range(A),K))
            assert H >= comb(a,k)


def fence_pin():
    for c,limit in ((5,28),(1,5),(-1,35)):
        graph = {}
        for m in range(1,limit+1,2):
            y,odds = m,0
            for p in range(1,16):
                odds += y%2
                y = turn(y,c)
                if y<=limit and y%2:
                    graph[m] = (y,p,odds)
                    break
            else:
                raise AssertionError(m)
        loops = []
        for m in graph:
            path, y, steps, odds = set(),m,0,0
            while y not in path:
                path.add(y)
                y,p,b = graph[y]
                steps,odds = steps+p,odds+b
            if y==m==min(path):
                loops.append((m,steps,odds))
        print("cycles",c,loops)
    assert [cap(5,3,c) for c in (5,1)] == [28,5]
    assert [cap(a,k,-1) for a,k in ((3,2),(11,7))] == [5,35]
    for a,k,c,H in [(27,17,5,54),(24,15,13,80),(31,18,17,31),
                    (38,22,49,38),(43,26,23,43),(5,3,5,10),(5,3,1,0),
                    (50010,30006,5,10),(30033,20022,-1,3),(110077,70049,-1,11),
                    (11,7,-139,330),(121,77,-139,330),(440,280,-139,418)]:
        assert sum(p for _,p,_ in cycles(a,k,c)) == H
    assert 2*27**4 > 32**4 and 2*27**5 < 32**5
    for a,k,s in [(5,3,35),(8,5,22)]:
        assert (2**a*k**k*(a-k)**(a-k))**s > 2**a*a**(a*s)
    for r in (6,8,10,10002):
        a,k = 5*r,3*r
        z = F(2*(32**r-27**r),comb(a,k))
        if r < 11:
            assert round(z*10000) == {6:158699,8:260002,10:390420}[r]
        assert z**5 <= (2*(a+1))**5*F(2**5*3**3*2**2,5**5)**a
    for a,k,c,H,scale,cut in [(486,306,5,54,1,2160276514),(62,36,17,31,10**5,3878469)]:
        assert cut < F(scale*H*(2**a-3**k),c*comb(a,k)) < cut+1
    best = {}
    for a in range(1,601):
        for k in range(1,a+1):
            q,b = 2**a,3**k
            d, sign = abs(q-b), 1 if q>b else -1
            m = cap(a,k,sign)
            assert (m==0) == (a>2*k) and 3*d*m <= k*max(q,b)
            assert (3*d*m == k*max(q,b)) == (a==k==1)
            if 2*d >= q:
                assert (3*m <= 2*k if sign==1 else m <= k)
                if k>=2:
                    assert 3*((m+1)//2) <= 2*k
            if a<=300 and k<a:
                key = sign
                best[key] = max(best.get(key,(0,)),(F(3*d*m,k*max(q,b)),a,k,m))
    assert best[1][1:] == (233,147,6724) and best[-1][1:] == (84,53,8460)
    assert [round(best[s][0]*10**6) for s in (1,-1)] == [996271,998896]
    assert cycles(27,17,5) == [(187,27,17),(347,27,17)]
    for a,k,H in [(1,1,1),(12,8,3),(6001,6001,1),(60006,30003,2),(50010,30006,0)]:
        d = 2**a-3**k
        assert sum(p for _,p,_ in cycles(a,k,1 if d>0 else -1)) == H
        if 2*abs(d)>=2**a:
            assert (3*H>2*a*k) == (a==k==1)


def point(x):
    return F(x), F(x)


def add(x,y):
    return x[0]+y[0], x[1]+y[1]


def sub(x,y):
    return x[0]-y[1], x[1]-y[0]


def mul(x,y):
    values = [a*b for a in x for b in y]
    return min(values), max(values)


def div(x,y):
    assert y[0]*y[1] > 0
    return mul(x,(1/y[1],1/y[0]))


@cache
def unitlog(z):
    v = 1-1/z
    assert 0 <= v <= F(1,2)
    s = sum(v**j/j for j in range(1,101))
    return s, s+v**101/(101*(1-v))


@cache
def log_at(z):
    e = z.numerator.bit_length()-z.denominator.bit_length()
    u = z/F(2)**e
    if u < 1:
        e, u = e-1, 2*u
    lo,hi = add(unitlog(u),mul(point(e),unitlog(F(2))))
    scale = 1 << 90
    return F(floor(lo*scale),scale), F(ceil(hi*scale),scale)


def log_iv(x):
    return log_at(x[0])[0], log_at(x[1])[1]


def kernel():
    for q in (3,9,81,2187):
        n, h = q//4, 4*q
        c, s = F(h*h-1,h*h+1), F(2*h,h*h+1)
        re,im,x,y,total = 1,0,0,0,0
        for j in range(n+1):
            x, y = x+re, y+im
            total += (n+1 if j==0 else 2*(n+1-j))*re
            re, im = c*re-s*im, s*re+c*im
        assert x*x+y*y == total
        assert F(total,n+1)**4/(n+1)**3 > F(64*q,3**8)


def mirror():
    one, l2, l3 = point(1), log_at(F(2)), log_at(F(3))
    kap = div(l2,l3)
    p = div(l2,add(l3,point(F(1,600000))))
    co = sub(one,p)
    alpha = add(one,div(add(mul(p,log_iv(p)),mul(co,log_iv(co))),mul(p,l3)))
    scale = 10**10
    assert 500422912 < scale*alpha[0] <= scale*alpha[1] < 500422913
    for y,a,b,digits in [(1,1,1,5807795407),(5,3,2,1271307450),(17,11,7,623237742)]:
        rho, B = F(3**b,2**a), 4*(1+y)
        lr = log_at(rho)
        lb = add(mul(point(b),log_iv(kap)),mul(point(a-b),log_iv(sub(one,kap))))
        E = add(one,div(lb,mul(point(b),l3)))
        beta = div(sub(point(0),lb),lr)
        assert digits < scale*E[0] <= scale*E[1] < digits+1 and E[0]>alpha[1]
        orbit, z = [], y
        for _ in range(a):
            orbit.append(z%2)
            z = turn(z,-1)
        v = tuple(orbit)
        assert z == y and sum(v)==b and carry(v)==y*(3**b-2**a)
        k,L = 9,13
        du = 3**k-2**L
        pin = 0
        while rho**pin < B*k:
            pin += 1
        good = 0
        for ones in combinations(range(L),k):
            u = tuple(int(j in ones) for j in range(L))
            su = carry(u)
            good += 3*su <= 2*k*du
            assert 3*min(carry(u[j:]+u[:j]) for j in range(L)) <= 2*k*du
            for i,j in ((0,1),(pin,3)):
                w, q = v*i+u+v*j, 3**(j*b)
                D = 3**sum(w)-2**len(w)
                z = carry(w)*pow(q,-1,D) % D
                assert carry(w) == y*D + q*2**(i*a)*(su-y*du)
                dist = F(q*min(z,D-z),D)
                assert dist*rho**i <= abs(F(su,du)-y)
                if i==pin and 3*su<=2*k*du:
                    assert 4*dist<=1
        assert good*L >= comb(L,k)
        u, i, j = (1,1,0)*777, 167, 55
        w, q = v*i+u+v*j, 3**(b*j)
        D, du = 3**sum(w)-2**len(w), 3**sum(u)-2**len(u)
        z = carry(w)*pow(q,-1,D) % D
        assert carry(w)==y*D+q*2**(i*a)*(carry(u)-y*du)
        assert F(q*min(z,D-z),D)*rho**i <= abs(F(carry(u),du)-y)
        for t in (400,4211,10**6,2000003):
            k = (b*t)**2
            cut = div(mul(point(k),l3),l2)
            L = floor(cut[0])-1
            assert L+1 == floor(cut[1])
            i = ceil(div(log_at(F(B*k)),lr)[1])
            assert rho**(i-1) < B*k <= rho**i
            assert t >= 2*(1+log_at(F(B*b*b))[1]/lr[0])
            if t!=400:
                assert t*lr[0]**2 >= 16
            assert t*b*b >= 4*a
            assert cut[0]-F(k*a,b) >= 2 and i<=t
            x, U, V = a*(i+t), b*(i+t), (a-b)*(i+t)
            A,K = L+x,k+U
            assert k<=L<=2*k and kap[1]<F(k,L)<=F(b,a)
            assert 2*x<=A and x*x*b*b<=4*a*a*A and k<=K<(b*(t+1))**2
            assert K*l3[0] >= (A+1)*l2[1] and K>A*kap[1]
            assert x*log_at(F(L,A))[0] >= -8*F(a,b)**2
            assert F(k,L)**b*F(L-k,L)**(a-b) >= kap[1]**b*(1-kap[0])**(a-b)
            if t in (400,4211):
                num,den = perm(K,U)*perm(A-K,V),perm(A,x)
                assert num*A**x >= den*k**U*(L-k)**V
            else:
                assert F(K,A)<2*kap[0]-p[1]
                # Log lower bound for (R1 165)/(10^5 A^4 q^alpha), using pi<4.
                gain = b*t*l3[0]*(E[0]-alpha[1])
                cost = ((1+beta[1])*log_at(F(K))[1]+beta[1]*log_at(F(B))[1]
                        +8*F(a,b)**2-lb[0]+log_at(F(4**8*10**5,32))[1]
                        +4*log_at(F(A))[1])
                assert gain>cost
                if y==17:
                    print("mirror",t,i,A,K,b*t)
    w = (1,1,0)+(1,1)+(1,1,0)
    D = 3**sum(w)-2**len(w)
    assert F(9*(carry(w)*pow(9,-1,D)%D),D) == F(2817,473)
    t,l = 500024,84968
    D = 2**(3*t+l)-9**t
    X = 5*(2**l-1) << (3*(t-1))
    assert 36*abs(X-D)<D and D>=9**t and (9*X)%D
    assert (3*t+l)*l2[1] < 2*t*(l3[0]+F(1,600000))
    kernel()


def class_scan(word, flat=False):
    w = tuple(map(int, word))
    k = len(w)
    d = 2**sum(w) - 3**k
    inv = pow(3, -1, d)
    mult = [(2**e * inv) % d for e in w]
    hits = []
    accounted = 0

    # On this progression t, last numerator and partial height numerator
    # are affine in the index, with respective positive or zero slopes.
    def visit(j, count, t, ts, u, us, mass, ms):
        nonlocal accounted
        if flat or count <= 24 or j == k-1:
            accounted += count
            for i in range(count):
                z, total = u + us*i, mass + ms*i
                for f in mult[j:-1]:
                    z = z*f % d
                    total += z
                    if total >= d:
                        break
                if total < d:
                    hits.append(t + ts*i)
            return
        for r in range(min(3, count)):
            length = (count-1-r)//3 + 1
            z = ((u+us*r)*mult[j]) % d
            step = (2**w[j]*us) % d
            start = 0
            while start < length:
                span = length-start
                if step:
                    span = min(span, (d-1-z)//step + 1)
                v = mass + ms*(r+3*start) + z
                slope = 3*ms + step
                keep = min(span, max(0, (d-1-v)//slope+1))
                accounted += span-keep
                if keep:
                    visit(j+1, keep, t+ts*(r+3*start), 3*ts,
                          z, step, v, slope)
                start += span
                z = (z+span*step) % d

    visit(0, d, 0, 1, 0, 1, 0, 1)
    assert accounted == d
    # Build inverse rows directly by accumulating the cyclic exponents.
    rows = []
    for i in range(k):
        row, prefix = [0]*k, 0
        for s in range(k):
            pos = (i+s) % k
            row[pos] = 3**(k-1-s) << prefix
            prefix += w[pos]
        rows.append(row)
    states = list(map(sum, rows))
    expected = {0}
    for i, state in enumerate(states):
        j, h = (i+1) % k, (i+2) % k
        assert 2**w[i]*states[j] == 3*state+d and state >= d
        if k >= 3 and (w[i], w[j]) == (1, 2):
            vec = [x-y for x, y in zip(rows[h], rows[i])]
            assert min(vec) > 0 and 8*sum(vec) == state+5*d
            if state < 3*d:
                t = vec[0]
                assert t not in expected and sum(vec) < d
                for s in range(k):
                    assert (2**w[s]*vec[s]-3*vec[(s+1)%k]
                            == d*(int((s+1)%k == h)-int((s+1)%k == i)))
                expected.add(t)
    assert sorted(hits) == sorted(expected)
    return d, sorted(hits)


if __name__ == "__main__":
    phase()
    fence_pin()
    mirror()
    for k in range(1,8):
        for w in product((1,2),repeat=k):
            if 2**sum(w)>3**k:
                class_scan(w,True)
    for w in ("1222","11222"*3,"111122222222122","1"*9+"2"*14,
              "11212222"*3,"1222"*6):
        result = class_scan(w,flat=len(w)<=15)
        if len(w)<=15:
            assert result == class_scan(w)
        print("classes",w,*result)
    print("all assertions passed")
```

</details>
