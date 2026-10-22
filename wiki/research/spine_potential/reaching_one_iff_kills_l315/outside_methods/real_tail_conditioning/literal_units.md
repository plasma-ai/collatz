---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/literal_units
desc: |
  Literal coefficient cancellation and integral inverse truncation have
  exact contact and content laws, but their primitive heights lose on the
  entire H1 ramp. Positive integral quotient rigidity also fails its
  absolute-error hypothesis. These are scoped failed proof constructions.
tags: []
sources: []
created: 2026-10-21T01:44:29Z
updated: 2026-10-21T01:44:29Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/literal_units

***

The target is positive-natural H1 exclusion, the missing step in the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/_index|G1-K proof map]].
The constructions here attempt that theorem by producing a short integer
auxiliary or by forcing rigidity of the positive integral quotient.
Their deciding tests are exact asymptotic height bounds and necessary
algebraic hypotheses. All arguments are author-recorded by Plasma AI.
None proves the target theorem.

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/carrier_control|changed-carrier test]]
shows that coefficient units cannot be discarded. The first two
constructions below retain the literal coefficients, but their proposed
word-based height laws fail on the whole H1 ramp
\[
F(X)=\sum_{j\geq0}3^jX^{k_j},\qquad
k_j=5+7j+j(j-1)/2,\qquad q=2/3.
\tag{1}
\]
Its entire-future H1 status is proved in the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/positional_controls|positional controls]].
It has a convergent positive real series. No positive natural realization
of this word is asserted. Thus these failures do not refute an estimate
that additionally uses natural integer normalization.

## Cancel the next literal coefficient

Fix \(j\geq2\), and put
\[
s=k_j-k_{j-1}=j+6,\qquad D=k_{j-1}+1,\qquad M=k_j+s.
\]
Use the exact coefficient ratio three to set
\[
Q_j=1-3X^s,
\qquad
P_j=\sum_{i=0}^{j-1}3^iX^{k_i}
       -\sum_{i=0}^{j-2}3^{i+1}X^{k_i+s}.
\tag{2}
\]
The top term of \(P_j\) is \(-3^{j-1}X^D\), since
\(k_{j-2}+s=k_{j-1}+1\). The term at \(k_j\) cancels
exactly. The next shifted term occurs at \(k_j+s\), one position
before the next unshifted zero \(k_{j+1}=k_j+s+1\). Therefore
\[
Q_jF-P_j=-3^{j+1}X^M+O(X^{M+1}).
\tag{3}
\]
Both degrees are at most \(D\), and the first error is odd.
The denominator also has a good real direction:
\[
\theta(Q_j)=\frac{1-3q^s}{1+3q^s}>\frac12.
\tag{4}
\]
This is literal arithmetic cancellation with exact nonvanishing, not
just a support or valuation estimate.

It still loses to primitive height. Set
\(A=3^DP_j(q)\), \(B=3^DQ_j(q)\),
\(\gamma=\gcd(A,B)\), and \((a,b)=(A,B)/\gamma\).
In \(A\), the top negative term has ternary valuation \(j-1\).
Every other term has greater valuation: the positive terms have their
minimum \(j\) at index \(j-1\), and the earlier negative terms
also have greater valuation. Thus
\[
v_3(A)=j-1,
\qquad
B=3^{D-s+1}(3^{s-1}-2^s).
\tag{5}
\]
Here \(D-s+1>j-1\), and the parenthesis is positive and prime
to three. Consequently
\(\gamma=3^{j-1}\eta\), where
\(\eta\mid3^{s-1}-2^s\), and
\[
b\geq3^{D-s-j+2}
  =3^{j^2/2+7j/2-4}.
\tag{6}
\]
Meanwhile \(M=j^2/2+15j/2+11\). In particular
\[
\log\frac{\max(|a|,|b|)}{2^M}
 \geq\frac{j^2}{2}\log(3/2)+O(j)\longrightarrow+\infty.
\tag{7}
\]
All common content is paid in (6); no extra odd gcd can remove this
lower bound. The operation gains contact and preserves exact error,
but its stated entire H1 family fails the required height law.

### Multiplying neighboring cancellation operators does not iterate the gain

One proposed repair is
\(Q_j^*=(1-3X^{s+1})Q_j\). Keep numerator degree at most \(D\)
and take the truncation of \(Q_j^*F\) through degree \(D\).
For \(j\geq3\), the denominator degree \(2s+1\) is also at
most \(D\). The first discarded term is already
\[
\operatorname{coeff}_{X^{D+1}}(Q_j^*F)=-3^{j-1}\ne0.
\tag{8}
\]
To see this, multiply (3) by \(1-3X^{s+1}\). The old residual
begins later than \(D+1\). Among terms of \(P_j\) whose
shift by \(s+1\) exceeds \(D\), the first is
\(3^{j-2}X^{k_{j-2}}\), and
\(k_{j-2}+s+1=D+1\). No other term contributes there.
So the product loses the former contact rather than extending it.
Increasing degree can absorb this defect, but must be charged anew;
independent multiplication does not supply a contact-preserving update.

**Post-mortem.** The literal ratio three does permit exact cancellation.
The lost quantity is the prefix height: a gap-sized gain and its
ternary content cannot pay for a prefix whose length is quadratic in
the gap. Independent gap operators also create earlier residual terms.
Neither more instances of (2) nor multiplication of the same operators
repairs this supplier. A coordinated construction must control its
new residual support and global content together.

## Invert the integer series before clearing evaluation denominators

There is another way to preserve integrality without solving a rational
linear system. Write
\[
U(X)=F(X)/X^5=1+\sum_{i\geq1}3^iX^{h_i},
\qquad h_i=k_i-5=(i^2+13i)/2,
\qquad R(X)=1/U(X)=\sum_{k\geq0}r_kX^k.
\tag{9}
\]
The inverse has integer coefficients and constant one. Its weighted
absolute norm is bounded, because
\[
\sum_{i\geq1}3^iq^{h_i}
 \leq\frac{3q^7}{1-3q^8}=\frac{384}{1931}<\frac15.
\tag{10}
\]
The geometric formal expansion of the inverse therefore converges
absolutely in this norm. Every truncation \(Q_D=\sum_{k\leq D}r_kX^k\)
satisfies
\[
\|Q_D\|_q<\frac54,\qquad Q_D(q)>\frac34,
\qquad\theta(Q_D)>\frac35.
\tag{11}
\]
Taking \(P=X^5\) gives contact at least \(D+6\). This attempts
to obtain the short row from a uniformly bounded integral inverse.
Both evaluated polynomials are positive, so the target value at any
positive natural seed is already nonzero. The missing requirement
for this construction is height, not root avoidance.

At the exact degrees \(D=h_j\), the evaluation content is also
computable. A term contributing to \(r_k\) is a signed power
\(3^{i_1+\cdots+i_v}\), with
\(h_{i_1}+\cdots+h_{i_v}=k\). If its weight is
\(w=i_1+\cdots+i_v\), then
\[
h_{i_1}+\cdots+h_{i_v}\leq h_w,
\]
with equality only for one part. Thus at \(k=h_j\), the unique
term of weight at most \(j\) is \(-3^j\). It follows that
\[
v_3(r_{h_j})=j.                           \tag{12}
\]
For every lower degree \(k<D\), every contributing term of
weight \(w\) has \(D-k+w>j\). This is immediate if \(w\geq j\);
otherwise use \(k\leq h_w\) and \(h_j-h_w>j-w\).
Consequently the top term uniquely determines the ternary valuation
of the cleared denominator:
\[
v_3(3^DQ_D(q))=j.
\tag{13}
\]
The cleared numerator is \(32\,3^{D-5}\), while the denominator
is odd. Their **full** common content is therefore exactly \(3^j\).
Equations (11)--(13) give the primitive height lower bound
\[
H_D\geq b_D>\frac34\,3^{D-j}.             \tag{14}
\]

Let \(t>D\) be the first nonzero coefficient of \(R\) after the
truncation. Its existence by \(h_{j+1}\) follows from (12).
The first error in \(Q_DF-X^5\) is in degree \(M=t+5\), so
\[
D+6\leq M\leq h_{j+1}+5=D+j+12.
\tag{15}
\]
Combining (14)--(15),
\[
\log(H_D/2^M)
 \geq D\log(3/2)-j\log6-O(1)\longrightarrow+\infty,
\tag{16}
\]
because \(D=(j^2+13j)/2\).

**Post-mortem.** The integral inverse repairs denominator-clearing of
coefficient vectors and gives a uniformly good real angle. Clearing
the rational evaluation still costs essentially \(3^D\), whereas
the exact full content removes only \(3^j\). Its formal contact
is essentially \(D\), so this family cannot supply the proposed
height bound. The result concerns these degrees and their certified
formal contacts; it does not rule out other rational auxiliaries,
additional specialization cancellation, or an argument using natural
normalization to exclude this word.

The exact checker replays representative cases. Here \(b\) is the
bit length of primitive height, and \(M-b\) is the conservative
height margin.

| Construction | \(j\) | \(D\) | \(M\) | \(b\) | \(M-b\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Single literal cancellation | 2 | 13 | 28 | 19 | 9 |
| Single literal cancellation | 10 | 105 | 136 | 153 | -17 |
| Single literal cancellation | 32 | 688 | 763 | 1042 | -279 |
| Integral inverse | 2 | 15 | 26 | 21 | 5 |
| Integral inverse | 10 | 115 | 121 | 167 | -46 |
| Integral inverse | 32 | 720 | 726 | 1091 | -365 |

The deciding failures are (7), (8) and (16), not the finite table.

## Try integer recurrence rigidity on the positive quotient

This attempt keeps the hypothetical natural seed as well as the literal
units. For any integer sequence \(z_k\), the condition
\[
z_k-C(3/2)^k\longrightarrow0
\tag{17}
\]
forces \(C=0\). Indeed \(2z_{k+1}-3z_k\) is an integer tending
to zero, hence eventually zero. An eventual sequence with
\(2z_{k+1}=3z_k\) makes its first integer divisible by every
power of two, so all its terms vanish. Equation (17) then gives
\(C=0\). No outside recurrence theorem is needed.

For a hypothetical natural H1 seed, the positive integral quotient
\[
G(X)=\frac{F(X)+n+1}{2-3X}=\sum_{k\geq0}g_kX^k
\]
has integer coefficients. Let \(r=3/2\), \(L=n+1+F_{\mathbb R}(q)\),
and \(C=L/2>0\). Exact coefficient summation gives
\[
g_k=\frac{r^k}{2}\bigl(L-\epsilon_{k+1}\bigr),
\qquad Cr^k-g_k=\frac{r^k}{2}\epsilon_{k+1}.
\tag{18}
\]
The real-tail bound proves that the error divided by \(r^k\)
tends to zero. It does not prove (17). In fact, immediately before
every zero position \(k_j\geq1\), positivity of the tail gives
\[
Cr^{k_j-1}-g_{k_j-1}
 \geq\frac{r^{k_j-1}}2\,3^jq^{k_j}
 =3^{j-1}.                               \tag{19}
\]
There are infinitely many zeros, so the absolute error is unbounded
along these positions. This uses the literal units on the actual
hypothetical orbit; it does not replace them by the altered model.

**Post-mortem.** The exact integer-rigidity lemma would contradict
\(C>0\), but its necessary absolute-error hypothesis is not supplied.
The inhomogeneous impulses at the zeros grow as \(3^j\), even
though their normalized real sum converges. Dropping those impulses
or treating relative convergence as absolute convergence is the failed
step. A new recurrence argument must retain their full arithmetic and
intervening gaps. Neither this failure nor the earlier row bounds
settles a signed determinant estimate for the actual quotient.

## Remaining combined obligation

Two distinct relaxations have now been tested. Discarding coefficient
units permits the changed-carrier integer model. Keeping the literal
units but deriving height from H1 words alone permits the ramp failures
of the specified cancellation and inverse constructions. The positive
natural normalization must interact with those units in the missing
estimate; placing their separate consequences side by side does not
provide that interaction.

The exact-error option still needs the height of its own row, or a
bound on its actual signed normalized value. The independent smaller
merger route still needs availability at one fixed natural H1 seed.
The proof map retains both obligations. No source hypothesis, normal
row estimate, finite high-depth prefix, or failed construction is
promoted into either conclusion.
