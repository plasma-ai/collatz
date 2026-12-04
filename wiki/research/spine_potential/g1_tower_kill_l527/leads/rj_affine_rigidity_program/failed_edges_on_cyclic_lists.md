---
name: research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/failed_edges_on_cyclic_lists
title: Failed edges on the cyclic lists that pass every congruence test
desc: |
  A report on the cyclic lists of this lead's second barrier, for
  every de Bruijn order of the cells. With E the number of edges whose
  next term is not the image under the shortcut map, B E/N tends to
  infinity for all free letters. With U the number of wrong letters,
  B U/N tends to infinity for the balanced letters and B^2 U/N for
  letters of bounded excess. A count of small integers that follow
  long words gives all three. A second reader judged that they stand.
tags: []
sources: []
created: 2026-12-04T06:24:24Z
updated: 2026-12-04T06:24:24Z
---

# Failed edges on the cyclic lists that pass every congruence test

[[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/_index|..]]

***

**This page reports three statements on the cyclic lists of the second
barrier of this lead: the share of the edges at which the next term is not
the image of the term before it, multiplied by the bit length, tends to
infinity, for every order of the cells and every choice of the free
letters. The lists are controls. Nothing here excludes an orbit.**

[[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/_index|The lead's section on the binary digits of a confined segment builds the lists, as its second barrier, and finds at least \(\lfloor N/(4B)\rfloor\) such edges after an arrangement of the free letters]].
That bound is \(BE/N\ge1/4-o(1)\) in the notation below, and it needs the
arrangement. The statements here need none.

**Standing of what is here.** *Report.* The statements and their arguments
come from a working text and are restated in the notation of that section.
A second reader, who did not write the text, judged that all three stand,
and the last section says what that reader checked. The three deductions
were derived again for this page. The count that they rest on is on file
on another page, with its argument, and is cited from there. That is one
reading and not a review. Nothing here has a tier, no record is filed, and
the programs named are not in the repository.

## The lists and the two tests

The letters are those of the argument for the second barrier.
\(T\) is the shortcut map, \(\alpha=\log_2 3\) and
\(H_2(x)=-x\log_2x-(1-x)\log_2(1-x)\). \(L\) runs through the multiples of
5, \(d=2L/5\), \(g=L-d-4\) and \(a=\lfloor L/\alpha\rfloor\). A cell is a
word \(1^d\,0\,v\,0\,e\,0\) of length \(L\), where \(v\) has length \(g\) and
\(a-d\) ones and \(e\) is the free letter. \(A=\binom{g}{a-d}\), \(n=L\),
\(B=(n+2)L\), \(M=A^n\) and \(N=LM\). A **tape** is a cyclic word
\(w=(w_t)_{t\bmod N}\) of \(M\) cells whose words \(v\) follow a cyclic de
Bruijn sequence of order \(n\) on the \(A\) words, with any free letters.
\(K\) is its number of ones, and \(y_t\in[1,2^B)\) is the least residue
whose first \(B\) parities are \(w_t,\ldots,w_{t+B-1}\). That section shows,
for every order and all free letters, that the \(y_t\) are distinct modulo
\(2^{B-1}\) and that \(\log_2N/B\to s^*\).

The **edge** at \(t\) is the pair \((y_t,y_{t+1})\).
[[../library/terras_1976_stopping_time_problem/theorem_1_2|The library has Terras's Theorem 1.2, by which the first \(k\) parities of an integer determine its class modulo \(2^k\) and every word occurs; the page says its fidelity to the source was reviewed]].
The integers \(T(y_t)\) and \(y_{t+1}\) have the same first \(B-1\)
parities, so they agree modulo \(2^{B-1}\). Two tests remain.

- *The letter.* \(T^B(y_t)\equiv w_{t+B}\pmod 2\). This is the \(B\)-th
  parity of \(T(y_t)\), so the test holds exactly when
  \(T(y_t)\equiv y_{t+1}\pmod{2^B}\).
- *The ceiling.* \(T(y_t)<2^B\).

The edge is **exact**, \(y_{t+1}=T(y_t)\), when both hold, and it **fails**
otherwise. Since \(T(y_t)<3\cdot2^{B-1}\), an edge that passes the letter
test and fails the ceiling has \(T(y_t)=y_{t+1}+2^B\). Put

\[
 E=\#\{t:T(y_t)\ne y_{t+1}\},\qquad
 U=\#\{t:T^B(y_t)\not\equiv w_{t+B}\ (\mathrm{mod}\ 2)\},\qquad C_0=E-U .
\]

The constants are \(\lambda=3/5\), \(q=(1/\alpha-2/5)/\lambda=0.384882...\),
\(s^*=\lambda H_2(q)=0.576850...\), the exponent of L13495, and

\[
 \eta=1-\log_2\!\big(1+(1-2q)^4\big),\qquad
 \Delta=\lambda\eta-s^*=0.020720...\ >0 .
\]

## The statements

In each statement the limit is along the multiples \(L\) of 5 that the
statement names, and it is uniform: for every real \(R\) the ratio exceeds
\(R\) for all large \(L\), for every de Bruijn order and every choice of
free letters that the statement allows.

**Statement 1 (failed edges).** For every choice of the free letters,
\(BE/N\to\infty\) along all multiples of 5.

**Statement 2 (wrong letters, balanced free letters).** Let \(L\) run
through the multiples of 5 for which the fractional part of \(L/\alpha\)
lies in \([1/4,3/4]\). Put \(K_0=\lfloor N/\alpha\rfloor-1\),
\(\beta=(K_0-aM)/M\) and \(e_i=\lfloor(i+1)\beta\rfloor-\lfloor i\beta\rfloor\)
in cell \(i\), the choice of the second barrier. Then \(BU/N\to\infty\).
The same holds after the free letters of any set of disjoint pairs of
adjacent cells are exchanged, and so after the exchanges of the second
barrier, whichever unequal pairs are taken.

**Statement 3 (wrong letters, bounded excess).** For every fixed
\(F\ge0\), and all free letters with \(|K-N/\alpha|\le F\),
\(B^2U/N\to\infty\) along all multiples of 5. The threshold in \(L\) may
depend on \(F\).

**An identity.** For \(Y=\{y_t\}\) and
\(g_Y(z)=\#\{y\in Y:T(y)=z\}-1_Y(z)\), the function of the lead's paragraph
on what the lists miss, \(\sum_zg_Y(z)^2=2E\) for every tape.

## The count behind the statements

A **profile** of length \(\Lambda\) is a set of disjoint intervals of
positions in \([0,\Lambda)\), the *free intervals*, a weight for each, and a
fixed letter at every other position. Its words are the words with those
fixed letters whose restriction to each free interval has the weight of
that interval. For a word \(w\) put \(J_k=\sum_{i<k}w_i\), and let \(G_k\)
be the number of positions below \(k\) in free intervals.

**Lemma (few small integers follow long words).** Fix \(0<\tau\le1/3\) and
put \(D=\lfloor\tau B\rfloor\) and \(\Lambda=B+D\). For each \(B\) let a
family of at most \(2^{o(B)}\) profiles of length \(\Lambda\) be given, such
that, uniformly, every free interval has a length \(r\) with
\(r\to\infty\) and \(r=o(B)\) and a weight \(j\) with \(j/r=q+o(1)\), and
every word of every profile has \(J_k=k/\alpha+o(B)\) and
\(G_k=\lambda k+o(B)\) for all \(0\le k\le\Lambda\). Then the number of
integers \(0<x<2^B\) whose first \(\Lambda\) parities are a word of the
family is at most \(2^{(s^*-\tau\Delta)B+o(B)}\).

[[research/g2_divergence/band_residence/strict_saving_under_h1|The page on the strict saving under H1 has this count for every depth fraction \(a\), as the bound (S) of its Step 5, with the argument in its Steps 4 to 7, and a second reader found each of those steps correct]].
The Lemma is the case \(a=2/5\), where the \(g(a)\), \(q_a\) and
\(e(q_a)\) of that page are \(s^*\), \(q\) and \(\eta\). The argument is
not repeated here. In outline: an integer \(0<x<2^B\) that follows a word
\(w\) of length \(\Lambda\) is the least residue \(R(w)\) of its class
modulo \(2^\Lambda\), so \(R(w)/2^\Lambda\) lies in the arc
\([0,2^{-D})\). Draw the free intervals independently. Then
\(R(w)/2^\Lambda\) is a constant less a sum of four independent terms,
one for each of four pieces of the word, of length about \(D\) and far
from its two ends. A count of the sums of two numerators of a piece, a
separation of their multiples on the circle, and Hölder's inequality
bound the probability of the arc by \(2^{-\lambda\eta D+o(B)}\), up to a
loss that tends to 0 with a parameter. A profile has at most
\(2^{s^*\Lambda+o(B)}\) words. The steps were followed again for this
page, and the four-word bound, the separation and the kernel were derived
again.

**The separation, from a claim on file.** That page takes its Step 6 from
the Subspace Theorem directly. The same step follows from L4770. Let
\(Q\) be a power of 2 and \(P\) a power of 3 with \(PQ\le2^{CB}\), let
\(\omega=[P^{-1}]_Q/Q\), where the bracket is the least residue modulo
\(Q\), and let \(1\le M_0<\min(P,Q)\) and \(H_0\ge1\) satisfy
\(M_0/H_0\le2^{-\epsilon B}\). Then for all large \(B\), every integer
\(0<|h|\le M_0\) has \(\|\omega h\|>1/H_0\), where \(\|\cdot\|\) is the
distance to the nearest integer. Otherwise there are integers \(b\) and
\(a'\) with \(Pb-Qa'=h\) and \(|b|\le Q/H_0\), and neither is 0, because
\(|h|<\min(P,Q)\).
[[theory/g2_divergence/L4770_paid_two_coordinate_valuation/_index|L4770 (tier 0) derives from the classical Subspace Theorem a bound for \(v_2(X+Y)-v_2(X)\) by the parts of \(X\) and \(Y\) prime to 6 and a small power of their size]]:
for every \(\epsilon'>0\) there is \(C_{\epsilon'}\) such that all nonzero
integers \(X\), \(Y\) with \(X+Y\ne0\) have

\[
 v_2(X+Y)-v_2(X)\le\log_2\kappa(X)+\log_2\kappa(Y)
 +\epsilon'\log_2\max(|X|,|Y|)+C_{\epsilon'} ,
\]

where \(\kappa(h)\) is \(|h|\) without its powers of 2 and 3. Take
\(X=Pb\) and \(Y=-h\). Then \(X+Y=Qa'\), \(v_2(X)=v_2(b)\),
\(\kappa(X)\le|b|2^{-v_2(b)}\) and \(\kappa(Y)\le|h|\), so

\[
 \log_2Q\le\log_2(|b||h|)+\epsilon'CB+C_{\epsilon'}\le
 \log_2Q-\epsilon B+\epsilon'CB+C_{\epsilon'} ,
\]

which is false for large \(B\) when \(\epsilon'=\epsilon/(2C)\).
[[../library/corvaja_zannier_2005_height_sunit_points/subspace_theorem|The library has the statement of the Subspace Theorem as a paper quotes it, checked against that paper, and not its proof]].
Either way the threshold in \(B\) is not effective.

**The comparison \(\Delta>0\).** Step 8 of that page shows that
\(\eta>H_2(q)\) when \(0<1-2q<1/\sqrt2\). Here \(1-2q=(7-10/\alpha)/3\),
and \(3^{63}<2^{100}\) and \(3^{631}>2^{1000}\) give
\(0.63<1/\alpha<0.631\), so \(1-2q\) lies between 0.23 and 0.234.

## Arguments for the three statements

**The profiles of a tape.** A word of \(\Lambda\) successive letters of a
tape is fixed by its phase in a cell, its at most two incomplete cells, its
free letters and the words \(v\) of its complete cells. The first three
cost \(O(L+B/L)=o(B)\) bits, and they define a profile whose free intervals
are the words \(v\) of the complete cells, of length \(g\to\infty\),
\(g=o(B)\), and weight \(a-d\), with \((a-d)/g\to q\). A complete cell has
\(a+e=L/\alpha+O(1)\) ones and \(g=\lambda L-4\) free positions, so the two
prefix conditions hold with errors \(O(L+B/L)\). The profile allows every
choice of the words \(v\), so the family contains the words of the tape,
and the Lemma applies for every order and all free letters.

**Statement 1.** Fix \(\tau\). If the \(D\) edges at
\(t,\ldots,t+D-1\) are exact, then \(T^D(y_t)=y_{t+D}\), so the positive
integer \(y_t<2^B\) follows the \(B+D\) letters of the tape from \(t\). The
\(y_t\) are distinct and \(N=2^{s^*B+o(B)}\), so by the Lemma only \(o(N)\)
positions \(t\) are of this kind. Every other \(t\) has a failed edge among
its \(D\) edges, and a failed edge is counted for \(D\) positions. So
\(DE\ge N-o(N)\), and \(\liminf BE/N\ge1/\tau\) for every \(\tau\).

**The identity.** The images \(T(y_t)\) are distinct modulo \(2^{B-1}\),
and \(T(y_t)\) lies in \(Y\) only if it is \(y_{t+1}\). So a failed edge
gives one point \(T(y_t)\) outside \(Y\), where \(g_Y=1\), and one point
\(y_{t+1}\) of \(Y\) with no predecessor, where \(g_Y=-1\); and \(g_Y=0\)
elsewhere.

**Statement 3.** Sum \(\log_2(y_{t+1}/T(y_t))\) over the cycle. Since
\(\log_2T(y)-\log_2y=-1+w(\alpha+\log_2(1+1/(3y)))\) for \(y\) of parity
\(w\), the sum is \(N-\alpha K-\delta\) with
\(0\le\delta\le(1+\ln N)/(3\ln2)\), the \(y_t\) being distinct positive
integers. An exact edge contributes 0. An edge that fails only the ceiling
has \(y_{t+1}=T(y_t)-2^B\) and \(T(y_t)<3\cdot2^{B-1}\), so its ratio is
below \(1/3\) and it contributes at most \(-\alpha\). An edge with a wrong
letter contributes at most \(B\). Hence
\(\alpha C_0\le\alpha K-N+\delta+BU\), and with \(|K-N/\alpha|\le F\)

\[
 E=C_0+U\le\Big(1+\frac B\alpha\Big)U+F+\frac{1+\ln N}{3\alpha\ln2}.
\]

Multiply by \(B/N\). The last two terms tend to 0, so Statement 1 gives
\(B^2U/N\to\infty\).

**Statement 2.** *First letters of cells.* Any \(c\le M\) successive cells hold
\(c(a+\beta)=cLK_0/N\) ones up to 1, by the choice of the \(e_i\), and
\(|K_0-N/\alpha|\le2\). The exchanges change the count by at most 2, at the
two ends. So the number of ones in \(c\) whole cells is within 5 of
\(cL/\alpha\). Write \(\rho_t=3^{J_t}/2^t\), counted from a first letter of
a cell. Then \(\rho\) at any two first letters of cells, at most one lap
apart, has a ratio in \([3^{-5},3^5]\).

*Arcs.* Fix \(0<h<1/2\), put \(m=\lfloor hn\rfloor\), and take the \(M\)
arcs of \(2m\) cells that start at a first letter of a cell. For a word
\(v\) let \(H_v\ge1\) be the largest value of \(\rho\) over the prefixes of
the cell \(1^d0v000\). With either free letter the largest value in the
cell lies in \([H_v,3H_v]\). Every sequence of \(2m\le n\) words occurs in
equally many arcs, so exchanging the two halves shows that in at least
\(M/2\) arcs the largest \(H_v\) of the first \(m\) cells is at least that
of the last \(m\). In such an arc let \(t_0\) be the time of the largest
\(\rho\) in a cell of the first half with the largest \(H_v\). Then every
later time \(s\) of the arc has

\[
 \rho_s/\rho_{t_0}\le3^6=729,\qquad\rho_{t_0}/\rho_s\le3^{L+5}.
\]

*Wraps.* Suppose that no edge of the arc has a wrong letter. Then
\(y_{t+1}=T(y_t)-2^Bc_t\) with \(c_t\in\{0,1\}\) on the arc. Dividing by
\(\rho_{t+1}\) and adding from \(t_0\) to the end \(b\) of the arc,

\[
 2^B\sum_{t_0\le t<b}c_t\frac{\rho_{t_0}}{\rho_{t+1}}
 =y_{t_0}-y_b\frac{\rho_{t_0}}{\rho_b}
 +\frac12\sum_{t_0\le t<b}w_t\frac{\rho_{t_0}}{\rho_{t+1}}
 \le2^B+B\,3^{L+5}.
\]

Each edge with \(c_t=1\) contributes at least \(2^B/729\) on the left, and
\(B3^{L+5}=o(2^B)\). So for large \(L\) the arc has at most 1458 such
edges after \(t_0\), and every other edge after \(t_0\) is exact. The
\(mL\) edges of the second half therefore hold at least
\((mL-1458)/1459\) successive exact edges, which is more than \(\tau'B\)
for \(\tau'=h/5836\) and large \(L\), because \(mL/B\to h\).

*The count.* By the Lemma with \(\tau'\), at most
\(2^{(s^*-\tau'\Delta)B+o(B)}\) positions start \(\lfloor\tau'B\rfloor\)
exact edges, and a position lies in \(2m\) arcs. That accounts for \(o(M)\)
arcs. So at least \(M/2-o(M)\) arcs have an edge with a wrong letter, each
such edge lies in \(2m\) arcs, and \(2mU\ge M/2-o(M)\). Hence
\(\liminf BU/N\ge1/(4h)\) for every \(h\). The restriction on the
fractional part of \(L/\alpha\) is that of the second barrier:
\(\beta\) is that fractional part less \((1+\{N/\alpha\})/M\), so it lies
in \([1/5,4/5]\) for large \(L\) and the ten cells of each group there hold
two unequal free letters.

## Computed

The tapes below have a de Bruijn order \(n\) far smaller than \(L\), so
they illustrate the two tests and not the limits. They were built for this
page, with the balanced free letters, the words \(v\) in the order of their
binary values and the de Bruijn sequence of an Euler circuit that takes the
least unused word first. Every edge was tested by integer arithmetic, and
\(\sum_zg_Y(z)^2=2E\) was checked on each.

| \(L\), \(n\), \(B\) | \(N\) | \(K\) | exact | ceiling only | letter only | both | \(E\) | \(U\) | \(BE/N\) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15, 2, 60 | 1500 | 945 | 630 | 124 | 581 | 165 | 870 | 746 | 34.80 |
| 15, 3, 75 | 15000 | 9462 | 5915 | 1550 | 5949 | 1586 | 9085 | 7535 | 45.42... |
| 20, 2, 80 | 98000 | 61830 | 38445 | 10287 | 38824 | 10444 | 59555 | 49268 | 48.61... |

The first row is the tape of the lead's replay. After the exchanges of the
second barrier in its six groups it has 606, 134, 591 and 169 edges of the
four kinds, so \(E=894\), the count that the lead reports, and the six
edges that the exchanges force to fail are those at
\(t=13,268,493,733,973,1213\). The working text and the second reader
have the same eight counts and the same six edges. The second reader's
tapes at the two larger sizes follow other de Bruijn orders, and have
\(E=9096\) and, after the exchanges, \(E=59350\).

## What the statements say and what they do not give

- **What they add to the second barrier.** That barrier shows that a list
  can pass every congruence test and still not be a segment, and it gets
  \(\lfloor N/(4B)\rfloor\) failed edges by arranging the free letters.
  Here the failed edges exceed any multiple of \(N/B\), without an
  arrangement, and for the balanced letters so do the edges that fail the
  letter test alone. So no window of a fixed multiple of \(B\) edges is
  typically exact on these lists.
- **Where the integers enter.** The Lemma uses \(0<x<2^B\) to put
  \(R(w)/2^\Lambda\) in one arc at 0. For a rational \(x=a'/b'\) with odd
  \(b'\) the same residue has \(b'R=a'+k2^\Lambda\), and the arc is moved
  by \(k/b'\). The cycle of \(T\) through \(19/5\) has the letters 11100,
  the residue \(R=23\) modulo 32, and \(5\cdot23=19+3\cdot32\). So the
  statements do not pass to the rational cycle of the second barrier whose
  residues the \(y_t\) are: that cycle has no failed edge.
- **No rate and no threshold.** The separation step rests on the Subspace
  Theorem, and neither a size from which a ratio exceeds a given bound nor
  a rate is obtained. Whether \(E/N\) stays above a positive constant is
  not decided; on the three tapes above it is near \(0.6\).
- **Not \(BU/N\) for arbitrary letters.** For free letters of bounded
  excess the bound for the wrong letters is \(B^2U/N\) only. The second
  reader notes that a critical total alone does not give the bound on the
  first letters of cells that Statement 2 uses: at \(L=15\), with all the
  free ones in the first cells, ten cells have a ratio above \(3^5\).
- **No orbit.** The lists are not segments, and the statements are about
  them. The working text also holds a saving in the exponent of L13495
  for segments. The page on the strict saving under H1 reports it, with
  the judgment of another reader; the reader of these statements read it
  for context only.

## What the second reader checked

A second reader judged that the three statements stand, with the Subspace
Theorem as the one outside premise. It made the quantifiers exact: the
orders are the cyclic de Bruijn orders, the limits are uniform in the order
and the letters, and Statement 2 holds for any disjoint exchanges of
adjacent free letters. It went through the edge test, the Lemma step by
step, the profiles of a tape and the three deductions, and wrote two
programs. One decodes every \(y_t\) and tests every edge on the first tape
above, before and after the exchanges, and on four more tapes with
\(N=15000\) or \(98000\). The other computes the signed sum of four words
at every residue for the lengths up to 13 and every weight, checks the
separation on 72 pieces at \(B=255,440,2115\), and checks the kernel, the
fourth moments and Hölder's inequality on a profile with \(B=57\). It also
ran the controls of the second bullet, the maps \(5x+1\) and \(3x-1\), and
general 2-adic starts, to find where each hypothesis is used. The full
tapes with \(n=L\) were treated by the argument and sampled, not
enumerated.
