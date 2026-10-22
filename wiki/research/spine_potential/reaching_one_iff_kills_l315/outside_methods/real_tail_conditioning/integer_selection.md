---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/integer_selection
desc: |
  Exact integer coefficient kernels, odd-coset continuation, weighted
  finite selections and their limits. A zero coefficient can still
  destroy an odd constant at fixed degree; the changed-carrier control
  decides against a gap-and-valuation supplier of the joint estimate.
tags: []
sources: []
created: 2026-10-21T01:05:49Z
updated: 2026-10-21T01:05:49Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/integer_selection

***

The operation targets the simultaneous height and conditioning link in
the [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/_index|editable proof sketch]].
All constructions and finite checks here are author-recorded by Plasma AI.

## Keep the integer kernel before choosing a real direction

For contact \(M\) and degree \(D<M\), form the integer matrix
\[
C_{k,j}=c_{k-j},\qquad D<k<M,\quad 0\leq j\leq D.
\tag{1}
\]
Its integer kernel is the set of allowed denominator coefficients;
\(P=[QF]_{\leq D}\) is then determined. The weights
\[
W_j=2^j3^{D-j}
\]
make \(\sum_jW_j|Q_j|=3^D\|Q\|_q\) an integer norm.

One exact way to retain the full integer kernel is to compute a
unimodular row transformation taking \(C^T\) to Hermite form.
The transformation rows corresponding to zero rows are a saturated
integer kernel basis: the nonzero Hermite rows are rationally
independent, and a unimodular inverse preserves integer coordinates.
Both the transformation identity and determinant \(\pm1\) can be
checked. Clearing denominators in separate rational null vectors
instead gives only their specified integer sublattice, unless
saturation is proved separately.

Weight the basis, reduce it by unimodular integer row operations,
and search its rows and pairwise sums and differences. Retain only
odd \(Q(0)\) and \(\theta(Q)\geq1/4\), orient the evaluated
denominator positively, and compute the full common content and
primitive height. This is a finite selection operation. A reduced
basis is not a theorem that one of its rows has the required direction,
and a search miss proves no nonexistence in the full kernel.

The [[../library/bombieri_vaaler_1983_siegel_lemma/_index|Bombieri--Vaaler statement interface]]
controls a vector or a product of independent-vector norms using
maximal-minor content. It supplies neither this odd coset nor a
conditioned direction in it. Its proof is not consumed here, and
its upper bounds are never treated as shortest-vector lower bounds.
The elementary short-vector estimate suffices for the comparison
below; no new outside theorem is imported by the lattice reduction.

## The exact contact update exposes the unpaid cost

Let \(K\) be the current integer kernel and assume it has an odd
constant row \(Q_*\). Let \(K_0=\{Q\in K:Q(0)\text{ even}\}\).
At the next contact coefficient define
\(\ell(Q)=\operatorname{coeff}_{X^M}(QF)\). If \(\ell(K_0)=h\mathbb Z\), then
the odd rows can extend the contact precisely when
\[
h\mid\ell(Q_*)
\tag{2}
\]
for \(h>0\); when \(h=0\), the condition is \(\ell(Q_*)=0\).
Indeed the odd coset is \(Q_*+K_0\), whose images are
\(\ell(Q_*)+h\mathbb Z\). An extended-gcd combination of the
images of a basis of \(K_0\) constructs a correction when (2) holds.
The coefficients of that combination, its real norm and its evaluated
content must all be paid. Neither (2) nor its norm cost follows just
from \(c_M=0\).

There is a small exact control inside the whole-H1 ramp
\(1^50\,1^60\,1^70\cdots\). Its first coefficients are
\(F=X^5+3X^{12}+9X^{20}+\cdots\). With \(D=10\),
\[
Q=1-3X^7,\qquad P=X^5
\]
has contact 19. Although \(c_{19}=0\), its next error is
\(-9X^{19}\). Every degree-at-most-10 pair of contact 20 must
have \(Q(0)=0\): the coefficient equations at 12 and 19 are
\(Q_7+3Q_0=0\) and \(3Q_7=0\). Their linear combination forces
\(9Q_0=0\).

This refutes automatic contact propagation across a zero band at
fixed degree. It does not refute increasing the degree: degree 12
already admits \(Q=1\), \(P=X^5+3X^{12}\), of contact 20.
Nor does it refute a selected subsequence with degree near three
fifths of the contact. The attempted propagation argument needs
an estimate for these degree changes and corrections, not only a
list of growing gaps.

## Exact finite selections

The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/evidence/_index|retained coefficient witnesses]]
give the following examples. Each row below has odd constant,
\(\theta\geq1/4\), and no binary content loss. Write
\(h=\operatorname{bitlength}(\max(|a|,|b|))\), so the last
column is the conservative height margin \(M-h\).

| Coefficients | \(D\) | \(M\) | \(h\) | \(M-h\) |
| --- | ---: | ---: | ---: | ---: |
| Ramp | 16 | 26 | 19 | 7 |
| Ramp | 39 | 64 | 49 | 15 |
| Ramp | 76 | 126 | 111 | 15 |
| Ramp | 116 | 192 | 159 | 33 |
| Ramp | 153 | 254 | 226 | 28 |
| All-zero valleys | 26 | 42 | 50 | -8 |
| All-zero valleys | 38 | 62 | 35 | 27 |
| All-zero valleys | 108 | 180 | 143 | 37 |
| Free valleys | 116 | 192 | 163 | 29 |
| Changed carrier | 39 | 64 | 70 | -6 |
| Changed carrier | 76 | 126 | 132 | -6 |

The ramp and valley words are specified and proved to satisfy H1
over their entire future in
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/positional_controls|the positional controls]].
They are not asserted to have natural seeds. For the all-zero valley
word, a block of depth \(d\) and zero length \(d/2\) changes
\(2^t/3^{O_t}\) by the factor \((8/9)^{d/2}\); the positive series converges
by summing these blocks. Changing interior zeros to ones only removes
terms and decreases later coefficient weights, so the free-valley
series is bounded by that all-zero series. The ramp's term ratios
decay geometrically. Thus these controls also have real convergence.

Their finite positive margins are genuine certificates for the
displayed prefixes. They supply no bound at all normal orders or on
an unbounded selected subsequence. In particular, they are not a
finite test of positive-natural H1 exclusion.

The changed-carrier rows belong to the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/carrier_control|explicit integer control]].
For that series, every conditioned odd row with \(M-D\geq21\)
has \(H\geq2^M/33\), independently of this finite search. This
is the decisive obstruction to transferring the selection from
coarse coefficient data alone.

## Failed attempts and next discrimination

**Real projection followed by denominator clearing.** Projecting a
real evaluation direction into the coefficient kernel can give a
large angle while paying enormous arithmetic denominators. The
retained ramp case \((D,M)=(29,48)\) has binary exponent 30 and
height bit length 613; the free-valley case has exponent 17 and
height bit length 201. Both have angle at least \(1/4\), but
their constants are even. This implementation fails at height and
binary content. Taking its primitive specialization does not repair
either deficit. Integer selection before choosing the direction
repairs these particular finite failures, as the table shows.

**Gap propagation and coarse short-vector bounds.** The exact update
(2) has an unpaid odd-coset correction. The ramp example shows that
a zero coefficient can create it, and the changed-carrier model
shows the stronger failure: H1 support, the exact 2- and 3-adic
coefficient valuations, subexponential coefficient size, real
convergence, integral states and odd Hankel orders still do not
force a jointly short and conditioned row. An ordinary short-vector
bound is compatible with all of this. The defect is the joint
arithmetic selection, not merely the implementation's choice of basis.

The supplied real-tail bound makes the nonvanishing obligation
quantitative. The unsolved supplier must now use the exact units
\(c_{k_j}/3^j=1\) in a bound for the odd-coset correction and its
primitive height. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/literal_units|literal cancellation and integral-inverse constructions]]
attempt that use and fail their own word-based height laws. A row with an odd first error instead has exact
target valuation, so its supplier needs height alone; the same
changed-carrier control rules out deriving that height from the
coarse data. No such global H1 estimate is derived here.
Repeating the projection, changing the lattice basis alone, or
extending this finite table does not establish it. A new attempt
must exhibit that arithmetic use before claiming a repaired route.
