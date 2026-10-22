---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/auxiliary_series
desc: |
  An integer zero series, primitive polynomial-value certificates,
  exact coefficient-lattice saturation, and the positive integral
  quotient equivalent to a natural seed. Natural H1 forces odd
  Hankel orders and Padé families without binary loss. Normal rows
  can vanish at the target; a companion removes that obstruction,
  while its whole-H1 size bound remains open.
tags: []
sources: []
created: 2026-10-20T22:41:28Z
updated: 2026-10-20T22:41:28Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/auxiliary_series

***

This is an author-recorded replacement construction by Plasma AI for
the [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/_index|whole-H1 exclusion]].
It cancels formal coefficients before evaluating the series. It is
not a Veronese lift of the completion pairs. Its finite certificates
and conditional criterion do not prove the exclusion.

## The zero series and the integer target

For an infinite binary word, let \(k_0<k_1<\cdots\) enumerate its
zeros, starting at index zero, and put
\[
F_w(X)=\sum_j3^jX^{k_j}=\sum_{k\geq0}c_kX^k,
\qquad q=2/3.
\tag{1}
\]
An eventually all-one word gives a polynomial. At a zero position
\(k_j\), the prefix one-count is \(O_{k_j}=k_j-j\). Thus the
completion update telescopes in \(\mathbb Q_2\) to the unique
2-adic seed \(\nu(w)\) with parity word \(w\):
\[
\nu(w)=-1-F_w(q).                          \tag{2}
\]
Every coefficient is an integer, so the specialization converges
2-adically. There is no assertion that an infinite real sum has the
same value. A positive natural seed \(n\) would give
\(F_w(q)=-(n+1)\).

## A primitive auxiliary certificate

Choose integer polynomials \(P_0,\ldots,P_R\) of degrees at most
\(D\), with
\[
H(X):=\sum_{j=0}^R P_j(X)F_w(X)^j\in X^M\mathbb Z[\![X]\!].
\tag{3}
\]
Set
\[
A_j=(-1)^j3^D P_j(q)\in\mathbb Z.
\]
If not all \(A_j\) vanish, put \(g=\gcd(A_0,\ldots,A_R)>0\),
\(a_j=A_j/g\), \(E=M-v_2(g)\), and
\[
K(Y)=\sum_{j=0}^R a_jY^j.
\tag{4}
\]
For a natural seed, (3) converges at \(q\), giving
\[
2^E\mid K(n+1)\qquad(E\geq0).             \tag{5}
\]
Indeed \(3^DH(q)=gK(n+1)\) is an integer of binary valuation at
least \(M\). The full common content is removed in (4), including
all powers of three. Removing an even common divisor lowers the
available binary exponent by its exact valuation.

A certificate excludes a specified positive integer \(n\) if
\[
K(n+1)\ne0,\qquad
\sum_{j=0}^R|a_j|(n+1)^j<2^E.              \tag{6}
\]
For example, a nonzero quadratic with nonsquare discriminant has
no integer root, so its nonvanishing in (6) is unconditional.
Strict positivity of \(K\) on positive integers is another
sufficient condition. Merely constructing a nonzero polynomial is
not enough: its value at the seed could be zero.

For fixed \(R\), a usable sequence with
\[
E-\log_2\max_j|a_j|\longrightarrow\infty
\tag{7}
\]
and no positive integer root would exclude every fixed positive
natural seed. A variable-degree sequence must also pay the factor
\((R+1)(n+1)^R\) in (6). Neither conclusion is supplied by H1
here.

The linear Padé case is \(H=QF-P\). Writing
\(A=3^DP(q)\), \(B=3^DQ(q)\) gives the equivalent value
\((A+(n+1)B)/\gcd(A,B)\). Agreement of the signs of \(A,B\)
ensures nonvanishing. The cycle word \((10)^\infty\) has
\(F=X/(1-3X^2)\). Its exact Padé pair has primitive values
\((A,B)=(2,-1)\), so \(A+2B=0\) at the natural seed 1 despite
infinite formal contact. This is a necessary root control.

## A short-coefficient bound and what it omits

There is an elementary existence estimate that does not use H1.
Take \(D<M\leq2D+1\), and suppose \(0\leq c_k\leq C\) for
\(k<M\), with \(C\geq1\). Put \(r=M-D-1\). If an integer
\(B\geq1\) satisfies
\[
(B+1)^{D+1}>((D+1)CB+1)^r,                 \tag{8}
\]
two coefficient vectors in \(\{0,\ldots,B\}^{D+1}\) have the
same values for the \(r\) coefficients of \(QF\) in degrees
\(D+1,\ldots,M-1\). Their difference gives a nonzero \(Q\) with
coefficient bound \(B\). Taking \(P\) to be the degree-\(D\)
truncation gives (3) and coefficient bound \((D+1)CB\) on \(P\).
In particular
\[
\max(|3^DP(q)|,|3^DQ(q)|)
 <(D+1)CB\,3^{D+1}.                        \tag{9}
\]

For orientation, if the zero count through degree \(M-1\) is at
most \(\zeta M+o(M)\), take \(C\leq3^{\zeta M+o(M)}\) and
\(D=\delta M+o(M)\), where \(1/2<\delta\leq1\). Estimate
(8) gives the asymptotic upper exponent in (9)
\[
\left(\delta+\frac{\zeta\delta}{2\delta-1}\right)
\log_2 3.
\tag{10}
\]
For \(0<\zeta<1\) its minimum over this interval is
\(\tfrac12(1+\sqrt\zeta)^2\log_2 3\), at
\(\delta=(1+\sqrt\zeta)/2\). The limiting zero-density
calculation approaches \(\tfrac12\log_2 3<1\).

This does not prove irrationality or exclude a natural seed.
The pigeonhole argument does not keep \(P(q),Q(q)\) from both
vanishing or their ratio from being the target value. Positional H1
alone does not give the zero-density premise. Applying the estimate to shifted
tails also changes the seed to \(x_t\), so a bound for a fixed
\(n\) cannot be reused without paying for \(x_t\). These are
independent gaps, not losses repaired by counting the same contact
again.

## The projected lattice and its saturation boundary

Coefficient height can greatly overestimate the height of the
integers \(A_j\). The latter are signed sums of
\(2^a3^{D-a}\) times coefficients. Searching their integer lattice
directly can therefore improve (6), even when the coefficients of
the \(P_j\) become larger.

There is an exact boundary to this freedom. Fix \(M\geq1\),
\(R\geq1\), and \(D\geq M\). Let
\(\alpha=F(q)\bmod2^M\). The image of all tuples in (3), under
\((P_j)\mapsto(3^DP_j(q))\), is exactly
\[
\left\{(B_0,\ldots,B_R)\in\mathbb Z^{R+1}:
       \sum_jB_j\alpha^j\equiv0\pmod{2^M}\right\}.
\tag{11}
\]
Inclusion follows by specialization. For the reverse inclusion,
evaluation \(P\mapsto3^DP(q)\) is onto \(\mathbb Z\), since
its integer weights include the coprime numbers \(3^D,2^D\).
Choose \(P_1,\ldots,P_R\) with the prescribed values. Choose
the coefficients of \(P_0\) below degree \(M\) to cancel
\(\sum_{j\geq1}P_jF^j\) there. The remaining evaluation error
is divisible by \(2^M\), by the stated congruence. Polynomials
\(X^MS(X)\) of degree at most \(D\) have evaluation image
exactly \(2^M\mathbb Z\), because their weights have gcd
\(2^M\). Adding one to \(P_0\) corrects the error without
changing the contact.

Thus unrestricted degree and coefficient size recover the ordinary
congruence lattice; formal interpolation then supplies no additional
arithmetic restriction. A benefit needs a joint height and nonvanishing
estimate, using controlled coefficients or independent structure
derived from H1. Lattice reduction is a finite discovery method here,
not an assumed uniform theorem about H1.

Even \(D<M\) need not preserve an extra restriction on primitive
values. Here is an exact finite certificate. Let
\[
\mathcal L_M=\{a\in\mathbb Z^{R+1}:
       \sum_j a_j\beta^j\equiv0\pmod{2^M}\},
\qquad \beta=-F(q)\bmod2^M.
\]
Suppose \(R+1\) integer auxiliary tuples of degree at most \(D\)
and contact at least \(M\) have evaluated rows \(A_i\) whose
determinant has valuation exactly \(M\). The odd saturation of their
integer row span, taken inside \(\mathbb Z^{R+1}\), is then exactly
\(\mathcal L_M\): every integer vector in that lattice has an odd
multiple in the row span, and conversely.

For a proof, every row lies in \(\mathcal L_M\). Any determinant
formed from rows in this lattice is divisible by \(2^M\): replace
its first column by the sum of column \(j\) times \(\beta^j\).
That column has all entries divisible by \(2^M\). Cramer's rule
therefore writes every vector of \(\mathcal L_M\) as a rational
combination of the \(A_i\) with odd denominators, because both
the numerator determinants and the denominator have the indicated
binary factor and the latter has no more. Clearing a common odd
denominator gives an integer auxiliary tuple. If the desired vector
is primitive, removal of its evaluation content restores it with
the full exponent \(E=M\). This uses no bound on the resulting
polynomial coefficients.

For both the ramp and the specified free-valley word, three retained
quadratic tuples with \(D=48\), \(M=97\) have determinant
valuation exactly 97. The explicit coefficients are in
`evidence/assets/projection_bases.json`. Thus their primitive
evaluated images already contain every primitive member of the
ordinary congruence lattice at these orders. This explains why finite small-value certificates can
improve greatly without gaining any extra arithmetic restriction.
It is a finite image calculation, not a theorem at every H1 contact.

## The root branch retains exact integer normalization

The natural-seed condition itself has a useful integral form:
\[
G_n(X)=\frac{F_w(X)+n+1}{2-3X}\in\mathbb Z[\![X]\!].
\tag{12}
\]
For a fixed positive integer \(n\), (12) is equivalent to
\(F_w(q)=-(n+1)\). If (12) holds, its integer coefficients
ensure convergence in \(\mathbb Q_2\), and evaluation at \(q\)
proves the equality. Conversely, the coefficient \(g_k\) of the
formal quotient is
\[
g_k=\frac{3^k(n+1)+\sum_{j=0}^kc_j2^j3^{k-j}}{2^{k+1}}.
\tag{13}
\]
The numerator is an integer. The asserted 2-adic equality forces it
to be divisible by \(2^{k+1}\), since the omitted series starts
at degree \(k+1\). Hence every \(g_k\) is an integer.

All these integers are positive. For an actual trajectory, with
\(Z_t=t-O_t\), the completion identity gives
\[
g_k=3^{Z_{k+1}-1}(x_{k+1}+1),\qquad
v_2(g_k)=d(x_{k+1}).                       \tag{14}
\]
When \(Z_{k+1}=0\), the factor \(1/3\) is canceled by
\(x_{k+1}+1\), as also follows from (13). Thus (12) keeps the
odd-integer binary normalization lost by rational relaxed models.
H1 becomes the corresponding whole-future pd condition on these
coefficient valuations. It is not replaced by growth of every
valuation.

For linear Padé, if its specialized value vanishes at the natural
seed, Gauss's lemma gives an integer polynomial \(S\) with
\(P+(n+1)Q=(2-3X)S\). The same approximation is then
\[
QF-P=(2-3X)(QG_n-S).                       \tag{15}
\]
This identifies the root branch exactly. A short-vector existence
argument can land in that branch; it has not thereby contradicted
integrality. Controlling it requires a new argument about the
positive integral quotient, or auxiliaries proved to have no
positive integer root.

## An H1-forced Hankel premise

One source hypothesis does follow from the natural H1 assumption.
Let
\[
\mathcal H_r=\det(c_{i+j})_{0\leq i,j<r}.
\]
For a hypothetical positive natural H1 seed, infinitely many
\(\mathcal H_r\) are odd. No bound on the ratios of successive
such indices is claimed.

Here is a self-contained proof. Reduce the coefficients modulo two,
writing \(b_k=c_k\bmod2=1-w_k\). The natural orbit has infinitely
many zeros: an all-one tail would require its positive finite entry
\(x\) to have \(v_2(x+1)\) larger than every integer. Its pd
depths are unbounded by H1 and the attained future-score maxima
established in the main argument. Hence its finite one-runs have
unbounded lengths. An eventually periodic binary word with
infinitely many zeros has bounded one-run lengths. Thus \(b_k\)
is not eventually periodic.

For completeness, consider any sequence \((b_k)\) over
\(\mathbb F_2\) which is not eventually periodic. It has some
nonzero Hankel determinant: if its first nonzero term is \(b_\ell\),
the matrix of order \(\ell+1\) is triangular after reversing its
columns, with diagonal \(b_\ell\). Suppose there were only
finitely many nonzero Hankel determinants and let \(r\) be the
largest order. Invertibility at order \(r\) gives coefficients
\(q_1,\ldots,q_r\) such that
\[
\epsilon_k:=b_k+\sum_{j=1}^r q_jb_{k-j}=0
\qquad(r\leq k<2r).
\]
If the first later failure is \(\epsilon_N\ne0\), necessarily
\(N\geq2r\), put \(s=N-r+1>r\). In the Hankel matrix of order
\(s\), process rows \(i=s-1,\ldots,r\) in descending order by
\[
R_i\longleftarrow R_i+\sum_{j=1}^r q_jR_{i-j}.
\]
The lower-index rows are still original when used. The resulting bottom rows have entries
\(\epsilon_{i+k}\) in column \(k\). Their first \(r\) entries
are zero. In the remaining square block, entries before the
anti-diagonal are zero and every anti-diagonal entry is
\(\epsilon_N\). Consequently
\[
\det(b_{i+j})_{i,j<s}
 =\det(b_{i+j})_{i,j<r}\,\epsilon_N^{s-r}\ne0
\quad\text{in }\mathbb F_2,
\]
a contradiction. Thus the recurrence holds forever. Its finite
state space over \(\mathbb F_2\) makes the sequence eventually
periodic, another contradiction. Infinitely many determinants are
therefore nonzero modulo two, proving the assertion for \(c_k\).

This also gives an infinite family of linear Padé auxiliaries with
no binary content loss. At any odd Hankel order \(r\), solve
\[
Q(X)=1+\sum_{j=1}^r q_jX^j,\qquad
\sum_{j=0}^r q_jc_{k-j}=0\quad(r\leq k<2r).
\]
The coefficient matrix for \(q_1,\ldots,q_r\) is the reversed
Hankel matrix of order \(r\). Its odd determinant gives rational
coefficients with odd denominators. Let \(P\) be the truncation
of \(QF\) below degree \(r\), and clear a common odd
denominator. The resulting integer polynomials satisfy
\[
\deg P\leq r-1,\quad \deg Q\leq r,\quad Q(0)\text{ odd},
\qquad QF-P\in X^{2r}\mathbb Z[\![X]\!].
\]
In particular \(B=3^rQ(2/3)\) is odd, so the specialized
coefficient pair is nonzero and \(g=\gcd(3^rP(2/3),B)\) is odd. The primitive
linear value therefore retains the full guaranteed exponent
\(E=2r\). This is an H1-forced family, not a finite sample.

What remains is its real height and its value at the natural seed.
Oddness of \(B\) does not prevent
\(3^rP(2/3)+(n+1)B=0\). No bound on primitive height or on
successive admissible orders is supplied. The functional equation
used to propagate approximants in a Mahler argument is also still
missing. The odd-run control in
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/positional_controls|the positional account]]
has every odd-order Hankel determinant zero, so positional H1 does
not force adjacent admissible orders.

## Source boundary

[[../library/bugeaud_yao_2017_padic_irrationality_exponents/_index|Bugeaud--Yao's Theorem 3.1 and its rational-argument remark]]
require a Mahler functional equation, nonvanishing denominator and
multiplier on the iterated arguments, and an infinite nonzero Hankel
subsequence. The rational argument \(2/3\) fits the remark with
\((p,w,r,s)=(2,1,1,3)\); its numerical size condition also holds.
The required infinite nonzero Hankel subsequence follows from the
preceding argument under natural H1. A functional equation and any
quantitative control on the Hankel-index spacing remain unproved. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/positional_controls|uncountable H1 control family]]
proves that the functional equation cannot follow from positional H1
alone. The primary statement and remark were checked; their
transcendence conclusion is not imported as a premise.

## Current discrimination

The retained [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/evidence/_index|exact evidence]]
checks ordinary Padé, nonlinear coefficient cancellation, and
reduction of the specialized coefficient lattice. Single chosen
bases can lose their contact advantage to height. Enlarging the
kernel and reducing the evaluated coefficients repairs that failure
on specified controls; it does not prove an asymptotic bound.

**Post-mortem of the coefficient-basis attempts.** Diagonal linear
Padé supplies roughly twice the degree in contact, and quadratic
coefficient cancellation supplies roughly three times. The retained
ramp and free-valley witnesses show the specialized height consuming
those gains for the chosen bases. This is not a lower bound on all
auxiliaries. The changed attempt uses a larger coefficient kernel
and reduces its evaluated integer image; the retained improvements
show that stopping at the original basis failure would be premature.
The H1-forced odd-Hankel Padé family removes binary content loss,
but retained normal orders still fail the real majorant. This is
not a statement about every possible normal-order subsequence.

**Post-mortem of unrestricted interpolation.** Allowing enough
degree to make every congruence vector available proves (11), not
a height saving. The two determinant witnesses show that this
saturation can occur even with \(D<M/2\), after odd content is
removed. A natural integer remains compatible with the entire
congruence lattice. The replacement must control coefficient norms
or supply independent H1 structure, not merely lower the degree.
The positive integral
quotient (12) isolates the exact branch a root-exclusion argument
must confront. Neither finite projection successes nor the source
screen exhaust that branch.

For the original normal family, the obligation is simultaneous:
under a hypothetical natural H1 seed, obtain (6) at unbounded
orders while proving nonvanishing.
The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/companion_pairs|companion construction]]
gives an independent specialized value at every odd Hankel order,
with valuation exactly \(2r-1\) at any compatible natural seed. Its
odd first error coefficient proves nonvanishing. This supplies an
alternative requiring only the companion's real-height bound; a bound
on the original normal approximant alone does not supply it. The same
account retains
the actual seed 72, where a normal approximant vanishes at the target
without being an exact formal expression for the series.
For the projected-lattice approach, the useful discrimination is
whether future-minimum pd information controls coefficient norms
and small evaluated vectors outside the common integer-root
subspace. Degree restriction by itself can leave the full image,
as the retained witnesses show. A bound only for arbitrary kernel
bases, or an existence statement for the full congruence lattice
(11), does not answer this question. No whole-H1 link has yet been
advanced to a proved natural-seed exclusion.


More concretely, let \(m(t)\) be the minimum depth among all pd
times at or after \(t\); under natural H1 it exists and tends to
infinity. A sufficient new estimate would select infinitely many
odd Hankel orders \(r\), with primitive Padé height \(H_r\),
such that
\[
2r-\log_2 H_r\geq f(m(2r)),\qquad f(u)\longrightarrow\infty,
\]
and establish nonvanishing of the corresponding value at \(n+1\).
That would eventually absorb the fixed factor \(n+2\) in (6).
This is a named open estimate, not a consequence of the Hankel
existence proof. For the exact-error companion a sufficient substitute
is \(2r-1-\log_2 H_r^{\mathrm c}\to\infty\), where
\(H_r^{\mathrm c}\) is its primitive row height. Its nonvanishing
is proved, but this height condition is not deduced from H1. A parity
constraint permits row reduction and odd saturation while retaining
the exact first error and full contact. Unrestricted odd saturation
gives the whole corresponding congruence coset. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/height_geometry|second-minimum calculation]]
and its coset variant show that discarding coefficient constraints
leaves a rationality question; they do not supply the missing height
estimate.

A second bound mechanism keeps the target inside a
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/quotient_determinants|bordered determinant of the integral quotient]].
It expresses the companion's value divided by \(2^{2r-1}\) as
an exact odd integer built from two signed quotient determinants.
Bounding that expression below one would suffice without bounding
the two coefficients separately. The identity and its normalization
are proved; the whole-H1 bound is not. Positive quotient coefficients
alone do not give positive Hankel minors, as actual natural controls
show.
