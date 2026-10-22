---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/scalar_shift_moments
title: Scalar shifts and the quadratic moment boundary
desc: |
  A scalar shift retains the complete conductor and has an exact dyadic
  carry polynomial. Maximizing its valuation need not minimize its norm.
  Direct quadratic moments avoid the norm rank cost, but a fixed-direction
  bound fails and complete relation optimization returns a denominator test.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T14:44:51Z
---

# Scalar shifts and the quadratic moment boundary

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/scalar_shift_moments/evidence/_index|evidence/]]: Exact fixed-word checks of the complete scalar pencil, dyadic carry
polynomials, a certified all-integer shift minimum, direct quadratic
controls, and the full integer-relation moment image with attaining vectors.

***

This is author-recorded work by Plasma AI. It attacks the missing strict
scalar estimate in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/all_cut_cancellation/_index|all-cut
construction]], first by varying its scalar term before the full norm,
then by taking a direct quadratic evaluation instead of that norm.
Both operations retain the original conductor. Neither supplies a
uniform exclusion on the exact integral complement of the
[combined sketch](../../../../whole_conductor_sketch.md).
No period floor, external theorem or new verification tier is used.

## The complete scalar pencil

Use the all-cut notation

\[
 S(T)=T^K-2^A,\quad R=\mathbb Z[T]/(S),\quad
 \eta=T\bmod S,\quad h=3-\eta,\quad \Delta=2^A-3^K.
\]

The letters are positive, \(K\ge2\), and the word is nonconstant.
The ordered numerator and cofactor polynomials satisfy

\[
 B_i=(3-T)\Gamma_i-a_iS,\qquad
 a_i=B_i(3)/\Delta,\qquad
 2^{e_i}a_{i+1}=3a_i+1.
                                                        \tag{1}
\]

Set \(\beta_i=B_i(\eta)\), \(\gamma_i=\Gamma_i(\eta)\).
The whole multiplication norm has \(N(h)=-\Delta\).
Global denominator one makes every \(a_i\) and every coefficient
of \(\Gamma_i\) an integer. For the algebraic identities and
controls only, signed rational cycles are also allowed.
Write \(q=|\Delta|/\gcd(|\Delta|,B_0(3))\) for the common
reduced positive denominator of the states; the cyclic numerator
identities preserve it because 2 and 3 are units modulo \(\Delta\).

Let \(f=\gcd(B_0,S)\) be monic. The all-cut construction provides
integers \(\lambda_i,c\), with \(c\ne0\), such that

\[
 \sum_i\lambda_iB_i=c(T-3)f,\qquad
 \sum_i\lambda_i a_i=0,\qquad
 \sum_i\lambda_i\Gamma_i=-cf.                            \tag{2}
\]

At full cut rank this is the primitive one-dimensional direction.
At rank loss, retain the chosen denominator-cleared rational solution;
no minimal-coefficient or full integer-kernel claim is made for it.

Define

\[
 \Psi=\sum_i\lambda_i\beta_i^2,\qquad
 \Upsilon=\sum_i\lambda_i\gamma_i^2,\qquad
 X_b=\Psi+b h^2=h^2(\Upsilon+b),\qquad P(b)=N(X_b).
                                                        \tag{3}
\]

Here \(P\in\mathbb Z[b]\), of degree \(K\) and leading
coefficient \(\Delta^2\). For \(b\in\mathbb Z[1/2]\)
with \(P(b)\ne0\), put

\[
 J_b=P(b)/2^{v_2(P(b))}\in\mathbb Z\setminus\{0\}.
                                                        \tag{4}
\]

Write \(\operatorname{odd}(x)=x/2^{v_2(x)}\) for nonzero rational
\(x\); in (4) this is an odd integer.

On global denominator one, \(\Upsilon\in R\), so
\(P(b)=\Delta^2N(\Upsilon+b)\), and
\(\Delta^2\mid J_b\). Indeed every coefficient of \(P\)
is then divisible by \(\Delta^2\). The intended sufficient
output remains \(0<|J_b|<\Delta^2\). No proper field or
conductor component has been selected.

The constant shift removes the inherited common-factor zero:
at a root \(z\) of \(f\), \(X_b(z)=b(3-z)^2\ne0\)
when \(b\ne0\). Other zeros must still be checked. There is a
simple complete nonvanishing choice, without any coprime restriction.
Every state is a dyadic unit. At every dyadic root of \(S\),
the displayed coefficients of \(\Gamma_i\) have term valuations
at least \(K-1\), since \(A/K\ge1\) and every prefix
of length \(j\) has exponent sum at least \(j\). Thus
\(v_2(\Upsilon(z))\ge2(K-1)>0\). The choice \(b=1\)
makes every \(\Upsilon(z)+1\) a unit and \(v_2P(1)=0\).
This repairs nonvanishing for this pencil, but gives no smallness.

## Exact dyadic carries and their quantitative limit

Suppose \(\gcd(K,A)=1\), and write the reduced representative
\(\Upsilon=\sum_{j<K}y_j\eta^j\), with a nonconstant term.
Put

\[
 \mu=\min_{1\le j<K,\ y_j\ne0}
             \bigl(v_2(y_j)+jA/K\bigr),\qquad
 B=\lceil\mu\rceil,\qquad V=K\mu.
                                                        \tag{5}
\]

The nonconstant valuations have distinct, nonzero fractional parts.
At every root the least term is therefore unique, including in the
presence of a rational scalar. With \(v_2(0)=+\infty\),

\[
 v_2P(b)=K\min\{v_2(y_0+b),\mu\}.                       \tag{6}
\]

In particular every rational shift is nonzero on this cell, \(V\)
is an integer, and \(V\) is the maximal possible valuation.
Choose the centered integer \(b_0\equiv-y_0\pmod{2^B}\).
The residue exists because \(y_0\) has odd denominator. Then

\[
 |b_0|\le2^{B-1},\qquad y_0+b_0=2^Bm_0.
                                                        \tag{7}
\]

On \(q=1\), \(m_0\) is an ordinary integer. For a rational
word it need only have odd denominator. Define the exact carry
polynomial

\[
 \Phi(t)=\frac{P(b_0+2^Bt)}{\Delta^2 2^V}
        =2^{-V}N\!\left(\sum_{j=1}^{K-1}y_j\eta^j
                                      +2^B(m_0+t)\right).
                                                        \tag{8}
\]

Its constant coefficient is a dyadic unit; every nonconstant
coefficient has positive dyadic valuation. To see the latter assertion,
write the norm as a product over all roots. Each unshifted factor has
valuation \(\mu\). The coefficient of \(t^r\), after division
by \(2^V\), has valuation at least \(r(B-\mu)>0\).
These coefficients are rational, so their integer-valued valuations
are at least one. On \(q=1\), the unnormalized norm polynomial
has ordinary integer coefficients. Hence

\[
 \Phi\in\mathbb Z[t],\qquad \Phi(0)\text{ odd},\qquad
 \Phi(t)-\Phi(0)\in2\mathbb Z[t],\qquad
 [t^K]\Phi=2^{KB-V}.                                    \tag{9}
\]

The integer carry is a genuine global input, but it has supplied no
smallness bound. Replacing \(b_0\) by \(b_0+2^Bt\) lets
\(m_0+t\) run through *all* integers on \(q=1\).
In particular exact centering \(b=-y_0\) is allowed there;
it simply evaluates the same integral norm at carry zero. An estimate
for (8) below one must use further restrictions from the actual
positive unit-forcing word. Merely using integer carries or maximizing
(6) does not give that estimate.

The coefficientwise absolute-value product also fails to supply it.
If \(y_j\eta^j\) is the unique least dyadic term, its contribution
alone to that product, divided by \(2^{K\mu}\), is
\(\operatorname{odd}(|y_j|)^K\ge1\) on \(q=1\).
Here \(|z|^K=2^A\) supplies exactly the exponent \(Aj\).
The scalar term gives the same lower floor when it is least, using
the actual normalization \(2^{K v_2(y_0+b)}\) in that case.
This is a lower bound on that *majorant*, not a lower bound on the
actual norm without the integral premise. A signed estimate remains
unproved.

If \(\Upsilon\) is constant, global integrality makes it an
integer, and the pencil gives zero or a normalized norm at least
\(\Delta^2\). If \(\gcd(K,A)>1\), equal fractional
valuations can occur, so (5)--(9) are not asserted there. The complete
pencil, transfer and unit-shift nonvanishing above still apply.
These exceptions have not been discarded from the target.

## A fixed control decides the scalar-rounding proposal

For the primitive positive word \((1,2,2)\),

\[
 \Delta=5,\quad (a_i)=(23,37,29)/5,\quad
 \lambda=(4,3,-7),\quad c=-8,
\]
\[
 \Upsilon=(72768+22976\eta+7232\eta^2)/25,
\]
\[
 P(b)=25b^3+218304b^2-2641920b+8650752.
                                                        \tag{10}
\]

Here \(\mu=23/3\), \(B=8\), \(b_0=-64\), and
\(m_0=278/25\). The exact polynomial in (8) is

\[
       \Phi(t)=(50t^3+1668t^2-924t+127)/25.               \tag{11}
\]

The maximal-valuation centered shift gives
\(|J_{-64}|/\Delta^2=127/25\). But the exact minimum over
**all integer** shifts is

\[
        \min_{b\in\mathbb Z}|J_b|/\Delta^2=33/25,
                  \qquad\text{attained at }b=0.           \tag{12}
\]

The [finite evidence](evidence/_index.md) certifies the infinite
tails and the remaining window. Equation (6) bounds the valuation
by 23. For \(t=|b|\ge20000\),

\[
 |P(b)|\ge t^2\left(25t-218304-2641920/t-8650752/t^2\right)
                                      >33\cdot2^{23}.
\]

The bracket is positive and increasing there. Exact evaluation at
every integer in \([-20000,20000]\) gives the minimum odd part 33.
This is a fixed-word theorem, not a uniform search bound. It covers
integer shifts, not all dyadic rational shifts. It refutes both an
automatic integer-shift saving based only on positivity and \(a_i>3\), and the
claim that maximizing the dyadic valuation always minimizes the
normalized norm. It does not refute a theorem using \(q=1\).

The signed integral control \((1,2)\) has
\(\Upsilon=-1188-420\eta\), \(\eta^2=8\),
\(P(b)=b^2-2376b+144\), and
\(\Phi(t)=2t^2-296t-73\), with integer carry \(m_0=-74\).
It prevents replacing the missing positive-integral estimate by an
integrality-only argument. It is outside the positive target.

## Direct moments remove the norm rank cost

A different attempt is to evaluate the *unreduced* quadratic directly:

\[
 M_\lambda=\sum_i\lambda_i a_i^2,\qquad
 N_\lambda=\sum_i\lambda_i B_i(3)^2=\Delta^2M_\lambda.
                                                        \tag{13}
\]

For integral \(\lambda\), \(N_\lambda\) is an integer.
On \(q=1\), \(M_\lambda\) is integral and stripping powers
of two from \(N_\lambda\) retains \(\Delta^2\). Unlike
(3), this transfer takes no degree-\(K\) norm. The attempted
sufficient estimate is

\[
        0<|M_\lambda|/2^{v_2(M_\lambda)}<1.               \tag{14}
\]

The all-cut direction preserves \(\sum\lambda_i a_i=0\).
It gives normalized moments \(21/25\), \(165/169\), and
\(2079/3481\) on the positive rational controls
\((1,2,2)\), \((1,2,1,2,2)\), and \((1,1,1,3,1,3)\).
Those small signed values motivated testing (14), not asserting it.

The unrestricted fixed-direction assertion is false. For \((3,1,1)\),

\[
 \Delta=5,\quad (a_i)=(49,19,31)/5,\quad
 2B_0+3B_1-5B_2=12(T-3),
\]
\[
 M_{(2,3,-5)}=216/5,
          \qquad M_{(2,3,-5)}/2^{v_2(M_{(2,3,-5)})}=27/5>1.
                                                        \tag{15}
\]

Every state is positive and greater than 3, the word is primitive,
\(K<A<2K\), and all rows have forcing one. Its denominator is
5, so it is a counterexample to that relaxed assertion, not an
integral survivor. On full rank, a different cyclic cut only permutes
the primitive direction, up to sign. It does not repair this example.

## Complete relation optimization returns the denominator test

One can enlarge the direction in (13) to every integer relation
\(\lambda\cdot a=0\). The resulting optimum is exact, with
no rank restriction. These directions need not satisfy the particular
degree restriction in (2): the direct transfer (13) holds for every
integer \(\lambda\). The linear relation is kept to test a repair
of the cancellation construction. Write \(a_i=p_i/q\), using the
common reduced positive denominator. The unit rows give

\[
 2^{e_i}p_{i+1}=3p_i+q,\qquad \gcd_i p_i=1.
                                                        \tag{16}
\]

Indeed a common numerator divisor would divide \(q\) by the row
equation, contrary to reducedness. All \(p_i\) are odd. Put

\[
 d=\gcd_{i<j}|p_ip_j(p_j-p_i)|.
                                                        \tag{17}
\]

For nonconstant states \(d>0\), and

\[
 \left\{\sum_i\lambda_i p_i^2:
                \lambda\in\mathbb Z^K,\ \lambda\cdot p=0\right\}
                       =d\mathbb Z.                       \tag{18}
\]

For a proof, choose an integer vector \(u\) with \(u\cdot p=1\).
The vectors \(v_i=\mathbf e_i-p_i u\) generate the entire integer
kernel of \(p\). Their quadratic images are
\(p_i^2-p_i(u\cdot p^{(2)})\). The gcd of these images is
the gcd of the two-row minors of \([p;p^{(2)}]\). Indeed each
image is an integer combination of those minors after expanding
\(u\cdot p=1\); conversely, writing the images as \(z_i\),
one has \(p_ip_j(p_j-p_i)=p_i z_j-p_j z_i\).
Integer Bezout coefficients for those images construct a relation
attaining \(d\). Its coefficient sizes are not declared bounded.

Since \(q\) is odd, (18) gives the exact minimum

\[
 \min_{\lambda\cdot p=0,\ M_\lambda\ne0}
       \frac{|M_\lambda|}{2^{v_2(M_\lambda)}}
                           =\frac{\operatorname{odd}(d)}{q^2}.
                                                        \tag{19}
\]

Nonvanishing is available unless the states are all equal: the
quadratic row is proportional to the nonzero linear row exactly in
that case. This handles the full relation space even when the cut
matrix loses rank. Allowing these directions supplies no coefficient
height bound for a simultaneous norm argument.

There is a sharper description for **odd \(K\)**. In that case

\[
                 d=\gcd_i|p_i-p_0|.                     \tag{20}
\]

To prove it, fix a prime power \(\ell^v\mid d\). Since the
numerators are primitive, one is a unit modulo \(\ell\), and
(17) implies \(p_i(p_i-c)=0\pmod{\ell^v}\), where \(c\)
is that unit numerator. The factors differ by a unit, so every
\(p_i\) is either zero or \(c\) modulo \(\ell^v\).
If \(\ell\mid q\), a zero
propagates forward by (16), contradicting primitivity. At \(\ell=2\)
all numerators are already units. For odd \(\ell\nmid q\),
if both residue values occur, a transition \(c\) to zero forces
\(3c+q=0\); thereafter every \(c\) goes to zero and every
zero goes to \(c\). Such a cyclic sequence has even length.
For odd \(K\) only the constant residue remains, proving that
\(d\) divides every difference. The reverse divisibility is
immediate from (17).

For a nonconstant word let
\(r=\gcd_i(e_i-\min_j e_j)>0\). Reduction of (16) modulo
(20), using the invertibility of \(p_0\), gives

\[
 d\mid 2^{\min_i e_i}(2^r-1),\qquad
                   \operatorname{odd}(d)\mid2^r-1.
                                                        \tag{21}
\]

Consequently, when \(K\) is odd and \(r=1\), the optimum in
(19) is **exactly \(1/q^2\)**. The proposed strict saving is
then equivalent to \(q>1\), rather than an easier sufficient
arithmetic condition. On \(q=1\), the optimum is exactly one.
The seven-letter negative integral control
\((1,1,1,2,1,1,4)\), with states
\((-17,-25,-37,-55,-41,-61,-91)\), attains that boundary.
It is not a positive counterexample.

The even-period exception in (20) is essential. For \((1,2)\),
\(p=(-5,-7)\), one has \(d=70\) but difference gcd 2.
Modulo 5 or 7 the two-valued alternating case occurs. Formula (19)
still holds and gives 35. Constant states have \(d=0\) and
only zero moments; they are not silently placed in (19).

## Post-mortem and the whole-domain obligation

The scalar shift is a real change of operation: it can introduce
dyadic cancellation missing from the fixed scalar, and it removes
the old common-factor zeros. The exact carry polynomial uses global
integrality, but no inequality using positive unit forcing was obtained.
The fixed control (10)--(12) shows why optimizing valuation or trying
another centered representative cannot be treated as that inequality.
Noncoprime cells and arbitrary dyadic shifts retain their stated scope;
no finite control settles them.

The direct moment removes the norm's rank cost and keeps full-conductor
divisibility. Its fixed-direction saving fails by (15). Enlarging to
the complete integer relation space repairs choice and nonvanishing,
but (19)--(21) expose the arithmetic content: on the named odd-period
cells the optimized inequality is exactly the original denominator
question. No restriction from positivity has discharged it. Enlarging
the parameter search or finding more kernel vectors is therefore not
a replacement sketch with an easier hardest link.

No new integral class is excluded and no hardest whole-domain link
moved. The exact complement remains
\(\Omega\setminus(\mathcal E\cup\mathcal F)\), with all twelve
sufficient structural classes and source qualifications of the combined
sketch unchanged. A retry needs a proved positive, integral, unit-forcing
estimate for an actual signed resultant, or another operation yielding
a nonzero strict original-conductor certificate. A lattice-image identity,
global integrality by itself, or an equivalent optimized denominator
test does not supply that missing estimate. No credible easier
replacement is asserted by these attempts.
