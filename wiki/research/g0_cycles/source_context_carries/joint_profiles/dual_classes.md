---
name: research/g0_cycles/source_context_carries/joint_profiles/dual_classes
desc: "Cyclic dual denominators, failed canonical lifts, and an exact joint residue decoder."
tags: []
sources: []
created: 2026-10-29T23:54:08Z
updated: 2026-12-04T02:12:50Z
---

# research/g0_cycles/source_context_carries/joint_profiles/dual_classes

***

Use the notation of the [[research/g0_cycles/source_context_carries/joint_profiles/_index|whole-target sketch]], but retain a native
positive source $X_i=\rho(\operatorname{rot}_i e)/G$ with
$G=\gcd(D,\rho(e))$ and forcing $c=D/G$. Its primitive integer vector
satisfies $MX=c\mathbf1$. Let

$$\Lambda=\{\epsilon\in\mathbb Z^K:\epsilon\cdot X=0\},\qquad
L_0=M^T\{v\in\mathbb Z^K:\textstyle\sum_i v_i=0\}.$$

[[theory/g0_cycles/L2186_unit_denominator_certificates/_index|L2186 supplies
the index $[\Lambda:L_0]=G$]]. The inclusion into
$\mathbb Z^K/M^T\mathbb Z^K$ has kernel $L_0$, because
$(M^Tv)\cdot X=c\sum_i v_i$. By
[[theory/g0_cycles/L2220_cyclic_smith_transfer/_index|L2220's cyclic Smith
quotient]], this quotient of relations is cyclic. For any relation the
dual $z=(M^T)^{-1}\epsilon$ has sum zero, and its reduced denominator
$q$ divides $G$. Balanced integral row corrections change $z$ by an
integer vector and cannot change $q$.

This pinpoints the ordinary limit of
[[theory/g0_cycles/L12552_raw_unit_gcd_relation_mass/_index|L12552's raw
unit-gcd rigidity]]: ordinary closure has $G=D$, rather than $G=1$.
Multiplying a relation by its denominator pays integrality but multiplies
its coefficient mass as well. For both forty-letter sources below, every
retained four-phase relation has $q=G=124585$; positive mass two becomes
$249170$. No low-mass contradiction survives that clearing.

## Exact finite repairs

Both source words have $(K,A)=(40,64)$ and $c=50480223258439$. The bad word
is `2222112211222122211122221112212221122121`; the other is `relation40`
in the parent evidence asset `words.json`. All source rows are replayed.

Threshold, metric and ordinal profiles of their respective four and eight
four-phase dual relations give $342$ and $639$ distinct legal nonconstant
profiles. None pays the full $G$. The larger test then visits all $124584$
nonzero classes, using the first relation as a generator. In each class
write its residues $R_i\in[0,G)$, and subtract one from the
$r=(\sum_iR_i)/G$ largest fractional coordinates. Ties are broken by
decreasing phase index. Both sign masks are closed under the exponent-one
legality implications. This gives $58997$ and $1792$ distinct nonconstant
legal masks, with no admitted target. The bad word has $41512$ class
boundary ties. This is a complete test of that tie rule and canonical
lift, not of every integer lift or every profile. The signed seventeen
control gives $138$ classes and $14$ masks, again with no admission.

An exact height-and-residue dynamic program instead searches all legal
profiles with maximum at the source minimum. Height one succeeds on both:

| Source minimum | Target minimum | Target maximum |
| ---: | ---: | ---: |
| 795087143808265 | 510144345284873 | 3603388916734919 |
| 858608434816273 | 501747393515513 | 4142998241618759 |

The source maxima are $3229928244530855$ and $3458006026534727$, so
these are minimum repairs, not maximum repairs. On $1^7 2^{10}$ with
$c=71515$, $G=71$, the same search gives minimum $2775461$ and maximum
$48571739$, both below their source values. Every asserted target is
replayed through all actual positive odd divisions at unchanged forcing.

## Joint relation and profile selection

To keep the height tied to a relation, use a residue class $R/G$ and choose
bits $k_i$ with $\sum_i k_i=r$. Then

$$z_i=R_i/G-k_i,\qquad
\epsilon_i=\frac{2^{e_{i-1}}R_{i-1}-3R_i}{G}
             -2^{e_{i-1}}k_{i-1}+3k_i.$$

The decoder simultaneously enforces an absolute coefficient cap, the
charge $r$, legality of $H=k$ or $H=1-k$, $H_0=1$, and the residue
$G\mid\sum_i W_iH_i$, where $W_i=3^{K-1-i}2^{\sum_{j<i}e_j}$.
The path state consists of phase, last bit, charge and exact residue;
the cyclic seam is checked rather than inferred. For a general normalized
height, the corresponding admission is
$G\mid\sum_i W_i(2^{H_i}-2^{H_0})$.

In the first class, caps one through three fail for the bad word and cap
four works in both orientations, with positive coefficient masses twenty
and twenty-three. For the other word caps one and two fail, while cap
three works, with masses nine and fifteen. A separate direct path
enumerator checks the negative cases; at bad-word cap three it visits
$4499$ and $23$ balanced legal paths, none admitted. Across unit class
multipliers one through sixty-four, caps one and two fail. At cap three,
the bad word first succeeds at multiplier seventeen, with mass twenty-four
and target minimum $573277340642761$. The other word succeeds already
at multiplier one.

These results justify varying the integer lift. They do not give a
uniform decoder bound. With unrestricted balanced integer corrections,
every proper sign mask can be realized: assign integers at least one on
the negative positions and at most zero on positive positions, and use
one position of each kind to adjust their total to $r$. The resulting
integral relation offers no new restriction on the mask. The unpaid
admission problem has merely been restated.

## Fixed-forcing descent stops on a native source

At unchanged forcing $c=14303$, $G=355$, a seventeen-letter source admits
five successive minimum decreases:

$$931457\to779617\to609697\to558497\to460321\to386593.$$

The terminal word is $(1^8,2,2,1^5,3,7)$. All $1034$ legal nonconstant
profiles peaked at its minimum, with heights one through ten, fail full
admission. Their counts are $27,104,112$, followed by seven counts of
$113$. The evidence uses direct enumeration for this negative conclusion.
The terminal minimum lies between $27c$ and $28c$, below the guarded
$33c$ regime. This refutes uniform descent by that native peaked family;
it does not refute signed profiles, changed counts, or an ordinary-only
selector. Repeating the word is separately unavailable at unit forcing
by [[theory/g0_cycles/L13044_unit_forcing_split_period/_index|L13044's
period-collapse theorem]].

The remaining input is an ordinary full-determinant estimate that selects
a useful lift, rather than a larger native census or unbounded choice of
integer corrections.
