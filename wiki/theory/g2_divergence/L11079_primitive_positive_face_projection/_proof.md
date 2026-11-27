---
name: theory/g2_divergence/L11079_primitive_positive_face_projection/_proof
title: "Primitive projection and source-nonzero basis selection \u2014 argument"
desc: "The complete author argument and its exact limits."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Primitive projection and source-nonzero basis selection — argument

***

Complete author conditional construction, tier 0. No selected infinite height estimate is
proved. One original positive ordinary source is retained throughout.

## Exact quotient and complete basis

At h,K, keep all first-difference columns m=1,...,h. The intrinsic
contact matrix is

```text
H_(k,m)=e_(m+1+k)-e_(m+k), 0<=k<K.
```

Let Z be any COMPLETE integer basis of ker H. Its coordinates are indexed
by m, not by polynomial degree. A row z corresponds to

```text
A(X)=sum_(m=1)^h z_m X^(h-m), B(X)=(1-X)A(X).
```

The coefficients of B have exactly the same gcd as those of A: one
direction is multiplication by 1-X, and the other is integral prefix
summation. A row of a complete basis of the saturated kernel is primitive
already, but the executable calculation checks the whole B gcd as well.

A higher-order column (m,d) represents

```text
X^(h+1-m-d)(1-X)^(d-1)
```

in A coordinates. Its projection p_(m,d) has entries
(-1)^i binom(d-1,i) at m'=m+d-1-i, 0<=i<d, and norm 2^(d-1).
It is an exact integer combination of the first-difference columns.
Thus the full bank is H*P with P=[I | P_high]. The first-difference
section is integral, so there is no projection index to discard:

```text
0 -> ker P -> ker(H*P) -> ker H -> 0
```

is a split exact sequence of free integer lattices. A COMPLETE basis is:

* each intrinsic row z lifted into the first h coordinates;
* e_j-p_j for every higher-order column j.

In particular the full basis mass is exactly

```text
M_full=M_intrinsic+sum_(higher columns)(1+2^(d-1)).
```

The second term is at most h*(D+2^D-3). For h=O(K) and
D=ceil(log2(K+1)), it is O(K^2). This pays all representation
directions and explains why their large number cannot be counted as
additional independent polynomial directions. The intrinsic rank is
h-rank(H), regardless of how many higher-order columns were added.

## Eligibility and a paid positive lift

Keep a higher-order column only if its actual source difference is
positive, or if the sufficient bound

```text
xi*r^m*(r-1)^d > c*2^(d-1), r=a/b, c=M/(a-b),
```

proves that positivity. First differences are always positive. For formal
word tests xi>=1 supplies only a conditional eligibility test for a
hypothetical ordinary source; it does not supply that source or its xi.
At fixed parameters the higher-order cutoff is O(D), and is included
in the tests even when it removes most high-order columns.

If a rational positive kernel point v on the WHOLE retained bank is
normalized by sum v_i=1 and delta=min v_i>0, the explicit complete
basis gives the existing rounding construction without a large augmented
HNF. For E_i=(sum_basis |z_(basis,i)|)/2, set
T=floor(max_i E_i/v_i)+1 and round the coefficients of T*v in that
complete basis. The resulting integral coefficient vector is strictly
positive and has mass

```text
H_lift <= 1 + M_full*(1+1/delta)/2.
```

Its polynomial is divided by its ENTIRE coefficient gcd. Proper faces
are a separate branch: a zero whole-bank margin is not called
infeasibility. An exact positive supported vector or a strict separator
is returned, and no full-positive-margin bound is claimed there.

## Stronger repair: no quantitative margin is needed for nonvanishing

Suppose merely that there is one nonzero nonnegative real coefficient
vector on eligible columns making all contacts. Its projected A has
strictly positive source pairing, so the source functional is NONZERO
on ker H. Since an integer kernel spans the real kernel, some row z
of ANY complete intrinsic integer basis has nonzero source pairing.
No positive integral lift, rounding, or reciprocal-margin cost is needed
to select such a row. One checks all its state pairings on the SAME
ordinary source and retains a nonzero one.

For this row, with L=||z||_1, the full L11065 price is bounded by

```text
0 < |S|/b^K
  <= xi*r^(h+1)*|B(b/a)|/b^K + c*Q(B)/a^K
  <= L*[xi*(r-1)*r^h/b^K + c/a^K].
```

Here Q(B)=||B||_1/2<=||A||_1=L. Both the real evaluation and the
tail are retained, including when the evaluation itself vanishes.
Singular H is handled by its exact rank and complete kernel, not by a
quotient of zero determinant ideals.

Consequently an eligible face together with a complete intrinsic basis
of maximum norm L_K satisfying

```text
log L_K <= K*(log b-lambda*log r-epsilon),
h/K <= lambda+o(1), epsilon>0,
```

at unbounded selected K would contradict ordinary integrality. The fixed
xi is paid. This removes delta from the quantitative supplier; it does
NOT produce the needed bound on the complete basis. More generally it
is enough that an eligible face's projected real span have a paid basis
of its saturated integer lattice. The whole contact kernel need not be
used when a smaller positive face certifies nonvanishing.

There is a useful exact lower bound in the opposite direction. If an
eligible face exists, at least one intrinsic basis row has |S|>=b^K.
Since

```text
0<y_(m+1)-y_m <= xi*(r-1)*r^h+c,
```

its norm is at least b^K/[xi*(r-1)*r^h+c]. Thus a hypothetical
ordinary source already forces an expensive intrinsic direction at
every such scale. The missing upper bound must defeat this cost by an
additional arithmetic restriction on the word. A raw product bound or
many short representation relations cannot do that.

At lambda=2 the available exponent is log(b^3/a^2). It is positive
for GE_bin and both additional literal alphabets, and negative for
complete three and native five. This is the explicit sparse input in
the conditional consumer. Neither this favorable exponent nor ordinary
integrality supplies a selected upper bound for the intrinsic basis.
Positive signed cycles do not supply the positive increasing source
differences used by the face certificate. Arbitrary native positive-three
paths do not have this fixed sparse multiplier; extracting a sufficient
literal path from H2 is still separately open.

## First tests, with all original sources retained

pascal.py checks the primitive quotient, explicit complete
basis, source eligibility, positive lift and direct intrinsic selection.
The outputs pascal_formal.log and pascal_actual.log retain:

* eighteen square/random formal-word cuts (K=20,40,80 in each of the
  three alphabets), with the xi>=1 eligibility cutoff included;
* all six unchanged eighteen-digit GE cuts;
* all seven actual complete-digit T1 h=120 cuts, using the same y_0=1
  and the tight bound from its 250 guarded actual digits for xi.

All eighteen formal cuts have full positive faces. At K=80, h=160,
the random word has intrinsic basis mass 22241. The representation mass
is 19679, 2870 and 1209 in the three alphabets respectively; the last
alphabet retains only orders through four at this finite cutoff. These
are conditional word bounds, not ordinary realizations.

The original GE cuts (8,7) and (9,7) remain exact separators at the
tested logarithmic order. The other four have full positive faces, but
their original-source prices remain far above one. Direct basis selection
at (8,4) has charge 155540892078705646192035200 and log price
about 60.31, compared with about 65.43 for the rounded positive lift.

At actual T1 K=70,80,90,100,110,115, the directly selected primitive
row has charge of magnitude one. With the tight same-source xi bound,
each full price is strictly above one; the exact positive rational
excess is retained even where floating logarithms print zero. At K=118,
the two intrinsic rows remain expensive: the selected charge is
-25260620401079161875 and log price is about 44.68. Adding 678 short
representation directions does not remove that cost.

extra_fixtures.py, output extra_fixtures.log, replays both
unchanged nine-macro 01101001 literal sources and the ONE unchanged
length-254 nested trace GE source. The literal charges remain 28367
and 19494836732434511. At trace (126,100),(126,120),(127,120),
small intrinsic bases coexist with the original enormous xi; every
returned nonzero price remains unpaid. The (2,1) trace stage and a
specified single-transition word exercise the proper-face branch.



## Limits and supported repair

[[theory/g2_divergence/L11083_periodic_border_basis_obstruction/_index|L11083 supplies the border-defect counterexample and its cheap proper positive face]]. The rational projected span means the linear span of a face of the rational polyhedral contact cone. It is a rational subspace, so its saturated integer lattice spans it. No assertion is made for an arbitrary irrational subspace. The missing selected upper bound is stated in the consuming research sketch.


**Verification record.** Complete author argument, not independently reviewed. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|finite executable checks]] reconstruct the stated fixtures and full contents. They do not certify the source-selection estimate.
