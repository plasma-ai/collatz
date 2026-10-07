---
name: theory/g0_cycles/L588_corner_window_word_faithfulness/_proof
title: 'Candidate proof: descent word-faithfulness above the envelope floor'
desc: |
  Expansion, the positive-carry sign branch, the above-floor carry bound, the
  complete upper one-sided continued-fraction envelope, the exact
  corner-window floor, and the frame-free sub-horizon envelope.
tags: []
sources: []
created: 2026-07-29T22:10:33Z
updated: 2026-10-07T20:08:11Z
---

# Candidate proof: descent word-faithfulness above the envelope floor

***

**Candidate proof; its adversarial audits (see the card's Standing) refuted
the dossier as stated on scope surfaces only.** The argument is self-contained
apart from its transparent finite exact-arithmetic leg, `evidence/main.py`. It
consumes no other claim as a premise and assigns itself no tier. For
orientation only, the map conventions match L1 and L2 (both tier 1), the
expansion below is the identity package also recorded by L369, and the
corner formula is consistent with L371 (both author-recorded, tier 0).
Every fact used is nevertheless derived here; these are contextual reads, so
the card correctly declares
`depends_on: []`. No part of L573–L575 is used.

Write

\[
 \alpha=\log_2 3,\qquad
 \varepsilon_i=c_i-i\alpha,\qquad
 r_i=\frac{\rho_i}{3^i},\qquad
 \mu_j=\min_{0\le i<j}x_i .
\]

## 1. Expansion and the sign-site

The defining Syracuse step is \(2^{a_{i+1}}x_{i+1}=3x_i+1\). Multiplying by
\(2^{c_i}\) and inducting gives

\[
 2^{c_j}x_j=3^j x+\rho_j,\tag{1}
\]

where

\[
 \rho_0=0,\qquad
 \rho_{i+1}=3\rho_i+2^{c_i},\qquad
 \rho_j=\sum_{i=0}^{j-1}3^{j-1-i}2^{c_i}.\tag{2}
\]

Indeed (1) is trivial at \(j=0\), and if it holds at \(i\) then

\[
 2^{c_{i+1}}x_{i+1}=2^{c_i}(3x_i+1)=3(3^i x+\rho_i)+2^{c_i}.
\]

Every term of (2) is positive for \(j\ge1\). This is precisely where the \(+1\)
enters the transfer.

If \(2^{c_j}<3^j\), (1) gives

\[
 x_j-x=\frac{(3^j-2^{c_j})x+\rho_j}{2^{c_j}}>0,\tag{3}
\]

using only \(x\ge1\) and \(\rho_j>0\). Thus word ascent implies integer ascent
with no size and no prefix hypothesis. Since \(2^{c_j}=3^j\) is impossible for
\(j\ge1\), integer descent can occur only at a word-descent index — so the
implication "integer descent \(\Rightarrow\) word descent" is likewise
unconditional.

At a word-descent index, rearranging (1) instead gives the exact threshold
equivalence

\[
 x_j<x
 \quad\Longleftrightarrow\quad
 x>\frac{\rho_j}{2^{c_j}-3^j}
 =\frac{r_j}{2^{\varepsilon_j}-1}.\tag{4}
\]

The rest of the proof puts that threshold below \(x\).

## 2. A prefix floor makes the carry linear

Divide (1) by \(3^i\), and (2) by \(3^{i+1}\):

\[
 2^{\varepsilon_i}x_i=x+r_i,\qquad
 r_{i+1}=r_i+\tfrac13\,2^{\varepsilon_i}.\tag{5}
\]

Let \(\mu=\mu_j\) be the prefix minimum. By definition \(x_i\ge\mu\) for
\(0\le i<j\), so the first identity in (5) gives, with no hypothesis whatsoever,

\[
 2^{\varepsilon_i}=\frac{x+r_i}{x_i}\le\frac{x+r_i}{\mu}
 \qquad(0\le i<j).
\]

Therefore, with \(b=1+\dfrac1{3\mu}\),

\[
 r_{i+1}\le b\,r_i+\frac{x}{3\mu},\qquad r_0=0,
\]

and iterating the geometric recursion (each term of the sum is at most its
largest, since \(b>1\)),

\[
 r_j\le\frac{x}{3\mu}\sum_{h=0}^{j-1}b^{h}
 \le\frac{x\,j}{3\mu}\,b^{\,j-1}
 \le\frac{x\,j}{3\mu}\exp\!\left(\frac{j-1}{3\mu}\right).\tag{6}
\]

Put

\[
 J=137528045312,\qquad
 X_w=8320000000000000000000,\qquad
 M=1+\frac6{10^{12}} .
\]

If \(\mu>X_w\) and \(j<J\), set \(u=\dfrac{J-2}{3X_w}\). Then \(0<u<1\), and the
elementary series comparison \(e^u\le\sum_{n\ge0}u^n=(1-u)^{-1}\), together with
the exact rational comparison checked by `evidence/main.py`, gives

\[
 \exp\!\left(\frac{j-1}{3\mu}\right)\le e^{u}\le\frac1{1-u}<M,
 \qquad\text{hence}\qquad
 r_j<\frac{x\,jM}{3\mu}.\tag{7}
\]

This is the only place the prefix floor is used. Taking \(\mu\ge x\) recovers
the pre-descent form \(r_j<jM/3\); the general \(\mu\) is what lets the prefix
dip below \(x\) without losing the bound.

## 3. A self-contained upper-approximation lemma

For an integer \(n\ge1\) put \(\delta(n)=\lceil n\alpha\rceil-n\alpha\in(0,1)\).
The following elementary lattice lemma is the Diophantine core.

**Lemma.** Let \(U=(q,p)\) and \(L=(s,r)\) be lattice points with
\(q\ge1\), \(s\ge1\),

\[
 d=p-q\alpha>0,\qquad \lambda=s\alpha-r>0,\qquad |ps-rq|=1 .
\]

Then

\[
 1\le n<q+s\quad\Longrightarrow\quad \delta(n)\ge d.\tag{8}
\]

**Proof.** Put \(P=(n,\lceil n\alpha\rceil)\). Unimodularity makes \(\{U,L\}\)
a basis of \(\mathbb Z^2\), so there are unique integers \(u,v\) with
\(P=uU+vL\), and

\[
 \delta(n)=u\,d-v\,\lambda .
\]

Suppose \(0<\delta(n)<d\). If \(u\le0\), then positivity forces \(v<0\), whence
\(n=uq+vs<0\) because \(q,s\ge1\) — impossible. Thus \(u\ge1\). If \(v\le0\),
then \(ud-v\lambda\ge d\), again impossible. Hence \(v\ge1\), so
\(n=uq+vs\ge q+s\), contradicting the hypothesis. \(\square\)

The positivity of the two denominators is used exactly twice, in the two
displayed inequalities on \(n\); in every application below \(q\) and \(s\) are
continued-fraction denominators of \(\alpha\), hence at least \(1\).

The same case walk gives a strictly stronger conclusion at one extra line, and
it is what sharpens the envelope in section 5.

**Lemma (refined).** Under the same hypotheses, for \(1\le n<q+s\),

\[
 \delta(n)\ \ge\ \left\lceil\frac nq\right\rceil d.\tag{8'}
\]

**Proof.** Put \(k=\lceil n/q\rceil\ge1\) and suppose \(\delta(n)<kd\). As
above \(u\le0\) forces \(n<0\) and \(v\ge1\) forces \(n\ge q+s\); so \(v\le0\),
whence \(\delta(n)=ud-v\lambda\ge ud\) and therefore \(ud<kd\), i.e.
\(u\le k-1\). Then \(n=uq+vs\le uq\le(k-1)q\). But \(k=\lceil n/q\rceil\) means
\(n>(k-1)q\) — a contradiction. \(\square\)

Taking \(k=1\) recovers (8). Note that (8') also forces \(kd<1\) for every
\(k\) arising in the range, since \(\delta(n)<1\) always; the evidence asserts
that as a consistency check on the whole ladder.

## 4. Why the certified ladder is complete

Let \(p_n/q_n\) be the continued-fraction convergents of \(\alpha\), indexed
from \(0\). Since \(p_0/q_0=1<\alpha\), the odd-indexed convergents are upper
and the even-indexed are lower. For odd \(n\), the upper intermediate points
leading to the next odd convergent are

\[
 U_{n,k}=(q_n+kq_{n+1},\,p_n+kp_{n+1}),\qquad 0\le k\le a_{n+2},
\]

whose errors \(d_n-k\lambda_{n+1}\) (with
\(\lambda_{n+1}=q_{n+1}\alpha-p_{n+1}>0\)) decrease in \(k\) and reach
\(d_{n+2}\) at \(k=a_{n+2}\), so every one of them is upper.

For \(0\le k<a_{n+2}\) take \(L=(q_{n+1},p_{n+1})\). Consecutive upper rungs are
\(U_{n,k}\) and \(U_{n,k}+L=U_{n,k+1}\), and

\[
 \left|\det(U_{n,k},L)\right|=\left|p_nq_{n+1}-p_{n+1}q_n\right|=1 .
\]

The lemma therefore bounds \(\delta(j)\) below by the error at \(U_{n,k}\) for
**every** \(j\) short of the next rung. At \(k=a_{n+2}\) one reaches the next
odd convergent and the lower partner switches to the next even convergent, with
\(q+s=q_{n+2}\) at the last rung of the old block and \(q=q_{n+2}\) at the first
rung of the new one — so the half-open denominator stretches
\([q_t,q_{t+1})\) meet without a gap across a block change as well as inside a
block. Starting from the first rung \(q=1\), they therefore partition every
positive integer below any chosen upper rung, and no unlisted small-error
denominator can hide between rungs. That partition property — first rung \(1\),
each stretch ending where the next begins — is asserted by the evidence, not
merely implied by the construction.

The evidence builds a rigorous interval for \(\alpha\), extracts the
continued-fraction prefix only when both interval endpoints have the same floor,
and checks every sign and determinant. It certifies

\[
 q_{23}=137528045312=J
\]

as an upper convergent, and \((q_{43},p_{43})=(K,A)\) as the corner pair. The
complete ladder below \(J\) has \(44\) stretches; the last two are

\[
\begin{array}{c|c|c}
q& q_{\rm next}&p-q\alpha\\ \hline
6586818670&72057431991&1.46045827\ldots\times10^{-11}\\
72057431991&137528045312&7.95053381\ldots\times10^{-12}.
\end{array}
\]

The full table, with directed rational error intervals rather than rounded
values, is printed by the evidence. As a redundant finite anchor, an
independent scaled-integer scan finds the strict running minima of
\(\delta(j)\) exactly at the ladder denominators predicted by the
construction — and since a non-minimum index satisfies
\(\delta(j)\ge\delta(q_t)=d_t\) by the definition of a running minimum, a
completed scan to limit \(N\) finitely verifies the stretch inequality
\(\delta(j)\ge d_t\), the exact input of section 5, for every \(j\le N\),
independently of the lemma. The scan works on the \(2^{96}\)-scaled proxy
\(s_j=(jP)\bmod 2^{96}\) with \(P/2^{96}\le\alpha\), whose distance to
\(2^{96}\delta(j)\) is below \(j+1\); every deciding comparison must clear the
margin \(2(N+1)\) in scaled units, from above for a record and from below for
a non-record, and any proxy value inside the margin aborts the run rather than
guessing. The default scan runs to \(10^6\), whose last record is \(190537\);
at that reach \(8\) of the \(44\) stretches have no finite anchor. The
evidence's `--deep-anchor` option pushes the same predicate further —
\(6586818670\) reaches ladder rung \(43\) of \(44\) in about ten core-minutes,
and \(137528045311\), the full horizon, costs a few core-hours
(`--anchor-workers` splits the range over processes; the chunks are merged
exactly, so the result is independent of the worker count). At the full reach
every one of the \(44\) stretches carries a finite anchor: the running minima
over the whole range \(1\le j<J\) land exactly on the \(44\) rungs, so the
Diophantine inequality the envelope consumes is finitely verified over its
entire domain. The lemma remains the proof; the full-reach scan removes it as
a single point of failure below \(J\). The refined form (8') is separately
exhausted on every index below \(10^6\).

## 5. Assembly of the certified threshold envelope

At a word-descent index \(c_j\) is an integer exceeding \(j\alpha\), hence

\[
 \varepsilon_j=c_j-j\alpha\ge\lceil j\alpha\rceil-j\alpha=\delta(j).\tag{9}
\]

For \(z\ge0\), \(2^z-1=e^{z\ln2}-1\ge z\ln2\). On a ladder stretch
\([q_t,q_{t+1})\), sections 3–4 give \(\delta(j)\ge d_t=p_t-q_t\alpha\).
Consequently, by (4), (7) and (9), at a word-descent index \(j<J\) whose prefix
minimum satisfies \(\mu=\mu_j>X_w\),

\[
 \frac{\rho_j}{2^{c_j}-3^j}
 =\frac{r_j}{2^{\varepsilon_j}-1}
 <\frac{x}{\mu}\cdot\frac{jM/3}{d_t\ln2}
 \le\frac{x}{\mu}\,B_t,
 \qquad
 B_t:=\frac{(q_{t+1}-1)M}{3\,d_t\ln2}.\tag{10}
\]

This reduces the theorem to \(44\) exact rational comparisons. To make them
reproducible rather than dependent on remembered decimal digits, the evidence
uses

\[
\begin{aligned}
\ln2&=\sum_{k=1}^{700}\frac1{k2^k}+R_{2},&
0<R_2&\le\frac1{701\cdot2^{700}},\\
\ln(3/2)&=\sum_{k=1}^{700}\frac1{k3^k}+R_{3},&
0<R_3&\le\frac1{701\cdot2\cdot3^{700}},
\end{aligned}
\]

and \(\alpha=1+\ln(3/2)/\ln2\), always choosing the outward endpoint that makes
\(d_t\ln2\) smaller. Every decision is therefore an integer/Fraction
comparison. The certified maximum is on the final stretch:

\[
 \Theta^{*}:=\max_t B_t
 <8.318562151294\times10^{21}
 <8320000000000000000000=X_w,\tag{11}
\]

with an exact certified margin exceeding \(1.4378\times10^{18}\). The decimals
in (11) are display only; the script asserts the unrounded rational inequality.

By (10) and (11), if \(\mu_j>X_w\) then

\[
 \frac{\rho_j}{2^{c_j}-3^j}\le\frac{x}{\mu_j}\Theta^{*}<\frac{x}{\mu_j}\,\mu_j=x,
\]

so word descent in that frame implies integer descent. The converse is the
unconditional half of section 1. This proves items 1 and 2 of the statement,
subject to the announced audit. The pre-descent frame is the case
\(\mu_j\ge x\); conversely, for \(x\) above the corner floor \(T'\) of section 6
the frame tolerates a dip, since \(\mu_j\ge x/1.35>T'/1.35>X_w\) — the exact
comparison \(T'>1.35\,X_w\) is certified by the evidence.

**Sharpening by the refined lemma.** The bound (10) pairs the stretch's
*largest* index with its *smallest* error, which is lossy because the two are
attained at opposite ends. Using (8') instead of (8),

\[
 \frac{j}{2^{\varepsilon_j}-1}
 \le\frac{j}{\lceil j/q_t\rceil\,d_t\ln2}
 \le\frac{q_t}{d_t\ln2},
\]

since \(j/\lceil j/q_t\rceil\le q_t\). The stretch's largest index is therefore
replaced by its smallest, giving

\[
 \Theta^{**}:=\max_t\frac{q_t\,M_s}{3\,d_t\ln2}
 <4.3585\times10^{21},
\]

an improvement on \(\Theta^{*}\) by the certified factor \(1.9085893\ldots\).

The first consequence is robustness rather than reach. At the recorded floor
\(X_w\), (11) holds by a hair: \(X_w/\Theta^{*}=1.00017\ldots\), i.e. the
deciding comparison clears its cutoff by \(0.017\%\). With the refined bound at
the same floor the headroom becomes \(X_w/\Theta^{**}=1.9089\ldots\) — better
than \(90\%\). Any auditor weighing how much the ladder and the log enclosures
must be trusted should weigh the refined form, where the margin is wide, rather
than (11), where it is thin. The evidence asserts both headroom figures.

The second consequence is reach. Here \(M_s\) is the carry multiplier evaluated
at the sharpened floor \(X_s=4400000000000000000000\); a lower floor makes the
multiplier larger, so the floor must dominate the maximum computed with its own
multiplier. That self-consistency holds — the evidence asserts
\(\Theta^{**}<X_s\) with \(M_s\) computed at \(X_s\) itself — so item 2
holds verbatim with \(X_w\) replaced by \(X_s\), and a corner-window prefix may
then dip by a factor up to \(T'/X_s>2.55\). The statement is recorded at the
floor \(X_w\), which the door's bar names and which \(X_s<X_w\) implies a
fortiori. \(X_s\) is a round value, not the infimum: any floor above about
\(4.36\times10^{21}\) is self-consistent, and sharpness of the floor is not
claimed.

**A word-level form of the frame.** The frame's hypothesis is about orbit
values, but (1) converts it into a condition on the word alone. Since
\(\rho_i\ge0\),

\[
 x_i=\frac{3^ix+\rho_i}{2^{c_i}}\ \ge\ \frac{3^ix}{2^{c_i}}=x\,2^{-\varepsilon_i}
\]

(equality exactly at \(i=0\), where \(\rho_0=0\) and \(\varepsilon_0=0\)), so
with \(E_j=\max_{0\le i<j}\varepsilon_i\ge0\) we get \(\mu_j\ge x\,2^{-E_j}\).
Hence:

> **Corollary.** Let \(x\) be odd and \(1\le j<J\). If
> \(x\,3^i>X_w\,2^{c_i}\) for every \(0\le i<j\) — equivalently
> \(x>X_w\,2^{E_j}\) — then \(x_j<x\iff2^{c_j}>3^j\).

The hypothesis is an exact integer comparison between \(x\) and the prefix
weights \(c_0,\dots,c_{j-1}\): it needs no orbit iteration and no per-index
threshold, only the word and the one number \(x\). It is the exact frame
condition \(3^ix+\rho_i>X_w2^{c_i}\) with the positive carry dropped, so it is
conservative in the safe direction. For \(x\) above the corner floor it holds
whenever \(E_j<\log_2 1.35=0.4329\ldots\).

For the first-descent corollary, suppose \(x>X_w\) — the hypothesis is
load-bearing, not decorative: \(x=1\) has word descent at \(j=1\) and no
integer-descent index at all — and suppose either first descent occurs before
\(J\). Before the first integer descent every \(x_i\ge x\), and the frame's
hypothesis \(x_i>X_w\) then follows from \(x>X_w\); at a word-ascent index no
integer descent is possible by (3). The equivalence just proved therefore
prevents either predicate from occurring first, and the two indices coincide.

## 6. Exact corner-window endpoints

For the corner constants \(K,A\), put

\[
 \Lambda=A\ln2-K\ln3=(A-K)\ln2-K\ln(3/2).
\]

The series enclosures certify

\[
 0<\Lambda=8.900755224566\ldots\times10^{-23}<1 .
\]

Thus \(2^A-3^K=3^K(e^{\Lambda}-1)>0\), and

\[
 T'=\frac{3^K-2^K}{2^A-3^K}=\frac{1-(2/3)^K}{e^{\Lambda}-1}.\tag{12}
\]

For \(0<z<1\),

\[
 z+\frac{z^2}{2}\le e^z-1\le z+\frac{z^2}{2}+\frac{z^3}{6(1-z)},
\]

because \(1/n!\le1/6\) for \(n\ge3\); both sides are increasing in \(z\), so the
enclosure may be applied outward at the certified endpoints of \(\Lambda\).
Using

\[
 (2/3)^3<\tfrac12,\qquad \lfloor K/3\rfloor>1000
 \quad\Longrightarrow\quad (2/3)^K<2^{-1000},
\]

this gives a rational interval for (12) whose two endpoint floors agree:

\[
 \left\lfloor T'\right\rfloor=11235001691093021257301.\tag{13}
\]

The integer in (13) and the resulting odd population
\((X_\ast-\lfloor T'\rfloor)/2=2999278727230463750030\) are both already on the
record in L370 (tier 0, author-recorded); the derivation here is independent
and agrees to the last digit, which the evidence asserts as a cross-check.

The same enclosure certifies \(T'>X_w\) and \(T'>1.35\,X_w\). Since the
integer in (13) is odd, the least odd integer strictly above \(T'\) is
\(11235001691093021257303\) — a conclusion insensitive to whether the rational
\(T'\) happens to be an integer. The upper endpoint
\(17233559145553948757361\) is odd and lies below \(2^{74}\). This proves the
explicit corner-window clause.

## 7. Scope, sharpness, and the horizon

**The frame cannot be removed from the unrestricted statement.** Direct exact
iteration gives

\[
 x=165,\quad x_1=31<165,\quad x_{17}=167>165,\quad c_{17}=27,
\]

so \(j=17\) is a word-descent index but not an integer-descent index after the
earlier dip. This is an executable assertion in the evidence, and it refutes
agreement over all odd \(x\ge1\) with no frame.

It does **not** bear on item 2, whose frame is a floor at \(X_w\), and it cannot
be lifted to do so: the witness's exact threshold is

\[
 \frac{\rho_{17}}{2^{27}-3^{17}}=\frac{1106233681}{5077565}=217.86\ldots,
\]

so by (4) every \(x\equiv165\pmod{2^{28}}\) exceeding \(218\) — in particular
every such \(x\) above \(X_w\), which shares all \(17\) letters because the
first \(j\) letters are pinned by \(x\bmod2^{c_j+1}\) — descends at \(j=17\).
This too is executable in the evidence. Section 8 deletes the frame outright
on the initial sub-horizon \(1\le j\le122\); at the remaining indices
\(123\le j<J\), frame deletion is **open**. What is proved about the
obstruction there is this: without a floor, (5) yields nothing better than
\(r_{i+1}\le r_i+(x+r_i)/3\), which grows geometrically, so the method of
section 2 has no frame-free analog. Beyond that, a *heuristic* estimate —
assuming the normalized carry \(r_j=\frac13\sum_{i<j}2^{\varepsilon_i}\) is
dominated by the term at the prefix minimum, so that
\(r_j\approx x/(3\mu_j)\) — suggests a counterexample would need
\(\mu_j\lesssim1/(3(2^{\varepsilon_j}-1))\), i.e. for \(\varepsilon_j\) as small
as the ladder allows below \(J\), an orbit that dips to order \(10^{10}\) and
climbs back above \(10^{22}\). That is a heuristic and not an obstruction
theorem; it is recorded only to say why no search for a witness was mounted.
Neither direction is claimed.

At the other boundary, \(x=1,j=1\) has \(\rho_1=1\), \(2^{c_1}-3=1\), and
\(x_1=x\): the threshold in (4) is attained, so the comparison there must be
strict. That witness is about strictness of the comparison, not about the size
of the floor; sharpness of \(X_w\) and of \(\Theta^{*}\) is not claimed.

The horizon is strict, and it is the largest this mechanism admits. At
\(j=J=q_{23}\) the new upper-convergent error is

\[
 p_{23}-J\alpha=1.296484925663\ldots\times10^{-12},
\]

and the analog of (10) is about \(5.1013\times10^{22}\), above the corner
floor. Because that rung sits at \(J\) itself, every horizon beyond \(J\)
inherits it, so no larger horizon can be certified this way. This does not
disprove faithfulness at or beyond \(J\); it shows the envelope used here no
longer establishes it. Extension needs a different mechanism and is not
claimed.

## 8. Deleting the frame on an initial sub-horizon

Section 2's carry bound is linear in \(1/\mu\) and therefore has no
frame-free analog. A different bound does, on an initial segment of the
horizon: drop the orbit entirely and bound the carry over all words a window
input could realize.

Fix \(j\ge1\) and \(c=c_j\). Since
\(\rho_j=\sum_{i<j}3^{\,j-1-i}2^{c_i}\) is strictly increasing in every
\(2^{c_i}\), it suffices to bound each \(2^{c_i}\) from above. Two exact
constraints do so:

1. **Chain.** \(c_0=0\), and each of the \(j-i\) letters after step \(i\)
   contributes at least \(1\), so \(c_i\le c-(j-i)\).
2. **Realizability.** \(x_i\ge1\) with \(2^{c_i}x_i=3^ix+\rho_i\) gives
   \(2^{c_i}\le 3^ix+\rho_i\); and \(\rho_i\le x(4^i-3^i)\) by induction
   (\(\rho_0=0\); and
   \(\rho_{i+1}=3\rho_i+2^{c_i}\le 3x(4^i-3^i)+3^ix+x(4^i-3^i)
   =x(4^{i+1}-3^{i+1})\)), whence \(2^{c_i}\le 4^ix\).

Hence for every odd \(x\le X^{*}\) realizing any length-\(j\) word of
total weight \(c\),

\[
 \rho_j\ \le\ \mathrm{RHO}(j,c)\ :=\ 3^{\,j-1}
 +\sum_{i=1}^{j-1}3^{\,j-1-i}\min\!\left(2^{\,c-(j-i)},\,4^iX^{*}\right),
\]

the \(i=0\) term being exactly \(3^{\,j-1}\) because \(2^{c_0}=1\), with
\(X^{*}=17233559145553948757361\) the window ceiling. The admissible \(c\)
at index \(j\) are those with \(3^j<2^c\le 4^jX^{*}\) — word descent, and
realizability at \(i=j\).

By (4) a word-descent index \(j\) is an integer-descent index for a given
\(x\) exactly when \(x>\rho_j/(2^{c_j}-3^j)\). So if

\[
 \mathrm{RHO}(j,c)\ <\ T'_{\mathrm{odd}}\,(2^c-3^j)
 \qquad\text{for every admissible }c,
\]

with \(T'_{\mathrm{odd}}=11235001691093021257303\) the odd window floor,
then every odd window \(x\) satisfies
\(x\ge T'_{\mathrm{odd}}>\rho_j/(2^{c_j}-3^j)\) and descends at \(j\)
whenever it word-descends there. Together with section 1's unconditional
ascent branch, both predicates then agree at \(j\) for every window input,
with no hypothesis on the prefix.

The test is a finite exact integer comparison. It passes at every
\(1\le j\le122\) and first fails at \(j=123\), \(c=195\) — the smallest
admissible weight there — where the envelope reaches about
\(9.0\times10^{22}\) against a floor near \(1.1\times10^{22}\);
`evidence/main.py` runs it. Representative worst cases: \(j=41\) at the
convergent \(c=65\); \(j=121\) at \(c=192\), clearing the floor by less
than a factor \(1.2\) — the tightest index of the sub-horizon; \(j=122\) at
\(c=194\), clearing it by a factor about \(1.97\).

The failure at \(j=123\) is the method's ceiling, not the term-wise
relaxation's. The extremal cap-feasible weight assignment at \((123,195)\) is
\((c-j+1,1,\dots,1)\) — chain caps met with equality, and the realizability
cap holds at every \(i\) since \(2^{c-j+1}=2^{73}\le4X^{*}\) — and its
carry is exactly

\[
 3^{122}+\sum_{i=1}^{122}3^{\,122-i}\,2^{\,72+i}
 \;=\;3^{122}+2^{195}\!\left((3/2)^{122}-1\right)
 \;=\;3^{122}\bigl(1+2^{73}\bigr)-2^{195}
 \;\ge\;T'_{\mathrm{odd}}\,\bigl(2^{195}-3^{123}\bigr).
\]

Every upper envelope derived from the chain and realizability caps alone must
dominate that assignment, so every such envelope fails the test at
\((123,195)\): deleting the frame past \(j=122\) by a residue-blind
word-level bound of this shape is impossible whatever its constants. That is
all that is proved; that every route past \(j=122\) needs residue-class
information is not. (For scale, the chain carry
runs as \((3/2)^{\,j-1}\), and exactly
\((3/2)^{125}<T'_{\mathrm{odd}}\le(3/2)^{126}\).)

Past the ceiling the obstruction is arithmetic rather than analytic: a
word-descent index \(j\ge123\) has \(2^{c_j}>3^{123}>2^{194}\), so
\(c_j\ge195\), and the odd integers realizing a given length-\(j\) word
form one residue class of modulus \(2^{c_j+1}\ge2^{196}\) — the first
\(j\) letters are pinned by \(x\bmod2^{c_j+1}\) — while the whole corner
window is \(5998557454460927500058<2^{73}\) wide. Such a class meets the
window in at most one integer, and its modulus exceeds the window's width by a
factor of at least \(2^{123}\): a frame-free failure past \(j=122\) would
be an isolated lattice point, which is why no window search can exhibit one
and no density argument can exclude one. Neither direction is claimed.

## Evidence

Run:

```sh
python3 evidence/main.py
```

The default run is the full exact check. It prints the complete ladder with its
partition property and maximum, certifies (13), scans the first million
denominators as a redundant ladder anchor, verifies (1) on deterministic orbit
samples, checks first-descent threshold semantics for every odd \(x\le20000\),
checks the above-floor carry bound and the relaxed threshold envelope of (10) on
complete orbit prefixes with \(\mu\) taken as the running prefix minimum,
confirms the word-level frame criterion at five floors, certifies §8's
realizable-word envelope at every index through \(122\) with its exact first
failure and cap-ceiling at \((123,195)\), the \((3/2)\) bracket, the
residue-class modulus, and a window brute-force cross-check at small \(j\),
and executes the
\(3x-1\) sign control, the \(x=1\) boundary, and the frame-deletion witness
together with its non-lifting certificate. Exit \(0\)
means all printed assertions passed; committed output carries no evidentiary
weight.
