---
name: theory/g1_tower/L3893_formal_inverse_growth/_proof
desc: "Fixed formal H1 words with bounded source and full real envelopes have exponential inverse tails, including after a fixed-factor repair."
tags: []
sources: []
created: 2026-10-28T04:10:04Z
updated: 2026-10-28T04:10:04Z
---

# theory/g1_tower/L3893_formal_inverse_growth/_proof

***

This author-recorded construction concerns formal words and their real
chart recurrences. It is not an integer orbit satisfying H1.
Depth at a time is the remaining odd-run length, zero at an even
letter; present domination means the score \(3d_t-2t\) dominates
all later scores. H1 here is the tending form: eventually every
present-dominated time has depth exceeding each prescribed bound.

## Two fixed words and their complete source

For \(j\ge1\), let \(d_j=8+\lfloor\log_2j\rfloor\), and concatenate
\[
 \mathrm{odd}^{d_j},\ \mathrm{even},\ \mathrm{odd},\
 \mathrm{even}^{e_j}.
\]
Use either \(e_j=2\) for every \(j\), or \(e_j=2,3\) for odd, even
\(j\), respectively. Write
\[
 N_j=\sum_{i=1}^j d_i+j-1,\quad
 B_1=1,\quad B_{j+1}=2^{e_j+1}B_j,\quad
 c_j=2(2^{e_j}-1).
\]
The whole positive source, with \(f_0=0\), is
\[
 f(q)=\sum_{j\ge1}B_jq^{N_j}(1+c_jq).                 \tag{1}
\]
In the fixed case \(B_j=8^{j-1}\) and \(c_j=6\).
In the alternating case the factors are \(8,16\) and \(c_j=6,14\).
All source coefficients, including the second deposit of each pair,
are retained.

Let \(T_j\) be the time of the deep-run start. Consecutive deep
scores strictly decrease, since \(d_{j+1}-d_j\in\{0,1\}\) and
\(T_{j+1}-T_j=d_j+e_j+2\). The shallow depth-one anchor is
dominated by the next deep anchor: their score difference is
\(3d_{j+1}-2e_j-5>0\). Every deep anchor is therefore
present-dominated. At its even exit the greatest future score,
relative to that exit, is
\[
 Q_j=3d_{j+1}-2(e_j+2)\ge3d_j-10\longrightarrow\infty.
\]
A point with remaining depth \(r\) in the deep run is
present-dominated exactly when \(5r\ge Q_j\); compare its score
to the next deep anchor, which dominates every subsequent anchor.
No shallow or even point is present-dominated. Thus these are fixed
formal tending-H1 words, not merely words with unbounded depths.

Put \(x=2/3\). Since \(N_j\ge8+9(j-1)\), summing (1) gives
\[
 S_\infty=f(x)\le
 \begin{cases}
 5x^8/(1-8x^9)=3840/15587,&e_j=2,\\
 (1+14x)x^8/(1-16x^9)=7936/11491,&e_j\text{ alternating}.
 \end{cases}                                                   \tag{2}
\]
Both bounds are below one.

The real chart starts at \(Y=256\), evolves by \(R\mapsto aR/2\)
at an odd letter and \(R\mapsto(R+\eta)/2\) at an even letter.
At a deep start, its rescaling \(h_j=2^{T_j}/3^{O_j}\) is at most
\(C^{j-1}\), with \(C=8x^9\) or \(16x^9<1/2\).
Since \(2^{d_j}\le256j\),
\[
 h_j2^{d_j}\le256jC^{j-1}\le256.
\]
The complete positive price \(Y+S_j\ge256\) proves
\(R_{T_j}\ge2^{d_j}\).
At \(j\ge2\) even the larger right side is below \(214\), whereas
the signed price is at least \(256-7936/11491>255\).
The \(j=1\) signed case has price exactly \(256\).
Odd steps increase \(R\) while lowering the remaining depth;
the shallow anchor and each intervening even step lie between
these large positive endpoint values. Hence the full real
envelope \(R_t\ge2^{d_t}\) holds at every time in both signs.
Five has smaller rescaling factors, and \(Y=256\equiv1\bmod3\)
is admissible for its chart. These formal envelope statements
therefore also hold in that control.

The positive-three bank does not realize the word: the integer
seed \(255\) has eight initial odd steps followed by five evens,
whereas (1) prescribes one even. This explicit mismatch is the
integrality boundary.

## Fixed pair: exponential inverse and a successful local repair

At a pivot \(n=N_j\), the normalized infinite tail is
\[
 t(q)=(1+6q)H_j(q),\qquad
 H_j(q)=1+\sum_{k\ge1}8^kq^{N_{j+k}-N_j}.
\]
Its exponent differences are at least \(9k\).
For \(v=1/H_j\), expansion as a formal geometric series, with
absolute convergence at \(1/6\), gives
\[
 \sum_{\ell\ge1}|v_\ell|6^{-\ell}
 \le\frac{8}{6^9-16}=\delta=\frac1{1259710}.
\]
Therefore \(g=1/t\) satisfies, for every \(m\ge0\),
\[
 g_m=(-6)^m\sum_{\ell=0}^m v_\ell(-1/6)^\ell,\qquad
 |g_m|\ge(1-\delta)6^m.                                \tag{3}
\]
Its weighted inverse norm at \(2/3\) grows at least as \(4^m\).
H1 plus bounded source price and the full real envelope alone
cannot imply a subexponential inverse-tail estimate.

Removing the factor \(1+6q\) repairs this particular inverse.
At \(x=2/3\), the same absolute geometric-series argument gives
\[
 \sum_{m\ge0}|v_m|x^m
 \le\frac{1-8x^9}{1-16x^9}=\frac{15587}{11491}.        \tag{4}
\]
It is not a free transformation of the original contact problem.
If \(f=(1+6q)h\) and \(\deg P,\deg C\le n\) with
\(Pf-C=0\bmod q^{2n}\), then \(((1+6q)P,C)\) is a
mixed-degree pair for \(h\), of numerator degree at most \(n+1\)
and the same contact order. With evaluation scaled by \(a^{n+1}\),
\[
 (u',v')=((a+12)u,av),\quad Y'=\frac{aY}{a+12},\quad
 Y'u'+v'=a(Yu+v),
\]
and the weighted one-norm costs satisfy
\[
 D_{n+1}((1+6q)P)\le(a+12)D_n(P).                      \tag{5}
\]
All these factors are odd. The new bank can be rational, the new
source need not be legal, and the new numerator must remain divisible
by \(1+6q\). The restricted image and its full content must be paid
when recovering the original problem.

## Alternating pair: the fixed-factor repair also fails

At an odd-\(j\) pivot of the alternating word write
\[
 t(q)=1+6q+u(q),\qquad D=N_{j+1}-N_j\ge9.
\]
The remaining coefficients are nonnegative. Bounding their scale
ratios by \(16\) and their ordinal separations by \(9\) gives
\[
 u(1/5)\le\epsilon=
 \frac{304}{5(5^9-16)}=\frac{304}{9765545}.
\]
Set \(b_m=(-1)^mg_m\), where \(g=1/t\).
Assuming preceding ratios are at least five, the inverse recurrence
perturbs \(b_m/b_{m-1}\) from six by at most
\(\sum_s u_s5^{-(s-1)}\le5\epsilon<1\).
Starting with \(b_0=1\), induction therefore proves
\[
 5\le b_m/b_{m-1}\le7,\qquad b_m\ge5^m.                \tag{6}
\]
This justifies the positivity used in the induction itself.

The deflated inverse \(g'=(1+6q)g=1-ug\) still grows
exponentially. Its first later pair is \(8q^D(1+14q)\).
For \(m\ge D+1\) that pair contributes, in absolute value,
at least \(8(14-7)b_{m-D-1}=56b_{m-D-1}\).
For each subsequent pair, use the ratio lower bound five to
compare its earlier \(b\)-coefficient with \(b_{m-D-1}\).
The two coefficients within a pair cost at most \(5+14=19\),
while successive scales increase by at most \(16\) and distances
by at least nine. Their combined absolute contribution is at most
\[
 \frac{19\cdot8\cdot16}{5^9-16}b_{m-D-1}
 <b_{m-D-1}.
\]
The estimate also bounds the case where only the first member of
a pair has appeared. Consequently
\[
 |g'_m|\ge55\,5^{m-D-1}\qquad(m\ge D+1).               \tag{7}
\]
Since \(D=O(\log N_j)\), the truncated weighted inverse still
has an exponential rate along odd-\(j\) pivots.

These inverse bounds do not lower-bound the complete nonroot
minimum after odd saturation. Exact tests at \(n=28,61,72\)
in the fixed word, and \(n=28,50,72\) in the alternating word,
give strict bank-mismatch certificates at \(Y=256\), despite
the large inverse. The matrix and arithmetic recovery must be
estimated together. Changing \(a\) only changes the weighted bases
in (3), (6) to \(12/a,10/a\); this obstruction is not specific
to positive three and yields no integer-orbit exclusion.
