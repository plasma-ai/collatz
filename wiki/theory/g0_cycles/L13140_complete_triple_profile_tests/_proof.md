---
name: theory/g0_cycles/L13140_complete_triple_profile_tests/_proof
desc: "Two complete all-shift triple constructors fail on the large native guards and retain the small controls. Complete argument and exact finite domain."
tags: []
sources: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:02:00Z
---

# theory/g0_cycles/L13140_complete_triple_profile_tests/_proof

***

## Sources and normalization

For $g=3$, the sources are $122$, $11222$, $1^7 2^{10}$,
and the two explicit words named bad40 and relation40 in
[profiles.json](../../../research/g0_cycles/source_context_carries/profile_selection/evidence/assets/profiles.json).
For $g=5$, they are $133$ and $115$, the cycles through 17 and 13.
Every word is converted to its least positive odd native source:
with $D=2^A-g^K$, numerator $\rho$ and $G=\gcd(D,\rho)$,
take $c=D/G$ and $X_i=\rho_i/G$, and rotate to its minimum.
The words alone determine the test; calibration heights in the
asset are not inputs to either constructor.

The rotation identity is $M_g Z^r=c2^{h^r}$. A candidate
height can be normalized by subtracting $\min H$ and scaling
$Z$ by the same dyadic factor. Legality implies
$H_i-H_{i+1}\le e_i-1$. Sum along a forward arc from a maximum
to a minimum to obtain $0\le H_i\le A-K$.

## Complete relative shifts

For positive vectors $A,B$ let
$$
C_{AB}=\{s\in\mathbb Z:\min_i A_i/B_i<2^s<\max_i A_i/B_i\}.
$$
These are precisely their strict crossing shifts and form a finite
set. For offsets $(0,s,t)$, every connected crossing graph on
three profiles has a spanning tree, so it is included in one of
$$
(s,t)\in C_{AB}\times C_{AC},\qquad
s\in C_{AB},\ t-s\in C_{BC},\qquad
t\in C_{AC},\ t-s\in C_{BC}.
$$
With exactly one crossing edge, the isolated profile must be
uniformly above or below both crossing profiles. Otherwise it
would lie between them everywhere and prevent their crossing.
Its scale is absorbed into a real coefficient, so one
representative on each side suffices. If there is no crossing,
sorting or taking a minimum only selects entire original
columns, covered by their real span. That full span itself is
realized by globally ordering the shifted columns. Ties do not
change any envelope value. Thus the menu covers every shift.

Triples rooted at rotation zero suffice. Extend $E_r$ to all
integers by $E_{r+K}=E_r+A$, and put
$W_i^r=2^{E_r(i)}X_{i+r}$. Then
$$
W_i^{a+d}=2^{E_a(i)}W_{i+a}^d,\qquad
e_i+E_a(i+1)-E_a(i)=e_{i+a}.
$$
This common positive row factor commutes with sorting and minima,
and the second identity transports charges, legal exponents and
literal target values under phase relabeling. Column
normalizations and wrapping rotations only add constant dyadic
shifts. For hinges choose the distinguished rotation as $a$;
the other two are unordered. For sorted triples any root works.

## Complete real coefficients

The positive inverse makes $M_g$ invertible. In a rank-three
span choose a row at which normalized height is zero, then two
other rows completing a basis of its charge matrix. Enumerate
their heights in $[0,A-K]$. These three prescribed power charges
determine the coefficients uniquely and rationally, even though
the original coefficients were arbitrary real numbers.
Check every remaining power charge, bound, seam, legality,
positive state and strict minimum exactly.

Rank two uses two pivots. Rank one cannot help: the generating
positive envelopes belong to the cone
$$
Z>0,\quad M_gZ>0,\quad cZ_i\ge(\min X)(M_gZ)_i.
$$
The source rotations belong to this cone. It is closed under
positive scaling and coordinatewise minimum/maximum: at each
row compare a selected value with the corresponding value of
the selected source on the adjacent row. The inequalities
$2^{e_i}Z_{i+1}>gZ_i$ and
$(c+g\min X)Z_i\ge(\min X)2^{e_i}Z_{i+1}$ persist.
The middle of three vectors is a minimum of pairwise maxima.
In a rank-one positive span only positive multiples can be
positive, and their literal minimum is therefore at least
the source minimum.

## Exact computation

The retained span counts, in source order
$122,11222,1^7 2^{10},\mathrm{bad40},\mathrm{relation40},
\mathrm{five17},\mathrm{five13}$, are
$$
(1,6,120,1161,1161,1,1)
$$
for ordered triples and $(1,6,120,1036,1036,1,1)$ for hinges.
On each forty-letter source the normalized-pivot counts are
29025000 and 25707000 respectively. All profiles failing a
power or legality test are rejected with integer arithmetic;
each surviving strict target is checked rationally and then
for native integer admission. The only sources with strict
rational targets are $122$ and five17, each supplying three
native witness occurrences in each family. These occurrences
need not be different cycles.

The separate 2430 row-space comparisons check the finite shift
menu, including crossing and deficient-rank cases. The
completeness argument above, rather than those spot comparisons,
justifies the unbounded shift and coefficient quantifiers.


The [[research/g0_cycles/source_context_carries/profile_selection/evidence/_index|evidence entry point]] reruns the stated finite checks under optimized Python.
