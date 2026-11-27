---
name: research/g0_cycles/cyclic_lag_minors/closed_source_units/phase_lift
desc: "Actual-label coefficients in the dyadic phase lift, paid norms, declared cubic masks and degree-four failures."
tags: []
sources: []
created: 2026-10-28T00:58:36Z
updated: 2026-10-28T00:58:36Z
---

# research/g0_cycles/cyclic_lag_minors/closed_source_units/phase_lift

***

**Verification record.** This is a complete author-recorded argument,
tier 0, with finite author checks. No independent review, formal proof,
novelty claim or proof of L526 is asserted. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/_index|portable exact evidence]]
reconstructs its stated controls. The general deductions use the written
proof; numerical experiments are not a universal premise.

Write mu*x_i+c=2^{e_i}x_{i+1} for one closed odd cycle,
with positive exponents, K phases, A=sum e_i, B_0=0 and
B_{t+1}=B_t+e_t. Extend x periodically and B by B_{t+K}=B_t+A.
Put D=2^A-mu^K and S_t=sum_{0<=u<t}mu^{t-1-u}2^{B_u}; S=S_K.
Then D*x_0=cS. For positive forcing and positive labels, D>0;
rotate to the minimum m=x_0. The target uses mu=3,c=1.
All signed and multiplier-five controls keep their native mu and c.
N_{2,3}(z)=|z|_infinity |z|_2 |z|_3 for nonzero rational z;
core_6(n) removes all factors two and three from |n|.

## 4. A charged algebraic lift and selected actual-label minors

This construction supplies a concrete candidate family for the cross-prime mechanism. It is not a uniform selection theorem.

### 4.1 Exact power-basis identity: proved

Let theta^K=2 and work in the declared power basis of Q(theta).
The polynomial X^K-2 is Eisenstein at two. No maximal-order change of
basis or unrecorded Vandermonde index is used. Put

    F(theta)=sum_t theta^(K B_t-A t),
    G(theta)=c F(theta)/(theta^A-mu).

For each phase t set

    r_t=(-A t) mod K,
    ell_t=ceil(A t/K),
    a_(r_t)=2^(B_t-ell_t) x_t.                           (4.1)

Then

    G(theta)=sum_(r=0)^(K-1) a_r theta^r.                (4.2)

Proof: in the field,

    1/(theta^A-mu)
       =sum_(j=0)^(K-1)mu^(K-1-j)theta^(Aj)/D.

Multiply by F. For coefficient residue r_t choose j-i congruent to
-t modulo K. The terms with i<t and i>=t respectively supply exactly
the two portions of the rotated carry S at phase t, including the
factor 2^A across the seam. Reducing theta^K=2 gives the factor
`2^(B_t-ceil(A t/K))` times `c S_rot/D=x_t`. For t=0 this is m.
All K residues occur because gcd(A,K)=1. The test verifies the complete
polynomial identity `(theta^A-mu)G=cF` in the power basis for every
source used, with integer polynomials after the declared clearing.

In particular, an ordinary source makes all a_r lie in Z[1/2]. This is
the ordinary-source input in the lift; real rational labels alone do
not supply it.

### 4.2 A uniform real coefficient bound: proved on ballot sources

For a positive ballot source,

    a_(r_t)=(mu^t m+c S_t)/2^ell_t,
    S_t< t mu^(t-1),   mu^t/2^ell_t<=1.

Thus

    0<a_r<=m+cK/mu.                                    (4.3)

This bounds the normalized coefficients by the same source minimum;
it does not assume a bound on the possibly huge maximum label.
Under literal q-clearing, m and c both multiply by q, so (4.3) scales
by q as it should.

### 4.3 Full norm: exact costs proved; proposed smallness fails

Let h_min=min h_t and reduce

    Q(theta)=theta^(-h_min)F(theta)

in the same power basis. Every coefficient of Q is a power of two,
its constant coefficient is one, and the exponents before reduction
are nonnegative and occupy distinct residues modulo K. Hence

    N=abs(Norm(Q)) is a positive odd integer,
    abs(Norm(G))=abs(c)^K * 2^h_min * N/abs(D).           (4.4)

Oddness follows either by reduction modulo two (`X^K-2` becomes X^K
and Q has constant term one) or by the unique minimum two-adic
valuation among the summands. The determinant is computed as the
exact resultant of X^K-2 and Q.

For unit multiplier-three forcing the two/three norm of Norm(G) is
`core_6(N)/D`. If the source is ordinary it is at least one, because
Norm(G) belongs to Z[1/2]. The desired smallness fails as follows:

| word | h_min | bits of core_6(N) | bits of D |
| --- | ---: | ---: | ---: |
| first 306 | -9517 | 9370 | 476 |
| modified 306 | -9517 | 9283 | 476 |
| third 306 | -4316 | 4334 | 476 |

The three norms have no factor three. The very small real value of
some Norm(F) is therefore misleading until its two-adic denominator
2^(-h_min) is paid. Balanced (8,5) and (65,41) have N=1; this recovers
their coprime balanced carries, not arbitrary-height exclusion.

For c=q clearing, the homogeneous field norm has degree K and scales
by q^K. For general forcing the necessary modular divisor is
`abs(D)/gcd(abs(D),abs(c))`; it must not be kept equal to D after
clearing. Native multiplier five keeps its five-adic normalization.
All tested ordinary signed, offset, and multiplier-five controls pass
the corresponding floor. No general full-norm impossibility is claimed.

### 4.4 Selected minors: explicit degree, coefficients, lags, and indices

The multiplication matrix of G in the declared power basis has entries

    M_(r,s)=2^[r<s] a_((r-s) mod K).                     (4.5)

Thus every entry is a declared dyadic multiple of one actual label.
Let `H=max(0,max_t(ell_t-B_t))`. Multiplying each entry by 2^H gives
an integer coefficient times a label. An n by n selected minor is a
homogeneous degree-n polynomial in the labels, with determinant
clearing 2^(nH). This is the already-used polynomial-column extension
of the unweighted monomial template; the coefficients depend on the
declared full word and are charged, not silently treated as one.

In the large tests H=32,32,15. The maximum cleared entry coefficient
is respectively 2^33,2^33,2^16. Full row data [0,K], A, and all B_t
are used. The map from a basis index k to an actual label is
`phase(k)=(-A)^(-1)k mod K`, with ordinary integer permutation index
one; (4.5)'s wrap factor is retained. A "basis lag 1" is not being
called an actual lag 1. Both families are separately declared.

For an ordinary source, a nonzero minor belongs to Z[1/2], so its
two/three norm is at least one. Literal q-clearing multiplies an n by
n minor by q^n. The suite reconstructs each 306-state clearing with
forcing q and verifies this equality on the selected cubics; their
cleared norms are ordinary integers at least one.

The general real estimate following (4.3) is

    abs(det M_RC) <= n! [2(m+cK/mu)]^n.                 (4.6)

The omitted supplier is a sufficiently strong *actual-row* two/three
divisibility bound for some nonzero selection, after all dyadic
clearings in (4.5). Substituting the qualified L2921 bound for m does
not itself provide that divisibility.

### 4.5 Declared first tests and degree repair

Regular tests use rows (0,h,2h), columns j+(0,s,2s), h,s in {1,2,3},
with distinct residues, in both basis indices and actual-phase indices.
The latter use steps -Ah and -As modulo K. Degree-two analogues were
also tested. The third 306-state word has 35 subunit regular cubics,
best norm about 0.0182291. The first two have none in these regular
families; their best actual-phase norms exceed 22.

The context-adaptive first test uses actual row lags (0,u,v), column
lags (0,s,t), with each pair in the 15 choices from {1,...,6}, and all
306 column bases. Each word has exactly 68850 selected cubics:

| word | nonzero | zero | subunit | best norm (approximate display) |
| --- | ---: | ---: | ---: | ---: |
| first 306 | 63565 | 5285 | 0 | 1.47818631 |
| modified 306 | 63569 | 5281 | 0 | 1.52823480 |
| third 306 | 66410 | 2440 | 1255 | 0.01822909 |
| 929-cancelling 306 | 63537 | 5313 | 2 | 0.82473388 |

Every decision uses exact rational comparison, not the displayed decimal.
The new modular-cancellation control is thus defeated by a paid cubic
even though the chosen-prime height-sum test fails on it.

The degree repair borders each winning adaptive cubic by one new actual
row lag and one new column lag in {0,...,12}. Each has 100 admissible
borders. It gives no improvement on the first two; the third retains
its same best norm. On the 929-cancelling word it improves the best
norm to about 0.20292908, with degree four, clearing 2^128, and q^4
literal denominator cost. This is a real first test of the degree
repair, not an unrun suggestion.

For reproducible small selected witnesses, the best adaptive cubic on
the third word uses basis rows (0,127,254), columns (10,137,212),
and actual phase array

    ((224,223,220), (225,224,221), (226,225,222)).

The modular-cancelling word uses rows (0,75,150), columns (81,29,231),
and phase array

    ((9,7,3), (12,10,6), (15,13,9)).

Their exact dyadic exponents, raw numerators, norms and selected quartic borders are reconstructed by the portable evidence. These data are sufficient to
reconstruct the original polynomial before any normalizing cancellation.

**Failure point and post-mortem.** The full lift is proved; full-norm
smallness and coverage by the tested regular/adaptive/bordered families
are false on the first two rational controls. This does not refute all
selected minors. The tested family still has no uniform nonvanishing
and strictness selector for ordinary sources, and no theorem relating
its divisibility to (4.3)/(4.6) strongly enough at every word. More
enumeration of lags is not that theorem. The new matrix is a concrete
unrefuted own-frame continuation at the original hard step, with its
actual-row identity, same-source height bound, and first tests available.

This theta-field presentation assumes gcd(A,K)=1. In particular it does not cover
the primitive word (1,3), whose counts have gcd two; its 5/7 calibration
and q=7 clearing remain covered by the inherited direct minors. It is
invalid to reduce those counts and pretend the word has period one.
The full algebra in L2968 handles noncoprime totals without discarding a component; uniform unit selection there remains open.
