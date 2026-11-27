---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/evidence
desc: "Exact complete-kernel and original-image checks for adaptive reset contacts, norm thresholds, integer lifts and controls."
created: 2026-10-29T09:29:01Z
updated: 2026-10-29T09:29:01Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/evidence

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/evidence/main.py
~~~

The deterministic run takes a few seconds and uses the declared repository
Python environment, Python integers and rational numbers, and python-flint.
Every check remains active with Python's optimization flag. Failure gives a
nonzero exit. No cached success summary or external input is used; the exact
input integers and formal fixture generators are retained in the entry point.

The complete coefficient kernel is extracted from a unimodular reduction of
the weighted integer graph lattice. The checker verifies the transformation,
its determinant, all rows, and full rational nullity. These properties
certify saturation: the other reduced graph rows have independent images,
so no combination involving them has zero image. Image HNF, Smith form,
odd saturation and the recovered **integral** contact lifts are recomputed.
LLL-selected vectors are never called global minima.

The coverage is:

- L12223's full rank-four image on the six finite sources $h=6,10,16$,
  $m=1,3$, $r=1$, including the odd bank in the evaluation gcd.
- L10761's weighted refutation, its equal and unequal degree fixtures,
  the paired and four-block formal fixtures, and a literal nonunit pivot
  determinant $7^5$. Schur elimination reconstructs all original
  coefficients and their weighted norm, retaining its integrality condition.
- Complete images at the crossing cuts of the actual source $x_0=510$.
  The bounded nonliteral $C=3$ control has exact minimum $2^N$ at
  $N=30,42$, in both declared bands. The actual source $C=3^{12}5$
  has different binary image indices at $N=42$ for equal and unequal bands.
- L12224's full integral and odd-saturated images, value conductors,
  original norms and coefficient gcds for the six cases below. The explicit
  analytic minimum thresholds are checked. For the first small case,
  condition (A) fails and the program instead exhausts every admissible
  quadratic below the norm bound using the exact image inverse; only the
  two signed positive quadratics minimize. Every intermediate widened cap
  and the economical unequal affine bands are checked.
- L12225's $r=20$ witness, including its preceding odd step and whole
  polynomial image; the infinite counterexample family is proved in prose.
- The first prefix-quotient test keeps nonzero prefix value and nonzero
  actual value as separate guards, checks the quotient's binary ideal and
  original norm lower bound, and reconstructs integral lifts.
- The next complete shallow block at the same source $x_0=66152562688$,
  $N=15$, caps $3,6$, with exact Smith forms and uniform conductors.
- Full original-root capture for the $3x+1$, $3x-1$, $5x+1$ cycles
  from $2,10,8$, and seed seven at both degree bands. The retained native
  residual is $\Delta(s)=9(s-7)/4096$. Rational separators check that the
  equal-band degree-four window is positive for three and absent for five.

| $p,h,r$ | $m,l$ | $W$ at $D=h$ | $\mu_C/2^W$ | $W'$ after widening | $\mu_C/2^{W'}$ |
| --- | --- | --- | --- | --- | --- |
| $3,1,5$ | $5,1$ | 16 | 5 | 11 | 1 |
| $3,1,9$ | $5,1$ | 24 | 5 | 15 | 1 |
| $3,3,24$ | $493,13$ | 64 | 6409 | 38 | 13 |
| $5,1,12$ | $35,11$ | 30 | 385 | 18 | 11 |
| $3,3,48$ | $386380269,10187761$ | 112 | $ml$ | 62 | 10187761 |
| $3,1,20$ | $5445,1021$ | 46 | 5559345 | 26 | 1021 |

The fifth source has
$x_0=870051017464381026861056$ and
$C=870051017464381026861057$. The replay verifies twelve consecutive
odd steps from $2^{12}(C/3^{12})-1$ to this exact $x_0$.
The multiplier-five source has $x_0=94208,C=3x_0+1=282625$, and uses
$5^D$ throughout.

All of this is author evidence of finite scope. The all-order local image
and norm statements have separate proofs. No finite source is called H1;
formal weighted fixtures are never substituted for ordinary integer sources.
The evidence proves no cofinal actual-H1 selection estimate or L527.
