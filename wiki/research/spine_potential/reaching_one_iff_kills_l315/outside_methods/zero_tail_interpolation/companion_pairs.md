---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/companion_pairs
desc: |
  A Padé companion with exact binary valuation at every odd Hankel
  order, removing target nonvanishing at the cost of one contact bit.
  An exact monomial determinant controls independence and odd
  saturation. The whole-H1 real-height bound remains unproved.
tags: []
sources: []
created: 2026-10-21T00:50:07Z
updated: 2026-10-21T00:50:07Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/companion_pairs

***

These are author-recorded constructions by Plasma AI for the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/auxiliary_series|zero-series auxiliary argument]].
They provide a specialized value of exact binary valuation, as well as
independence from the normal Padé row, without assuming consecutive odd
Hankel orders. They do not prove the real-height estimate needed for a
whole-H1 exclusion.

## A natural root does not certify an exact formal approximation

For the actual positive seed \(n=72\), the first seven coefficients of
the zero series are
\[
(c_0,\ldots,c_6)=(1,3,9,0,27,0,0).
\]
The leading Hankel determinant of order three is \(-729\), hence odd. Its
normal Padé pair, normalized by \(Q(0)=1\), is
\[
P=1+4X+10X^2,\qquad Q=1+X-2X^2-3X^3.
\]
It satisfies
\[
QF-P\in X^6\mathbb Z[\![X]\!],\qquad
\operatorname{coeff}_{X^6}(QF-P)=-54\ne0.
\]
At \(q=2/3\), the degree-three cleared values are
\((3^3P(q),3^3Q(q))=(219,-3)\). Their primitive pair is
\((73,-1)\), so its value at \(n+1=73\) is zero.

The positive integral quotient has first coefficients
\((g_0,g_1,g_2)=(37,57,90)\), and the root factor is explicit:
\[
P+73Q=(2-3X)(37+94X+73X^2).
\]
Thus the integral quotient, its positivity, and odd Hankel invertibility
do not prevent an individual approximant from taking the natural target
value while having a nonzero formal error. This is a finite natural
control; it makes no H1 assertion about 72.

**Post-mortem.** The proposed root test confused equality at one rational
argument with equality of power series. The displayed factor retains the
positive integral normalization and exhibits the missing implication.
The replacement below supplies a second value and proves independence at
the specialization by an exact determinant.

## An independent companion at every odd Hankel order

Let \(F=\sum_{k\geq0}c_kX^k\in\mathbb Z[\![X]\!]\), and suppose
\(\mathcal H_r=\det(c_{i+j})_{0\leq i,j<r}\) is odd, with \(r\geq1\).
Write \(\mathbb Z_{(2)}\) for rationals with odd denominator. The matrix
\[
T_r=(c_{k-j})_{r\leq k<2r,\ 1\leq j\leq r}
\]
is the order-\(r\) Hankel matrix with its columns reversed. It is
invertible over \(\mathbb Z_{(2)}\).

Solve two systems over that ring:
\[
T_r(q_1,\ldots,q_r)^{\mathsf T}=-(c_r,\ldots,c_{2r-1})^{\mathsf T},
\qquad
T_r(v_1,\ldots,v_r)^{\mathsf T}=(0,\ldots,0,1)^{\mathsf T}.
\tag{1}
\]
Set \(Q=1+\sum_{j=1}^r q_jX^j\), \(V=\sum_{j=1}^r v_jX^j\),
and let \(P,U\) be the respective truncations of \(QF,VF\) below
degree \(r\). Then
\[
QF-P\in X^{2r}\mathbb Z_{(2)}[\![X]\!],\qquad
VF-U=X^{2r-1}+O(X^{2r}).
\tag{2}
\]
The degree of \(PV-UQ\) is at most \(2r-1\). Substituting (2)
shows that its first nonzero term is exactly \(X^{2r-1}\), so
\[
PV-UQ=X^{2r-1}.
\tag{3}
\]
This is a polynomial identity, not a valuation inferred from sampled
values.

Choose a positive odd common denominator \(h\) for all coefficients,
and form the integer pairs
\[
(P_0,Q_0)=h(P,Q),\qquad (P_1,Q_1)=h(P+U,Q+V).
\]
Both have numerator degree at most \(r-1\), denominator degree at
most \(r\), and \(Q_i(0)=h\) odd. Their formal contacts are at
least \(2r\) and exactly \(2r-1\), respectively. Equation (3)
becomes
\[
P_0Q_1-P_1Q_0=h^2X^{2r-1}.
\tag{4}
\]

Clear the evaluation denominator and then all integer content:
\[
A_i=3^rP_i(q),\quad B_i=3^rQ_i(q),\quad
g_i=\gcd(A_i,B_i)>0,\quad (a_i,b_i)=(A_i,B_i)/g_i.
\]
Each \(B_i\) is odd, because only its constant term survives modulo
two. Hence each \(g_i\) and \(b_i\) is odd. With \(M=2r-1\),
the exact determinant of the primitive evaluated rows is
\[
\delta_r=a_0b_1-a_1b_0
 =\frac{3h^2}{g_0g_1}\,2^M>0,
\qquad v_2(\delta_r)=M.
\tag{5}
\]
Its exact ternary content is
\[
v_3(\delta_r)=1+2v_3(h)-v_3(g_0)-v_3(g_1).
\tag{6}
\]
The quotient after removal of (5)'s binary factor is an odd integer;
it need not be a power of three. Formula (6), followed by division
by that power, removes the ternary content as well.

For a compatible natural seed \(n\), so that \(F(q)=-(n+1)\), the
two integer values
\[
L_i=a_i+(n+1)b_i
\]
are divisible by \(2^M\); \(L_0\) is divisible by \(2^{M+1}\).
In fact
\[
v_2(L_1)=M,\qquad L_1\ne0.
\tag{7}
\]
The companion error has first coefficient \(h\) in degree \(M\),
which is odd. At \(q\), this term has valuation \(M\), and every
later term has valuation at least \(M+1\). Multiplication by
\(3^r\) and division by the odd \(g_1\) preserve that valuation.
Equivalently, (5) and the oddness of both \(b_i\) give (7) from
the additional bit in \(L_0\). Thus a single bound
\[
|a_1|+(n+1)|b_1|<2^M
\tag{8}
\]
contradicts integrality. Nonvanishing of this companion is proved,
not an additional premise.

The simultaneous bounds
\[
|a_i|+(n+1)|b_i|<2^M\qquad(i=0,1)
\]
also contradict integrality for any independent pair in the contact
lattice, including pairs which do not retain the companion's exact
error. In particular, for
\(H_r^*=\max_i\max(|a_i|,|b_i|)\), it suffices that
\((n+2)H_r^*<2^M\).

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/auxiliary_series|odd-Hankel existence argument]]
provides infinitely many eligible orders under a hypothetical natural
H1 seed. Thus (1)--(7) give an infinite family with exact nonzero
values. If \(H_r^{\mathrm c}=\max(|a_1|,|b_1|)\), it would suffice
to prove \(2r-1-\log_2 H_r^{\mathrm c}\to\infty\) on a subsequence.
This would absorb the fixed factor \(n+2\) in (8). A bound on the
original normal approximant alone does not bound its companion.

## Height tests and exact odd saturation

The retained integer coefficients and basis transformations are in
`evidence/assets/companion_pairs.json`. The control words are the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/positional_controls|whole-H1 ramp and free-valley families]].
Their H1 status is positional; no natural realization is asserted.

In this table, a height has \(b\) bits when its positive maximum is
in \([2^{b-1},2^b)\). The two entries in a column are the two row
heights. Reduced rows are the specified integer basis changes, before
any further row-content removal. Saturated rows are a specified basis
of the full congruence lattice defined below.

| Word | \(r\) | \(M\) | Primitive pair | Reduced rows | Saturated rows |
| --- | --- | --- | --- | --- | --- |
| Ramp | 22 | 43 | 33, 40 | 23, 24 | 20, 24 |
| Ramp | 66 | 131 | 135, 153 | 103, 106 | 65, 66 |
| Free valley | 21 | 41 | 39, 40 | 21, 22 | 21, 22 |
| Free valley | 65 | 129 | 531, 556 | 505, 505 | 64, 65 |

The primitive pair at free-valley order 65 has a determinant with
1,010 bits. Every integer change of basis with determinant \(\pm1\)
preserves its absolute determinant. Two rows of height at most \(H\)
have determinant at most \(2H^2\). Consequently no such basis of this
same row lattice can have both heights below \(2^{129}\). This is a
determinant obstruction at the specified order, not just failure of the
chosen basis. It does not cover enlargement of the lattice by odd
division, further primitive reduction, or other orders.

There is an exact enlargement available. Let
\[
\beta=-F(q)\bmod2^M,\qquad
\mathcal L_M=\{(a,b)\in\mathbb Z^2:a+\beta b\equiv0\pmod{2^M}\}.
\tag{9}
\]
The odd saturation of the span of the rows \((a_i,b_i)\), taken
inside \(\mathbb Z^2\), is exactly \(\mathcal L_M\). Indeed the
rows lie in (9), any determinant of two rows in (9) is divisible by
\(2^M\), and (5) has exactly that binary valuation. Cramer's rule
expresses every row of (9) in the two constructed rows with odd
denominators. Clearing these denominators supplies an integer
auxiliary tuple of the same degree and formal contact \(M\), whose
evaluated row is an odd multiple of the prescribed row. Conversely,
odd division cannot escape (9).

This holds at every odd Hankel order, with numerator degree at most
\(r-1\) and denominator degree at most \(r\). It does not require
the unrestricted degree \(D\geq M\) of the earlier general
saturation argument. It places no bound on the coefficients needed
for a saturated preimage.

The improvement in the last table column is therefore real but finite.
For example the retained saturated rows exclude positive seeds through
\(37\,280\,105\,501\,218\,715\,132\) for the ramp prefix at
\(r=66\), and through \(22\,638\,934\,291\,889\,798\,669\) for
the free-valley prefix at \(r=65\), using the paired majorants.
These bounds are below the least positive seeds compatible with the
respective prefixes.
They are not bounds for all H1 words or for a single whole H1 tail.

**Post-mortem of the paired height estimate.** Independence survives
specialization and exact content removal, but the companion's real
height is not controlled by its contact. Integer basis reduction
repairs the tested ramp failure. At the specified free-valley order,
the lattice determinant itself is too large for that repair. The odd
saturation removes this determinant obstruction, but also removes
every restriction beyond (9). The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/height_geometry|height geometry of (9)]]
explains why that last operation supplies no whole-H1 saving by itself.
The next refinement retains exact valuation while shortening a single
row, rather than requiring both rows to be short.


## Shortening while retaining the odd first error

Use the actual residue \(\beta^+=-F(q)\bmod2^{M+1}\), one bit
beyond (9). A row in
\[
\mathcal C_M=\{(a,b)\in\mathbb Z^2:
 b\equiv1\pmod2,\quad a+\beta^+b\equiv2^M\pmod{2^{M+1}}\}
\tag{10}
\]
has exact target valuation \(M\), for every compatible natural
seed. Its content is odd, so primitive reduction preserves the exact
valuation and nonvanishing. This is a coset, not a vector space.

For the primitive companion rows, a combination
\(u(a_0,b_0)+v(a_1,b_1)\) belongs to (10) exactly when \(u\) is
even and \(v\) is odd, also for coefficients in \(\mathbb Z_{(2)}\)
whose evaluated row is integral. This follows by reducing the target
values modulo \(2^{M+1}\) and the denominators modulo two.
Cramer's rule consequently supplies an odd-denominator preimage for
every row of (10) with those coefficient parities. After odd clearing,
the formal error still has an odd first coefficient in degree \(M\).
Thus odd saturation can shorten a row without silently losing the
nonvanishing property.

The retained candidates use exact integer basis reduction followed by
selection of this parity class, then full primitive reduction. They
are specific candidates, not certified shortest vectors.

| Word | \(r\) | \(M\) | Reduced exact-error height bits | Saturated exact-error height bits |
| --- | --- | --- | --- | --- |
| Ramp | 22 | 43 | 24 | 24 |
| Ramp | 66 | 131 | 103 | 66 |
| Free valley | 21 | 41 | 21 | 21 |
| Free valley | 65 | 129 | 505 | 66 |

For the natural-19 control, the saturated exact-error row excludes
seeds only through 18. For the free-valley prefix at order 65 it
excludes through \(16\,407\,251\,941\,228\,352\,643\). The
checker verifies each strict majorant, the next failing endpoint,
the actual residue through \(M+1\), and the odd first error of a
reconstructed integer polynomial preimage. These finite improvements
do not imply an unbounded height margin.

**Post-mortem of the exact-error refinement.** The specialization can
no longer vanish at a compatible natural seed; this removes that
obligation from the constructed row. The unreduced companion and the
tested reduced row still lose to height on the free-valley control.
Full odd saturation gives short finite candidates, but the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/height_geometry|coset-height criterion]]
is again a rationality criterion when no coefficient constraints remain.
One remaining attack is a proved height bound for these controlled
exact-error auxiliaries using whole H1 and natural normalization.
The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/quotient_determinants|mixed quotient determinant]]
gives a different exact expression for their actual value, permitting
cancellation at the target instead of bounding the coefficients
separately. Neither bound, and hence no natural H1 exclusion, is
established here.
